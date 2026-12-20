"""Bloc 10b (D27): consultes del quadre de comandament sobre la base de dades de la plataforma."""

import math
import re
import time
from functools import lru_cache

import numpy as np

from tfm_aml.plataforma import bd
from tfm_aml.plataforma import explicacio as ex
from tfm_aml.plataforma.especificacio import SERVIT

MODELS = (SERVIT, "e4_s6", "e6", "regles")
NOMS_MODEL = {
    SERVIT: "comb_s6_e6 (servit)",
    "e4_s6": "e4_s6",
    "e6": "E6",
    "regles": "regles E0",
}
FINESTRA_S = 86400
ARESTES_MAX = 40
ARESTES_AMPLIACIO = 25
SALTS_CICLE = 4
FRONTERA_MAX = 200
LLINDAR_ABANIC = 3
GRAN_VOLUM = 50
GRAN_VOLUM_TEXT = (
    " (compte de gran volum: és el seu comportament habitual i, per si sol, no indica cap forma)"
)
LOTS_LATENCIA = 200
CONTRAPARTS = 15
LLISTA_MAX = 50
# Còpia estàtica: fitxes més lleugeres perquè el fitxer HTML sigui manejable.
ESTATIC = {"maxim": 25, "ids_max": 3, "llista_max": 15, "xifres": 6}
CAMPS = "id, lot, origen, desti, import_usd, alerta_comb, alerta_e4, alerta_e6, alerta_regles"
ANGLES = re.compile(r"(\d[\d,]*\.\d{2}) USD")


def hora(lot) -> str:
    return "" if lot is None else time.strftime("%Y-%m-%d %H:%M", time.gmtime(int(lot)))


def acabat(con) -> bool:
    return bd.valor(con, "fase") == "acabat"


def limits(con) -> tuple:
    return con.execute("SELECT MIN(lot), MAX(lot) FROM lots").fetchone()


@lru_cache(maxsize=1)
def regles_conegudes() -> dict:
    """{id: (nom, senyal)} de les regles E0 de D10, per mostrar-les a l'analista."""
    import yaml

    from tfm_aml.models.regles import RUTA_REGLES

    try:
        dades = yaml.safe_load(RUTA_REGLES.read_text(encoding="utf-8"))
    except OSError:
        return {}
    return {r["id"]: (r.get("nom", ""), r.get("senyal", "")) for r in dades.get("regles", [])}


OPERADORS = {">=": "\u2265", ">": ">", "<=": "\u2264", "<": "<", "==": "="}


def text_condicio(c: dict) -> str:
    """Condició d'una regla E0 en paraules (columna, operador i llindar), per al quadre."""
    columna = c.get("columna", "")
    if "en" in c:
        return "format de pagament: " + " o ".join(str(x) for x in c["en"])
    op = OPERADORS.get(str(c.get("op", "")), str(c.get("op", "")))
    valor = c.get("valor")
    if columna == "import_pagat_usd":
        return f"import pagat {op} {ex.text_import(valor)} USD"
    try:
        etiqueta, text = ex.descriu(columna, valor).rsplit(": ", 1)
    except (KeyError, ValueError):
        return f"{columna} {op} {valor}"
    if op == "=":
        return f"{etiqueta}: {text}"
    if columna.startswith("g2_") and valor is not None and float(valor).is_integer():
        text = f"{int(valor):,}".replace(",", ".")
    return f"{etiqueta} {op} {text}"


@lru_cache(maxsize=1)
def regles_detall() -> tuple:
    """Totes les regles E0 de D10 amb el senyal, el pes i les condicions en paraules."""
    import yaml

    from tfm_aml.models.regles import RUTA_REGLES

    try:
        dades = yaml.safe_load(RUTA_REGLES.read_text(encoding="utf-8"))
    except OSError:
        return ()
    sortida = []
    for r in dades.get("regles", []):
        mode = "totes" if "totes" in r else "alguna"
        sortida.append(
            {
                "id": r["id"],
                "nom": nom_regla(r["id"]),
                "senyal": r.get("senyal", ""),
                "pes": r.get("pes", 1),
                "mode": mode,
                "condicions": [text_condicio(c) for c in r.get(mode, [])],
            }
        )
    return tuple(sortida)


def nom_regla(r: str) -> str:
    nom = regles_conegudes().get(r, ("", ""))[0].replace("_", " ")
    return f"{r} {nom}".strip()


def text_rao(tipus: str, element: str, valor, descripcio: str) -> str:
    """Descripció d'una raó feta de nou a partir de l'element i el valor desats."""
    if tipus in ("variable", "condicio") and element:
        return ex.descriu(element, valor)
    return ANGLES.sub(
        lambda m: ex.text_import(float(m.group(1).replace(",", ""))) + " USD", descripcio or ""
    )


def neteja(x, xifres=None):
    """Valors aptes per a JSON: sense NaN ni infinits i sense tipus de numpy. Amb xifres, els
    decimals s'arrodoneixen a aquest nombre de xifres significatives (còpia estàtica)."""
    if isinstance(x, dict):
        return {str(k): neteja(v, xifres) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [neteja(v, xifres) for v in x]
    if isinstance(x, (np.floating, float)):
        x = float(x)
        if not math.isfinite(x):
            return None
        return x if xifres is None else float(f"{x:.{xifres}g}")
    if isinstance(x, (np.integer, np.bool_)):
        return x.item()
    return x


# Estat general


def percentil(v, q) -> float:
    return float(np.percentile(v, q)) if len(v) else float("nan")


def latencia_recent(con) -> dict:
    noms = [f"t_{e}" for e in bd.ETAPES]
    files = con.execute(
        f"SELECT {', '.join(noms)}, t_total, espera_s FROM lots ORDER BY lot DESC LIMIT ?",
        (LOTS_LATENCIA,),
    ).fetchall()
    if not files:
        return {}
    m = np.array(files, dtype=np.float64)
    etapes = {
        e: {"p50": percentil(m[:, i] * 1000, 50), "p95": percentil(m[:, i] * 1000, 95)}
        for i, e in enumerate(bd.ETAPES)
    }
    lots = [
        lot
        for (lot,) in con.execute(
            "SELECT lot FROM lots ORDER BY lot DESC LIMIT ?", (LOTS_LATENCIA,)
        ).fetchall()
    ]
    total = m[:, -2] * 1000
    return {
        "etapes_ms": etapes,
        "lot_p50_ms": percentil(total, 50),
        "lot_p95_ms": percentil(total, 95),
        "lot_max_ms": float(total.max()),
        "espera_mitjana_s": float(np.mean(m[:, -1])),
        # Com a l'avaluació de D27: p95 de l'espera fins al tancament del lot més p95 del càlcul.
        "decisio_p95_s": percentil(m[:, -1], 95) + percentil(total, 95) / 1000,
        "limit_decisio_s": 120.0,
        "lots": len(files),
        "serie": [[int(lot), float(v)] for lot, v in zip(lots[::-1], total[::-1], strict=True)],
    }


def estat(con, control=None) -> dict:
    """Capçalera, indicadors, latència i, quan ha acabat, l'avaluació retrospectiva."""
    import json

    fase = bd.valor(con, "fase", "preparant")
    lot_min, lot_max = limits(con)
    n = con.execute("SELECT COUNT(*) FROM puntuades").fetchone()[0]
    per_model = dict(con.execute("SELECT model, COUNT(*) FROM alertes GROUP BY model").fetchall())
    dies = ((lot_max - lot_min + 60) / 86400) if lot_min is not None else 0.0
    alertes = per_model.get(SERVIT, 0)
    sortida = {
        "fase": fase,
        "progres": float(bd.valor(con, "progres", 0)),
        "rellotge": hora(lot_max),
        "lot_min": lot_min,
        "lot_max": lot_max,
        "inici_prova": bd.valor(con, "inici_prova", ""),
        "final_prova": bd.valor(con, "final_prova", ""),
        "lot_produit": bd.valor(con, "lot_produit"),
        "lot_processat": lot_max,
        "transaccions": n,
        "alertes": alertes,
        "alertes_dia": alertes / dies if dies > 0 else 0.0,
        "us_capacitat": (alertes / dies) / 240 if dies > 0 else 0.0,
        "models": [
            {"model": m, "nom": NOMS_MODEL[m], "alertes": per_model.get(m, 0)} for m in MODELS
        ],
        "latencia": latencia_recent(con),
        "control": control.estat() if control is not None else None,
    }
    if fase == "acabat":
        avaluacio = bd.valor(con, "avaluacio")
        sortida["avaluacio"] = json.loads(avaluacio) if avaluacio else None
        claus = (
            "patro",
            "tipologia",
            "format",
            "potes",
            "alertes_e4",
            "alertes_e6",
            "alertes_comb",
            "primera_rao",
        )
        sortida["patrons"] = [
            dict(zip(claus, f, strict=True))
            for f in con.execute(
                f"SELECT {', '.join(claus)} FROM patrons ORDER BY patro"
            ).fetchall()
        ]
    return sortida


# Alertes


def alertes(con, des_de: int = 0) -> list:
    """Alertes de tots els sistemes amb id_alerta posterior a des_de, amb les dades de la
    transacció, totes les puntuacions i el motiu principal (primera raó que no és la condició
    de format o, per a les regles, les regles activades)."""
    mostra = acabat(con)
    files = con.execute(
        "SELECT a.id_alerta, a.id, a.lot, a.model, a.puntuacio, a.probabilitat, a.etiqueta, "
        "a.tipologia, a.patro, p.ts, p.origen, p.desti, p.import_usd, p.format, p.p_e4, p.p_e6, "
        "p.p_comb, p.punts_regles FROM alertes a JOIN puntuades p ON p.id = a.id "
        "WHERE a.id_alerta > ? ORDER BY a.id_alerta",
        (int(des_de),),
    ).fetchall()
    if not files:
        return []
    primera = {}
    for id_a, tipus, element, valor, desc in con.execute(
        "SELECT id_alerta, tipus, element, valor, descripcio FROM raons "
        "WHERE id_alerta > ? AND tipus != 'condicio' ORDER BY id_alerta, rang",
        (int(des_de),),
    ).fetchall():
        if id_a not in primera:
            primera[id_a] = text_rao(tipus, element, valor, desc)
    ids_regles = sorted({f[1] for f in files if f[3] == "regles"})
    regles = {}
    for i in range(0, len(ids_regles), 500):
        tros = ids_regles[i : i + 500]
        for id_, regla in con.execute(
            f"SELECT id, regla FROM regles_activades WHERE id IN ({', '.join('?' * len(tros))}) "
            "ORDER BY id, regla",
            tros,
        ).fetchall():
            regles.setdefault(id_, []).append(nom_regla(regla))
    sortida = []
    for f in files:
        motiu = primera.get(f[0], "")
        if f[3] == "regles" and f[1] in regles:
            motiu = "regles: " + ", ".join(regles[f[1]])
        sortida.append(
            {
                "id_alerta": f[0],
                "id": f[1],
                "lot": f[2],
                "model": f[3],
                "puntuacio": f[4],
                "probabilitat": f[5],
                "etiqueta": f[6] if mostra else None,
                "tipologia": f[7] if mostra else None,
                "patro": f[8] if mostra else None,
                "ts": f[9],
                "origen": f[10],
                "desti": f[11],
                "import_usd": f[12],
                "format": f[13],
                "p_e4": f[14],
                "p_e6": f[15],
                "p_comb": f[16],
                "punts": f[17],
                "motiu": motiu,
            }
        )
    return sortida


# Veïnat i forma


def files_veinat(con, comptes, ini: int, fi: int) -> list:
    m = ", ".join("?" * len(comptes))
    return con.execute(
        f"SELECT {CAMPS} FROM puntuades WHERE (origen IN ({m}) OR desti IN ({m})) "
        "AND lot BETWEEN ? AND ?",
        (*comptes, *comptes, int(ini), int(fi)),
    ).fetchall()


def agrega(files, parelles=None, centre=None, focus=None, marques=frozenset()) -> dict:
    """Transaccions agrupades per parella (origen, destí)."""
    parelles = {} if parelles is None else parelles
    for id_, lot, o, d, imp, *flags in files:
        p = parelles.get((o, d))
        if p is None:
            p = parelles[(o, d)] = {
                "origen": o,
                "desti": d,
                "n": 0,
                "total": 0.0,
                "primer": lot,
                "darrer": lot,
                "ids": [],
                "vistos": set(),
                "alertes": dict.fromkeys(MODELS, 0),
                "context": False,
                "focus": False,
                "cicle": False,
            }
        if id_ in p["vistos"]:
            continue
        p["vistos"].add(id_)
        p["n"] += 1
        p["total"] += float(imp)
        p["primer"], p["darrer"] = min(p["primer"], lot), max(p["darrer"], lot)
        destacat = id_ == focus or id_ in marques
        if destacat:
            p["ids"].insert(0, id_)
        elif len(p["ids"]) < 12:
            p["ids"].append(id_)
        for model, v in zip(MODELS, flags, strict=True):
            p["alertes"][model] += int(v)
        p["context"] = p["context"] or id_ in marques
        p["focus"] = p["focus"] or id_ == focus
    for p in parelles.values():
        p["posterior"] = centre is not None and p["primer"] > centre
    return parelles


def selecciona(parelles: dict, maxim: int) -> list:
    """Les parelles més rellevants: la de la transacció, les de context, les del cicle, les que
    tenen alguna alerta i, després, per import."""

    def clau(p):
        alerta = sum(p["alertes"].values()) > 0
        return (
            not p["focus"],
            not p["context"],
            not p["cicle"],
            not alerta,
            -p["total"],
            p["origen"],
            p["desti"],
        )

    return sorted(parelles.values(), key=clau)[:maxim]


def surt(arestes: list, ids_max: int = 12) -> list:
    return [
        {
            **{k: v for k, v in p.items() if k != "vistos"},
            "ids": p["ids"][:ids_max],
            "ts_primer": hora(p["primer"]),
            "ts_darrer": hora(p["darrer"]),
        }
        for p in arestes
    ]


def nodes(arestes: list, centres) -> list:
    info = {}
    for a in arestes:
        n_alertes = max(a["alertes"].values())
        for compte, rol in ((a["origen"], "sortides"), (a["desti"], "entrades")):
            nd = info.setdefault(
                compte,
                {
                    "id": compte,
                    "centre": compte in centres,
                    "entrades": 0.0,
                    "sortides": 0.0,
                    "alertes": 0,
                },
            )
            nd[rol] += a["total"]
            nd["alertes"] += n_alertes
    return sorted(info.values(), key=lambda nd: nd["id"])


def graf(parelles: dict, centres, maxim: int, ini: int, fi: int, ids_max: int = 12) -> dict:
    triades = selecciona(parelles, maxim)
    return {
        "nodes": nodes(triades, set(centres)),
        "arestes": surt(triades, ids_max),
        "omeses": max(0, len(parelles) - len(triades)),
        "relacions": len(parelles),
        "ini": int(ini),
        "fi": int(fi),
        "ts_ini": hora(ini),
        "ts_fi": hora(fi),
    }


def cerca_cicle(con, o: str, d: str, ini: int, fi: int) -> list:
    """Camí més curt (en salts) pel qual els diners tornen del destí a l'origen dins la finestra:
    [(compte, compte, id_transaccio), ...] des del destí fins a l'origen, o [] si no n'hi ha."""
    if o == d:
        return []
    pare = {d: None}
    frontera = [d]
    for _ in range(SALTS_CICLE):
        if not frontera:
            break
        frontera = sorted(frontera)[:FRONTERA_MAX]
        m = ", ".join("?" * len(frontera))
        files = con.execute(
            f"SELECT origen, desti, MIN(id) FROM puntuades WHERE origen IN ({m}) "
            "AND lot BETWEEN ? AND ? GROUP BY origen, desti ORDER BY origen, desti",
            (*frontera, int(ini), int(fi)),
        ).fetchall()
        nova = []
        for a, b, i in files:
            if b == o:
                cami = [(a, b, i)]
                x = a
                while pare[x] is not None:
                    anterior, id_ = pare[x]
                    cami.append((anterior, x, id_))
                    x = anterior
                return list(reversed(cami))
            if b not in pare:
                pare[b] = (a, i)
                nova.append(b)
        frontera = nova
    return []


def forma(parelles: dict, o: str, d: str, cami: list) -> dict:
    """Indicis descriptius de la forma del moviment de diners al voltant d'una transacció."""
    claus = set(parelles)
    sortides_o = {b for a, b in claus if a == o and b != o}
    entrades_d = {a for a, b in claus if b == d and a != d}
    entrades_o = {a for a, b in claus if b == o and a != o}
    sortides_d = {b for a, b in claus if a == d and b != d}
    intermediaris = sorted(x for x in sortides_o if (x, d) in claus and x not in (o, d))
    indicis = {
        "sortides_origen": len(sortides_o),
        "entrades_desti": len(entrades_d),
        "entrades_origen": len(entrades_o),
        "sortides_desti": len(sortides_d),
        "intermediaris": len(intermediaris),
        "cicle": len(cami) + 1 if cami else 0,
    }
    suggerides = []
    if len(intermediaris) >= 2:
        suggerides.append(
            {
                "forma": "SCATTER-GATHER",
                "text": f"dispersió i concentració: {len(intermediaris)} comptes reben de "
                "l'origen i paguen al destí",
            }
        )
    if cami:
        recorregut = " a ".join([o, *[b for _, b, _ in cami]])
        suggerides.append(
            {
                "forma": "CYCLE",
                "text": f"cicle de {len(cami) + 1} comptes: {recorregut}",
            }
        )
    if len(sortides_o) >= LLINDAR_ABANIC:
        suggerides.append(
            {
                "forma": "FAN-OUT",
                "text": f"dispersió: l'origen paga a {len(sortides_o)} comptes diferents"
                + (GRAN_VOLUM_TEXT if len(sortides_o) > GRAN_VOLUM else ""),
            }
        )
    if len(entrades_d) >= LLINDAR_ABANIC:
        suggerides.append(
            {
                "forma": "FAN-IN",
                "text": f"concentració: el destí rep de {len(entrades_d)} comptes diferents"
                + (GRAN_VOLUM_TEXT if len(entrades_d) > GRAN_VOLUM else ""),
            }
        )
    return {
        "indicis": indicis,
        "suggerides": suggerides,
        "intermediaris": intermediaris[:10],
        "llindar_abanic": LLINDAR_ABANIC,
        "gran_volum": GRAN_VOLUM,
    }


# Una transacció


def transaccio(con, id_tx: int, maxim: int = ARESTES_MAX, ids_max: int = 12) -> dict:
    """Fitxa d'una transacció: puntuacions, alertes, raons, regles, veïnat i forma."""
    claus = (
        "id",
        "lot",
        "ts",
        "origen",
        "desti",
        "import_usd",
        "format",
        "p_e4",
        "p_e6",
        "z_comb",
        "p_comb",
        "alerta_comb",
        "alerta_e4",
        "alerta_e6",
        "alerta_regles",
        "punts",
        "patro",
        "espera_s",
    )
    f = con.execute(
        "SELECT id, lot, ts, origen, desti, import_usd, format, p_e4, p_e6, z_comb, p_comb, "
        "alerta_comb, alerta_e4, alerta_e6, alerta_regles, punts_regles, patro, espera_s "
        "FROM puntuades WHERE id = ?",
        (int(id_tx),),
    ).fetchone()
    if f is None:
        return {}
    t = dict(zip(claus, f, strict=True))
    mostra = acabat(con)
    t["etiqueta"], t["tipologia"] = None, None
    t["alertes"], t["raons"] = {}, {}
    for id_a, model, punt, prob, etiq, tip in con.execute(
        "SELECT id_alerta, model, puntuacio, probabilitat, etiqueta, tipologia FROM alertes "
        "WHERE id = ? ORDER BY id_alerta",
        (int(id_tx),),
    ).fetchall():
        t["alertes"][model] = {"id_alerta": id_a, "puntuacio": punt, "probabilitat": prob}
        if mostra and etiq is not None:
            t["etiqueta"], t["tipologia"] = etiq, tip
        raons = con.execute(
            "SELECT tipus, element, valor, descripcio, contribucio FROM raons "
            "WHERE id_alerta = ? ORDER BY rang",
            (id_a,),
        ).fetchall()
        if raons:
            t["raons"][model] = [
                {
                    "tipus": tipus,
                    "element": element,
                    "descripcio": text_rao(tipus, element, valor, desc),
                    "contribucio": contribucio,
                    "transaccio": (
                        int(element.split(":")[1])
                        if element and element.startswith(ex.PREFIX_ARESTA)
                        else None
                    ),
                }
                for tipus, element, valor, desc, contribucio in raons
            ]
    if not mostra:
        t["patro"] = None
    t["regles"] = [
        {"id": r, "nom": nom_regla(r), "senyal": regles_conegudes().get(r, ("", ""))[1]}
        for (r,) in con.execute(
            "SELECT regla FROM regles_activades WHERE id = ? ORDER BY regla", (int(id_tx),)
        ).fetchall()
    ]
    activades = {r["id"] for r in t["regles"]}
    t["regles_totes"] = [{**r, "activada": r["id"] in activades} for r in regles_detall()]
    t["latencia"] = latencia_lot(con, t["lot"], t.pop("espera_s"))
    context = {r["transaccio"] for r in t["raons"].get(SERVIT, []) if r["transaccio"] is not None}
    _, lot_max = limits(con)
    ini, fi = t["lot"] - FINESTRA_S, min(t["lot"] + FINESTRA_S, lot_max)
    o, d = t["origen"], t["desti"]
    parelles = agrega(
        files_veinat(con, [o, d], ini, fi), centre=t["lot"], focus=t["id"], marques=context
    )
    if context:
        m = ", ".join("?" * len(context))
        agrega(
            con.execute(f"SELECT {CAMPS} FROM puntuades WHERE id IN ({m})", sorted(context)),
            parelles,
            centre=t["lot"],
            focus=t["id"],
            marques=context,
        )
    cami = cerca_cicle(con, o, d, ini, fi)
    for a, b, i in cami:
        if (a, b) not in parelles:
            agrega(
                con.execute(f"SELECT {CAMPS} FROM puntuades WHERE id = ?", (i,)).fetchall(),
                parelles,
                centre=t["lot"],
            )
        parelles[(a, b)]["cicle"] = True
    t["forma"] = forma(parelles, o, d, cami)
    t["graf"] = graf(parelles, [o, d], maxim, ini, fi, ids_max)
    t["context"] = sorted(context)
    # Transaccions de context anteriors al període processat: l'E6 les tenia en memòria, però no
    # són a la base de dades i el quadre no les pot obrir ni dibuixar.
    presents = set()
    if context:
        m = ", ".join("?" * len(context))
        presents = {
            i
            for (i,) in con.execute(
                f"SELECT id FROM puntuades WHERE id IN ({m})", sorted(context)
            ).fetchall()
        }
    t["context_fora"] = sorted(context - presents)
    return t


def latencia_lot(con, lot: int, espera_s) -> dict:
    """Temps fins a la decisió d'una transacció: espera fins que es tanca el seu lot d'un minut
    i càlcul del lot (amb les etapes), tal com es mesura a l'avaluació de D27."""
    noms = [f"t_{e}" for e in bd.ETAPES]
    f = con.execute(
        f"SELECT {', '.join(noms)}, t_total, files FROM lots WHERE lot = ?", (int(lot),)
    ).fetchone()
    if f is None:
        return {"espera_s": espera_s, "lot_ms": None, "decisio_s": None, "etapes_ms": {}}
    lot_ms = float(f[-2]) * 1000
    return {
        "espera_s": espera_s,
        "lot_ms": lot_ms,
        "files_lot": f[-1],
        "decisio_s": (float(espera_s) if espera_s is not None else 0.0) + lot_ms / 1000,
        "etapes_ms": {e: float(v) * 1000 for e, v in zip(bd.ETAPES, f, strict=False)},
    }


def veinat(con, compte: str, ini: int, fi: int) -> dict:
    """Relacions d'un compte dins una finestra, per ampliar un gràfic des del quadre."""
    parelles = agrega(files_veinat(con, [compte], ini, fi))
    return graf(parelles, [compte], ARESTES_AMPLIACIO, ini, fi)


# Un compte


def compte(
    con,
    id_compte: str,
    maxim: int = ARESTES_MAX,
    ids_max: int = 12,
    llista_max: int = LLISTA_MAX,
    recents: bool = True,
) -> dict:
    """Fitxa d'un compte en tot el període processat."""
    c = id_compte
    s = con.execute(
        "SELECT COUNT(*), COALESCE(SUM(import_usd), 0), MIN(lot), MAX(lot), COUNT(DISTINCT desti) "
        "FROM puntuades WHERE origen = ?",
        (c,),
    ).fetchone()
    e = con.execute(
        "SELECT COUNT(*), COALESCE(SUM(import_usd), 0), MIN(lot), MAX(lot), COUNT(DISTINCT origen) "
        "FROM puntuades WHERE desti = ?",
        (c,),
    ).fetchone()
    if s[0] + e[0] == 0:
        return {}
    mostra = acabat(con)
    lot_min, lot_max = limits(con)
    primer = min(x for x in (s[2], e[2]) if x is not None)
    darrer = max(x for x in (s[3], e[3]) if x is not None)
    alerta = "(alerta_comb + alerta_e4 + alerta_e6 + alerta_regles) > 0"
    per_hora = [
        {"h": h, "entrades": ent, "sortides": sor, "n_entrades": ne, "n_sortides": ns, "alertes": a}
        for h, ent, sor, ne, ns, a in con.execute(
            "SELECT (lot / 3600) * 3600 AS h, "
            "SUM(CASE WHEN desti = ? THEN import_usd ELSE 0 END), "
            "SUM(CASE WHEN origen = ? THEN import_usd ELSE 0 END), "
            "SUM(desti = ?), SUM(origen = ?), "
            f"SUM({alerta}) FROM puntuades WHERE origen = ? OR desti = ? GROUP BY h ORDER BY h",
            (c, c, c, c, c, c),
        ).fetchall()
    ]
    contraparts = [
        {
            "compte": cp,
            "n_sortides": ns,
            "sortides": ts,
            "n_entrades": ne,
            "entrades": te,
            "alertes": a,
        }
        for cp, ns, ts, ne, te, a in con.execute(
            "SELECT CASE WHEN origen = ? THEN desti ELSE origen END AS cp, "
            "SUM(origen = ?), SUM(CASE WHEN origen = ? THEN import_usd ELSE 0 END), "
            "SUM(desti = ?), SUM(CASE WHEN desti = ? THEN import_usd ELSE 0 END), "
            f"SUM({alerta}) FROM puntuades WHERE origen = ? OR desti = ? GROUP BY cp "
            "ORDER BY SUM(import_usd) DESC, cp LIMIT ?",
            (c, c, c, c, c, c, c, CONTRAPARTS),
        ).fetchall()
    ]
    claus = (
        "id",
        "lot",
        "ts",
        "origen",
        "desti",
        "import_usd",
        "format",
        "p_comb",
        "alerta_comb",
        "alerta_e4",
        "alerta_e6",
        "alerta_regles",
    )
    camps = ", ".join(claus)

    def llista(condicio: str) -> list:
        return [
            dict(zip(claus, f, strict=True))
            for f in con.execute(
                f"SELECT {camps} FROM puntuades WHERE (origen = ? OR desti = ?){condicio} "
                "ORDER BY lot DESC, id DESC LIMIT ?",
                (c, c, llista_max),
            ).fetchall()
        ]

    alertades = llista(f" AND {alerta}")
    parelles = agrega(files_veinat(con, [c], lot_min, lot_max))
    sortida = {
        "compte": c,
        "banc": c.split("_")[0] if "_" in c else "",
        "sortides": {"n": s[0], "total": s[1], "contraparts": s[4]},
        "entrades": {"n": e[0], "total": e[1], "contraparts": e[4]},
        "primer": hora(primer),
        "darrer": hora(darrer),
        "formats": dict(
            con.execute(
                "SELECT format, COUNT(*) FROM puntuades WHERE origen = ? OR desti = ? "
                "GROUP BY format ORDER BY 2 DESC",
                (c, c),
            ).fetchall()
        ),
        "alertes_per_model": {
            m: con.execute(
                f"SELECT COUNT(*) FROM puntuades WHERE (origen = ? OR desti = ?) AND {col} = 1",
                (c, c),
            ).fetchone()[0]
            for m, col in zip(
                MODELS, ("alerta_comb", "alerta_e4", "alerta_e6", "alerta_regles"), strict=True
            )
        },
        "per_hora": per_hora,
        "contraparts": contraparts,
        "alertades": alertades,
        "recents": llista("") if recents else [],
        "graf": graf(parelles, [c], maxim, lot_min, lot_max, ids_max),
        "patrons": [],
    }
    if mostra:
        sortida["patrons"] = [
            p
            for (p,) in con.execute(
                "SELECT DISTINCT patro FROM puntuades WHERE (origen = ? OR desti = ?) "
                "AND patro IS NOT NULL ORDER BY patro",
                (c, c),
            ).fetchall()
        ]
    return sortida


def cerca(con, q: str, limit: int = 20) -> list:
    """Comptes que comencen pel text (o el contenen), per al cercador del quadre."""
    net = "".join(ch for ch in str(q).upper() if ch.isalnum() or ch == "_")
    if len(net) < 2:
        return []
    trobats = []
    for consulta, parametre in (
        ("SELECT DISTINCT {c} FROM puntuades WHERE {c} GLOB ? LIMIT ?", net + "*"),
        ("SELECT DISTINCT {c} FROM puntuades WHERE instr({c}, ?) > 0 LIMIT ?", net),
    ):
        for columna in ("origen", "desti"):
            for (x,) in con.execute(consulta.format(c=columna), (parametre, limit)).fetchall():
                if x not in trobats:
                    trobats.append(x)
        if len(trobats) >= limit:
            break
    return trobats[:limit]


# Patrons injectats (només quan ha acabat)


def patro(con, nom: str) -> dict:
    if not acabat(con):
        return {}
    info = con.execute(
        "SELECT patro, tipologia, format, potes, inici, detectat_e4, detectat_e6, detectat_comb "
        "FROM patrons WHERE patro = ?",
        (nom,),
    ).fetchone()
    if info is None:
        return {}
    claus = (
        "id",
        "lot",
        "ts",
        "origen",
        "desti",
        "import_usd",
        "format",
        "p_e4",
        "p_e6",
        "p_comb",
        "alerta_comb",
        "alerta_e4",
        "alerta_e6",
        "alerta_regles",
    )
    potes = [
        dict(zip(claus, f, strict=True))
        for f in con.execute(
            f"SELECT {', '.join(claus)} FROM puntuades WHERE patro = ? ORDER BY lot, id", (nom,)
        ).fetchall()
    ]
    parelles = agrega(
        con.execute(f"SELECT {CAMPS} FROM puntuades WHERE patro = ?", (nom,)).fetchall()
    )
    ini = min((p["lot"] for p in potes), default=0)
    fi = max((p["lot"] for p in potes), default=0)
    return {
        "patro": info[0],
        "tipologia": info[1],
        "format": info[2],
        "potes": info[3],
        "inici": info[4],
        "detectat": {"e4_s6": info[5], "e6": info[6], SERVIT: info[7]},
        "transaccions": potes,
        "graf": graf(parelles, [], ARESTES_MAX, ini, fi),
    }
