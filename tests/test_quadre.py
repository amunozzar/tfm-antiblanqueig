"""Proves de les consultes, l'API i la còpia estàtica del quadre de comandament (Bloc 10b, D27).

La base de dades de prova és un petit món fet a mà: la transacció 1 (O paga a D) té un cicle de
tornada (D a X i X a O), dos intermediaris (O a I1 i I1 a D, O a I2 i I2 a D) i una dispersió
(O paga a D, I1, I2, F1 i F2) i una concentració (D rep d'O, I1 i I2).
"""

import base64
import gzip
import json
import time

import numpy as np
import pytest

from tfm_aml.plataforma import bd, quadre
from tfm_aml.plataforma import consultes as q
from tfm_aml.plataforma.especificacio import SERVIT

BASE = 1662537600  # 2022-09-07 08:00


def fila(id_, minut, o, d, imp, comb=0, e4=0, e6=0, regles=0, patro=None):
    lot = BASE + 60 * minut
    ts = time.strftime("%Y-%m-%d %H:%M", time.gmtime(lot))
    return (
        id_,
        lot,
        ts,
        o,
        d,
        imp,
        "ACH",
        0.1,
        0.2,
        1.0,
        0.3,
        comb,
        e4,
        e6,
        regles,
        0.0,
        patro,
        30.0,
    )


def mon(tmp_path, fase="directe"):
    ruta = tmp_path / "prova.sqlite"
    con = bd.obre(ruta)
    bd.desa_valor(con, "fase", fase)
    files = [
        fila(1, 10, "O", "D", 5000.0, comb=1, e4=1),
        fila(2, 20, "D", "X", 4900.0),
        fila(3, 30, "X", "O", 4800.0, e6=1),
        fila(4, 5, "O", "I1", 1000.0),
        fila(5, 6, "I1", "D", 990.0),
        fila(6, 7, "O", "I2", 1000.0),
        fila(7, 8, "I2", "D", 980.0),
        fila(8, 9, "O", "F1", 10.0),
        fila(9, 9, "O", "F2", 10.0, regles=1),
        fila(10, 3000, "Z", "W", 70.0),
        fila(11, 40, "INJ000_01", "INJ000_00", 15000.0, comb=1, patro="P000"),
    ]
    con.executemany(f"INSERT INTO puntuades VALUES ({', '.join('?' * 18)})", files)
    for minut in (3, 3000):
        con.execute(
            f"INSERT INTO lots VALUES ({', '.join('?' * (len(bd.ETAPES) + 6))})",
            (BASE + 60 * minut, "x", 1, 1, *[0.001] * len(bd.ETAPES), 0.01, 30.0),
        )
    alertes = [
        (1, 1, BASE + 600, SERVIT, 2.0, 0.97, None, 1, "CYCLE"),
        (2, 1, BASE + 600, "e4_s6", 0.9, 0.8, None, 1, "CYCLE"),
        (3, 3, BASE + 1800, "e6", 0.7, None, None, 0, ""),
        (4, 9, BASE + 540, "regles", 1.0, None, None, 0, ""),
        (5, 11, BASE + 2400, SERVIT, 3.0, 0.99, "P000", None, None),
    ]
    con.executemany("INSERT INTO alertes VALUES (?,?,?,?,?,?,?,?,?)", alertes)
    raons = [
        (1, 1, "condicio", "g1_format", "format de pagament: ACH", 0.0, 2.0),
        (1, 2, "variable", "g3_parella_recencia", "temps ...: nan", None, 0.5),
        (
            1,
            3,
            "aresta",
            "aresta:3",
            "transacció del 2022-09-07 08:30: X a O, 4,800.00 USD, ACH",
            None,
            0.4,
        ),
        (2, 1, "variable", "g2_origen_sortides_24h", "pagaments...", 3.0, 0.3),
    ]
    con.executemany("INSERT INTO raons VALUES (?,?,?,?,?,?,?)", raons)
    con.execute("INSERT INTO regles_activades VALUES (9, 'R2')")
    con.execute(
        "INSERT INTO patrons VALUES ('P000', 'FAN-IN', 'ACH', 0, 1, '2022-09-07 08:40', 0, 0, 1, "
        "0, 0, 1, 0, 1, 'x')"
    )
    con.commit()
    return ruta, con


def test_les_alertes_no_mostren_etiquetes_ni_patrons_en_directe(tmp_path):
    ruta, con = mon(tmp_path)
    llista = q.alertes(bd.lectura(ruta))
    assert [a["model"] for a in llista] == [SERVIT, "e4_s6", "e6", "regles", SERVIT]
    assert all(a["etiqueta"] is None and a["patro"] is None for a in llista)
    # El motiu es torna a escriure a partir de l'element i el valor desats.
    assert llista[0]["motiu"].endswith("cap d'anterior")
    assert llista[3]["motiu"].startswith("regles: R2")
    assert [a["id_alerta"] for a in q.alertes(bd.lectura(ruta), 3)] == [4, 5]
    bd.desa_valor(con, "fase", "acabat")
    con.commit()
    acabades = q.alertes(bd.lectura(ruta))
    assert acabades[0]["etiqueta"] == 1 and acabades[4]["patro"] == "P000"


def test_els_textos_antics_es_corregeixen_en_llegir():
    antic = "transacció del 2022-09-07 08:30: X a O, 16,118.03 USD, ACH"
    assert q.text_rao("aresta", "aresta:3", None, antic).endswith("16.118,03 USD, ACH")
    nou = "transacció del 2022-09-07 08:30: X a O, 16.118,03 USD, ACH"
    assert q.text_rao("aresta", "aresta:3", None, nou) == nou
    assert q.text_rao("variable", "g3_parella_recencia", None, "x: nan").endswith("cap d'anterior")


def test_la_fitxa_de_la_transaccio_troba_el_cicle_i_la_forma(tmp_path):
    ruta, _ = mon(tmp_path)
    t = q.transaccio(bd.lectura(ruta), 1)
    assert set(t["alertes"]) == {SERVIT, "e4_s6"} and t["etiqueta"] is None
    assert t["context"] == [3]
    assert t["raons"][SERVIT][2]["transaccio"] == 3
    f = t["forma"]
    assert f["indicis"]["cicle"] == 3 and f["indicis"]["intermediaris"] == 2
    assert f["indicis"]["sortides_origen"] == 5 and f["indicis"]["entrades_desti"] == 3
    assert {s["forma"] for s in f["suggerides"]} == {"CYCLE", "SCATTER-GATHER", "FAN-OUT", "FAN-IN"}
    arestes = {(a["origen"], a["desti"]): a for a in t["graf"]["arestes"]}
    assert arestes[("O", "D")]["focus"] and arestes[("X", "O")]["context"]
    assert arestes[("D", "X")]["cicle"] and arestes[("D", "X")]["posterior"]
    assert ("Z", "W") not in arestes
    assert {n["id"] for n in t["graf"]["nodes"] if n["centre"]} == {"O", "D"}
    assert q.transaccio(bd.lectura(ruta), 999) == {}


def test_la_fitxa_del_compte_i_el_cercador(tmp_path):
    ruta, _ = mon(tmp_path)
    con = bd.lectura(ruta)
    c = q.compte(con, "O")
    assert c["sortides"]["n"] == 5 and c["entrades"]["n"] == 1
    assert c["sortides"]["total"] == 5000.0 + 1000.0 + 1000.0 + 10.0 + 10.0
    assert c["alertes_per_model"] == {SERVIT: 1, "e4_s6": 1, "e6": 1, "regles": 1}
    assert c["contraparts"][0]["compte"] == "D" and c["patrons"] == []
    assert len(c["graf"]["arestes"]) == 6
    assert sum(h["sortides"] for h in c["per_hora"]) == c["sortides"]["total"]
    assert q.compte(con, "NO_EXISTEIX") == {}
    assert q.cerca(con, "inj") == ["INJ000_01", "INJ000_00"]
    assert q.cerca(con, "000_0") == ["INJ000_01", "INJ000_00"]
    assert q.cerca(con, "*") == [] and q.cerca(con, "[a") == []


def test_el_patro_nomes_es_veu_quan_ha_acabat(tmp_path):
    ruta, con = mon(tmp_path)
    assert q.patro(bd.lectura(ruta), "P000") == {}
    bd.desa_valor(con, "fase", "acabat")
    con.commit()
    p = q.patro(bd.lectura(ruta), "P000")
    assert p["tipologia"] == "FAN-IN" and len(p["transaccions"]) == 1
    assert p["detectat"][SERVIT] == 1 and len(p["graf"]["arestes"]) == 1


def test_l_api_del_servidor(tmp_path):
    ruta, _ = mon(tmp_path)
    con = bd.lectura(ruta)
    assert quadre.respon_api(con, "estat", {})["transaccions"] == 11
    assert len(quadre.respon_api(con, "alertes", {"des_de": ["2"]})) == 3
    assert quadre.respon_api(con, "transaccio", {"id": ["1"]})["id"] == 1
    assert quadre.respon_api(con, "compte", {"id": ["D"]})["compte"] == "D"
    v = quadre.respon_api(
        con, "veinat", {"compte": ["X"], "ini": [str(BASE)], "fi": [str(BASE + 9e3)]}
    )
    assert {(a["origen"], a["desti"]) for a in v["arestes"]} == {("D", "X"), ("X", "O")}
    assert quadre.respon_api(con, "cerca", {"q": ["INJ"]})[0].startswith("INJ")
    assert quadre.respon_api(con, "res", {}) is None


def test_neteja_per_a_json():
    x = q.neteja({"a": float("nan"), "b": np.float32(0.123456789), "c": [np.int64(3), True]})
    assert x == {"a": None, "b": float(np.float32(0.123456789)), "c": [3, True]}
    assert q.neteja(0.123456789, 3) == 0.123
    json.dumps(x, allow_nan=False)


def test_la_copia_estatica_porta_les_fitxes_comprimides(tmp_path):
    ruta, con = mon(tmp_path)
    bd.desa_valor(con, "fase", "acabat")
    con.commit()
    html = tmp_path / "quadre.html"
    quadre.desa_estatic(ruta, html)
    text = html.read_text(encoding="utf-8")
    assert "/*DADES*/null" not in text and chr(124) not in text
    inici = text.index("let DADES = ") + len("let DADES = ")
    final = text.index(";", inici)
    dades = json.loads(
        gzip.decompress(base64.b64decode(json.loads(text[inici:final])["comprimit"]))
    )
    assert len(dades["alertes"]) == 5
    assert {"transaccio/1", "transaccio/11", "compte/O", "compte/INJ000_00", "patro/P000"} <= set(
        dades["respostes"]
    )
    assert dades["respostes"]["compte/O"]["recents"] == []


def test_latencia_regles_i_context_de_la_fitxa(tmp_path):
    ruta, con = mon(tmp_path)
    t = q.transaccio(bd.lectura(ruta), 1)
    # Sense fila del lot, només hi ha l'espera.
    assert t["latencia"]["lot_ms"] is None and t["latencia"]["espera_s"] == 30.0
    etapes = [0.002] * len(bd.ETAPES)
    con.execute(
        f"INSERT INTO lots VALUES ({', '.join('?' * (len(bd.ETAPES) + 6))})",
        (BASE + 600, "x", 7, 7, *etapes, 0.05, 30.0),
    )
    con.execute("INSERT INTO raons VALUES (1, 4, 'aresta', 'aresta:999', 'antiga', NULL, 0.1)")
    con.commit()
    t = q.transaccio(bd.lectura(ruta), 1)
    lat = t["latencia"]
    assert lat["files_lot"] == 7 and abs(lat["lot_ms"] - 50.0) < 1e-9
    assert abs(lat["decisio_s"] - 30.05) < 1e-9 and set(lat["etapes_ms"]) == set(bd.ETAPES)
    # La transacció de context 999 és anterior al període: no és a la base de dades.
    assert t["context"] == [3, 999] and t["context_fora"] == [999]
    regles = {r["id"]: r for r in q.transaccio(bd.lectura(ruta), 9)["regles_totes"]}
    if regles:
        assert regles["R2"]["activada"] and not regles["R1"]["activada"]
        assert all(r["condicions"] for r in regles.values())


def test_text_de_les_condicions_de_les_regles():
    assert q.text_condicio({"columna": "import_pagat_usd", "op": ">=", "valor": 1234.5}) == (
        "import pagat \u2265 1.234,50 USD"
    )
    assert q.text_condicio({"columna": "payment_format", "en": ["Bitcoin", "Cash"]}) == (
        "format de pagament: Bitcoin o Cash"
    )
    assert q.text_condicio({"columna": "g1_moneda_diferent", "op": "==", "valor": 1}) == (
        "canvi de moneda: sí"
    )
    assert q.text_condicio(
        {"columna": "g2_origen_sortides_24h", "op": ">=", "valor": 9491.0}
    ).endswith("\u2265 9.491")


def test_la_latencia_recent_porta_la_serie_dels_lots(tmp_path):
    ruta, _ = mon(tmp_path)
    lat = q.latencia_recent(bd.lectura(ruta))
    assert lat["lots"] == 2 and [s[0] for s in lat["serie"]] == [BASE + 180, BASE + 180000]
    assert abs(lat["decisio_p95_s"] - (30.0 + 0.01)) < 1e-9 and lat["limit_decisio_s"] == 120.0


def test_revisions_de_l_analista(tmp_path):
    from tfm_aml.plataforma import revisions as rv

    ruta = tmp_path / "sistema.sqlite"
    assert rv.ruta_revisions(ruta).name == "sistema_revisions.sqlite"
    assert rv.llegeix(ruta) == {}
    r = rv.desa(ruta, 7, True)
    assert r["investigada"] and r["resultat"] == "" and rv.llegeix(ruta)[7]["investigada"]
    # Un resultat implica que s'ha investigat.
    assert rv.desa(ruta, 8, False, "sospitosa", "es comunica")["investigada"]
    assert rv.llegeix(ruta)[8]["nota"] == "es comunica"
    with pytest.raises(ValueError):
        rv.desa(ruta, 9, True, "inventat")
    # Desmarcar sense nota l'esborra; amb nota, la conserva sense marcar.
    rv.desa(ruta, 7, False)
    assert 7 not in rv.llegeix(ruta)
    rv.desa(ruta, 8, False, "", "pendent de documents")
    assert rv.llegeix(ruta)[8] == {**rv.llegeix(ruta)[8], "investigada": False, "resultat": ""}
    # L'historial guarda cada canvi, també els que s'han desfet, amb el temps de revisió.
    rv.desa(ruta, 10, True, "falsa_alarma", segons=42.5)
    hist = rv.historial(ruta)
    assert [c["id"] for c in hist] == [7, 8, 7, 8, 10]
    assert hist[-1]["segons"] == 42.5 and hist[-1]["investigada"] and hist[0]["segons"] is None
    assert [c["resultat"] for c in rv.historial(ruta, 8)] == ["sospitosa", ""]
    with pytest.raises(ValueError):
        rv.desa(ruta, 11, True, segons=-1)
    rv.esborra(ruta)
    assert rv.llegeix(ruta) == {} and rv.historial(ruta) == []


def test_esborrar_les_revisions_les_arxiva(tmp_path):
    from tfm_aml.plataforma import revisions as rv

    ruta = tmp_path / "sistema.sqlite"
    assert rv.arxiva(ruta) is None
    rv.desa(ruta, 1, True)
    rv.desa(ruta, 2, True, "sospitosa")
    r = rv.arxiva(ruta)
    assert r["revisions"] == 2 and r["arxiu"].startswith("sistema_revisions_esborrades_")
    assert (tmp_path / r["arxiu"]).exists() and rv.llegeix(ruta) == {} and rv.historial(ruta) == []
