"""Bloc 10b (D27): la plataforma en marxa, en directe.

bloc10 directe [--velocitat 60] [--port 8050]
"""

import argparse
import hashlib
import json
import pickle
import threading
import time
import webbrowser

import numpy as np
import polars as pl

from tfm_aml import missatges
from tfm_aml.plataforma import bd, revisions
from tfm_aml.plataforma.especificacio import ESPECIFICACIO_D27, RUTA_PAQUET
from tfm_aml.plataforma.quadre import Control, servidor
from tfm_aml.plataforma.sistema import (
    MINUT,
    avalua,
    escriu_resum,
    informa,
    prepara,
    veredictes,
)

registre = missatges.obte(__name__)

RUTA_ESCALFAMENT = RUTA_PAQUET / "escalfament.pkl"
COLUMNES_ENTRADA_BD = (
    "id_transaccio",
    "timestamp",
    "compte_origen",
    "compte_desti",
    "amount_paid",
    "payment_currency",
    "payment_format",
    "import_pagat_usd",
    "import_rebut_usd",
    "log_import",
    "mateix_banc",
    "moneda_diferent",
    "autobucle",
)


def lot_de(taula: pl.DataFrame) -> pl.Series:
    return (taula["timestamp"].dt.epoch("s") // MINUT) * MINUT


def clau_escalfament(man: dict, taula: pl.DataFrame, b_inici: int) -> str:
    text = f"{man['empremtes']}{taula.height}{b_inici}{man['signatura_d26']}"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def escalfa(e: dict, historia: pl.DataFrame, b_inici: int, con) -> None:
    """Processa (o recupera) tota la història anterior al període de prova."""
    from tfm_aml.variables import microlots

    sistema = e["sistema"]
    clau = clau_escalfament(e["man"], e["taula"], b_inici)
    if RUTA_ESCALFAMENT.exists():
        with open(RUTA_ESCALFAMENT, "rb") as f:
            desat = pickle.load(f)
        if desat.get("clau") == clau:
            sistema.recupera(desat["estat"])
            registre.info("Estat de la història recuperat de l'escalfament desat")
            return
    bd.desa_valor(con, "fase", "escalfant")
    total = max(historia.height, 1)
    fet, darrer = 0, time.perf_counter()
    for b, lot in microlots.lots(historia, MINUT):
        sistema.processa(b, lot)
        fet += lot.height
        if time.perf_counter() - darrer > 1.0:
            bd.desa_valor(con, "progres", fet / total)
            con.commit()
            darrer = time.perf_counter()
    with open(RUTA_ESCALFAMENT, "wb") as f:
        pickle.dump({"clau": clau, "estat": sistema.estat()}, f, protocol=pickle.HIGHEST_PROTOCOL)
    registre.info(f"Història processada ({fet} transaccions); estat desat a {RUTA_ESCALFAMENT}")


PENDENTS_MAXIM = 2


def pendents(con, escrit, b_inici: int) -> int:
    """Minuts entre el darrer lot escrit pel simulador i el darrer que el servei ha processat."""
    if escrit is None:
        return 0
    (darrer,) = con.execute("SELECT MAX(lot) FROM lots WHERE lot >= ?", (b_inici,)).fetchone()
    darrer = b_inici - MINUT if darrer is None else int(darrer)
    return max(0, (escrit - darrer) // MINUT)


def simulador(ruta_bd, futur: pl.DataFrame, b_inici: int, control: Control, fet) -> None:
    """Escriu a la base de dades cada minut quan el rellotge simulat hi arriba."""
    con = bd.connecta(ruta_bd)
    lots = futur.with_columns(lot_de(futur).alias("lot")).partition_by("lot", maintain_order=True)
    simulat, darrer, escrit = float(b_inici), time.perf_counter(), None
    for lot in lots:
        b = int(lot["lot"][0])
        while simulat < b + MINUT:
            estat = control.estat()
            if estat["maxim"] and not estat["pausa"]:
                if pendents(con, escrit, b_inici) < PENDENTS_MAXIM:
                    simulat = float(b + MINUT)
                    darrer = time.perf_counter()
                    break
                time.sleep(0.02)
            else:
                time.sleep(0.05)
            ara = time.perf_counter()
            if not estat["pausa"] and not estat["maxim"]:
                simulat += (ara - darrer) * estat["velocitat"]
            darrer = ara
            if control.atura:
                return
        files = lot.with_columns(pl.col("timestamp").dt.strftime("%Y-%m-%d %H:%M:%S"))
        con.executemany(
            f"INSERT INTO entrada VALUES ({', '.join('?' * 14)})",
            [(r[0], b, *r[1:]) for r in files.select(COLUMNES_ENTRADA_BD).iter_rows()],
        )
        bd.desa_valor(con, "lot_produit", b)
        con.commit()
        escrit = b
    bd.desa_valor(con, "simulador", "acabat")
    con.commit()
    fet.set()


def llegeix_lot(con, b: int, esquema) -> pl.DataFrame:
    files = con.execute(
        f"SELECT {', '.join(COLUMNES_ENTRADA_BD)} FROM entrada WHERE lot = ? "
        "ORDER BY id_transaccio",
        (b,),
    ).fetchall()
    taula = pl.DataFrame(files, schema=list(COLUMNES_ENTRADA_BD), orient="row")
    taula = taula.with_columns(
        pl.col("timestamp").str.strptime(pl.Datetime("us"), "%Y-%m-%d %H:%M:%S")
    )
    return taula.select([pl.col(c).cast(esquema[c]) for c in esquema.names()])


def servei(e: dict, con, esquema, fet) -> None:
    """Processa cada lot nou de la taula entrada, en ordre, fins que el simulador acaba."""
    sistema, darrer = e["sistema"], -1
    while True:
        seguent = con.execute(
            "SELECT MIN(lot) FROM entrada WHERE lot > ? AND lot <= COALESCE(("
            "SELECT CAST(valor AS INTEGER) FROM execucio WHERE clau = 'lot_produit'), -1)",
            (darrer,),
        ).fetchone()[0]
        if seguent is None:
            if fet.is_set():
                return
            time.sleep(0.05)
            continue
        sistema.processa(int(seguent), llegeix_lot(con, int(seguent), esquema))
        darrer = int(seguent)


def directe(arguments: list[str]) -> int:
    """Tasca «bloc10 directe»."""
    lector = argparse.ArgumentParser(prog="bloc10 directe")
    lector.add_argument(
        "--velocitat", type=float, default=ESPECIFICACIO_D27["directe"]["velocitat"]
    )
    lector.add_argument("--port", type=int, default=ESPECIFICACIO_D27["directe"]["port"])
    lector.add_argument("--dispositiu", default="cuda", choices=["cuda", "cpu"])
    lector.add_argument("--sense-injeccio", action="store_true")
    lector.add_argument("--sense-navegador", action="store_true")
    opcions = lector.parse_args(arguments)
    ruta = RUTA_PAQUET / "directe.sqlite"
    revisions.esborra(ruta)
    e = prepara(opcions.dispositiu, not opcions.sense_injeccio, ruta)
    con = e["con"]
    control = Control(opcions.velocitat)
    s = servidor(ruta, opcions.port, control)
    adreca = f"http://localhost:{opcions.port}"
    registre.info(f"Quadre de comandament a {adreca} (Ctrl+C per aturar)")
    if not opcions.sense_navegador:
        webbrowser.open(adreca)
    taula = e["taula"]
    b_inici = int((int(pl.Series([e["inici"]]).dt.epoch("s")[0]) // MINUT) * MINUT)
    lots = lot_de(taula).to_numpy()
    escalfa(e, taula.filter(pl.Series(lots < b_inici)), b_inici, con)
    futur = taula.filter(pl.Series(lots >= b_inici))
    bd.desa_valor(con, "fase", "directe")
    con.commit()
    fet = threading.Event()
    fil = threading.Thread(target=simulador, args=(ruta, futur, b_inici, control, fet), daemon=True)
    fil.start()
    inici = time.perf_counter()
    try:
        servei(e, con, taula.schema, fet)
    except KeyboardInterrupt:
        control.atura = True
        s.shutdown()
        return 0
    bd.desa_valor(con, "fase", "avaluant")
    con.commit()
    r = {"files_processades": int(np.sum(lots >= b_inici)), "segons": time.perf_counter() - inici}
    try:
        r.update(avalua(e))
    except KeyboardInterrupt:
        registre.info("Avaluació final interrompuda amb Ctrl+C: la simulació queda sense avaluar.")
        s.shutdown()
        return 0
    r["veredictes"] = veredictes(r)
    bd.desa_valor(con, "avaluacio", json.dumps(r, default=float))
    bd.desa_valor(con, "fase", "acabat")
    con.commit()
    informa(r)
    escriu_resum(r, "directe")
    registre.info(f"Simulació acabada. El quadre continua a {adreca} (Ctrl+C per aturar)")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        s.shutdown()
    return 0
