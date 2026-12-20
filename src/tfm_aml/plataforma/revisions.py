"""Bloc 10g (D27): revisions de l'analista al quadre de comandament."""

import sqlite3
from datetime import datetime
from pathlib import Path

RESULTATS = ("", "sospitosa", "falsa_alarma")
NOTA_MAX = 1000

ESQUEMA = """
CREATE TABLE IF NOT EXISTS revisions (
    id INTEGER PRIMARY KEY,
    investigada INTEGER NOT NULL,
    resultat TEXT NOT NULL,
    nota TEXT NOT NULL,
    quan TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS historial (
    id_canvi INTEGER PRIMARY KEY AUTOINCREMENT,
    id INTEGER NOT NULL,
    investigada INTEGER NOT NULL,
    resultat TEXT NOT NULL,
    nota TEXT NOT NULL,
    quan TEXT NOT NULL,
    segons REAL
);
CREATE INDEX IF NOT EXISTS historial_id ON historial (id);
"""
SEGONS_MAX = 24 * 3600


def ruta_revisions(ruta_bd: Path) -> Path:
    """Base de dades de revisions d'una execució (al costat de la seva)."""
    ruta_bd = Path(ruta_bd)
    return ruta_bd.with_name(f"{ruta_bd.stem}_revisions.sqlite")


def connecta(ruta_bd: Path) -> sqlite3.Connection:
    ruta = ruta_revisions(ruta_bd)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(ruta), timeout=30)
    con.executescript(ESQUEMA)
    return con


def llegeix(ruta_bd: Path) -> dict:
    """Totes les revisions: {id: {investigada, resultat, nota, quan}}."""
    if not ruta_revisions(ruta_bd).exists():
        return {}
    con = connecta(ruta_bd)
    try:
        files = con.execute(
            "SELECT id, investigada, resultat, nota, quan FROM revisions"
        ).fetchall()
    finally:
        con.close()
    return {
        int(i): {"investigada": bool(inv), "resultat": res, "nota": nota, "quan": quan}
        for i, inv, res, nota, quan in files
    }


def desa(ruta_bd: Path, id_tx, investigada, resultat="", nota="", segons=None) -> dict:
    """Desa (o esborra, si no queda res marcat) la revisió d'una transacció i n'apunta el canvi
    a l'historial. «segons» és el temps de revisió (des que s'ha obert la fitxa), si se sap."""
    id_tx = int(id_tx)
    resultat = str(resultat or "")
    if resultat not in RESULTATS:
        raise ValueError(f"resultat desconegut: {resultat}")
    nota = str(nota or "")[:NOTA_MAX]
    investigada = bool(investigada) or resultat != ""
    if segons is not None:
        segons = float(segons)
        if not 0 <= segons <= SEGONS_MAX:
            raise ValueError(f"segons fora de rang: {segons}")
    quan = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    con = connecta(ruta_bd)
    try:
        con.execute(
            "INSERT INTO historial (id, investigada, resultat, nota, quan, segons) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (id_tx, int(investigada), resultat, nota, quan, segons),
        )
        if not investigada and nota == "":
            con.execute("DELETE FROM revisions WHERE id = ?", (id_tx,))
        else:
            con.execute(
                "INSERT OR REPLACE INTO revisions VALUES (?, ?, ?, ?, ?)",
                (id_tx, int(investigada), resultat, nota, quan),
            )
        con.commit()
    finally:
        con.close()
    return {
        "id": id_tx,
        "investigada": investigada,
        "resultat": resultat,
        "nota": nota,
        "quan": quan,
    }


def historial(ruta_bd: Path, id_tx=None) -> list:
    """Canvis de les revisions, del més antic al més recent (d'una transacció o de totes)."""
    if not ruta_revisions(ruta_bd).exists():
        return []
    con = connecta(ruta_bd)
    try:
        sql = "SELECT id_canvi, id, investigada, resultat, nota, quan, segons FROM historial"
        params = ()
        if id_tx is not None:
            sql += " WHERE id = ?"
            params = (int(id_tx),)
        files = con.execute(sql + " ORDER BY id_canvi", params).fetchall()
    finally:
        con.close()
    claus = ("id_canvi", "id", "investigada", "resultat", "nota", "quan", "segons")
    return [{**dict(zip(claus, f, strict=True)), "investigada": bool(f[2])} for f in files]


def arxiva(ruta_bd: Path):
    """Treu totes les revisions de l'execució sense destruir-les: la base de dades es reanomena
    amb la data (per exemple sistema_revisions_esborrades_20261220_173000.sqlite), de manera que
    es pot recuperar si cal. Torna el nom del fitxer i el nombre de revisions (None si no n'hi
    ha cap)."""
    ruta = ruta_revisions(ruta_bd)
    if not ruta.exists():
        return None
    n = len(llegeix(ruta_bd))
    desti = ruta.with_name(
        f"{Path(ruta_bd).stem}_revisions_esborrades_{datetime.now():%Y%m%d_%H%M%S}.sqlite"
    )
    ruta.rename(desti)
    for sufix in ("-wal", "-shm", "-journal"):
        f = Path(str(ruta) + sufix)
        if f.exists():
            f.unlink()
    return {"arxiu": desti.name, "revisions": n}


def esborra(ruta_bd: Path) -> None:
    """Treu les revisions d'una execució (una simulació nova en directe comença de zero)."""
    for sufix in ("", "-wal", "-shm", "-journal"):
        f = Path(str(ruta_revisions(ruta_bd)) + sufix)
        if f.exists():
            f.unlink()
