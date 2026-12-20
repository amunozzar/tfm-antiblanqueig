"""Proves del sistema i del quadre de comandament de D27 (Bloc 10b)."""

from datetime import datetime

import numpy as np
import polars as pl
import pytest

from tfm_aml.plataforma import explicacio as ex
from tfm_aml.plataforma import injeccio, quadre


def esquema():
    return pl.Schema(
        {
            "amount_paid": pl.Float64,
            "autobucle": pl.Boolean,
            "compte_desti": pl.String,
            "compte_origen": pl.String,
            "id_transaccio": pl.UInt32,
            "import_pagat_usd": pl.Float64,
            "import_rebut_usd": pl.Float64,
            "log_import": pl.Float64,
            "mateix_banc": pl.Boolean,
            "moneda_diferent": pl.Boolean,
            "payment_currency": pl.String,
            "payment_format": pl.String,
            "timestamp": pl.Datetime("us"),
        }
    )


def test_la_injeccio_es_la_de_d15():
    inici, final = datetime(2022, 9, 7, 8, 0), datetime(2022, 9, 9, 0, 0)
    taula, patro_de, patrons = injeccio.genera(inici, final, 1000, esquema())
    assert len(patrons) == 40
    assert taula.height == sum(p["potes"] for p in patrons) == len(patro_de)
    assert taula["id_transaccio"].to_list() == list(range(1000, 1000 + taula.height))
    assert taula.schema == esquema()
    # Mateix ordre de patrons que el sistema antic (sistema_d60.json de D15).
    primers = []
    for p in patrons:
        clau = f"{p['tipologia']} {p['format']}"
        if clau not in primers:
            primers.append(clau)
    assert primers[:3] == ["SCATTER-GATHER Wire", "CYCLE ACH", "FAN-IN ACH"]
    comptes = set(taula["compte_origen"]).union(taula["compte_desti"])
    assert all(c.startswith("INJ") for c in comptes)


def test_les_potes_de_cada_tipologia():
    assert injeccio.potes("FAN-IN", 3) == [(1, 0), (2, 0), (3, 0)]
    assert injeccio.potes("CYCLE", 3) == [(0, 1), (1, 2), (2, 0)]
    assert len(injeccio.potes("SCATTER-GATHER", 8)) == 8


def test_descripcions_llegibles():
    assert ex.descriu("g1_format", 0.0) == "format de pagament: ACH"
    assert ex.descriu("g2_origen_sortides_24h", 3.0) == "pagaments sortints de l'origen (24h): 3"
    assert ex.descriu("g3_parella_n", 0.0).startswith("transferències anteriors d'aquest origen")
    assert ex.descriu("g2_desti_recencia", float("nan")).endswith("cap d'anterior")
    assert ex.descriu("g3_parella_recencia", np.float32("nan")).endswith("cap d'anterior")
    assert ex.descriu("g2_origen_sortides_24h", np.float32("nan")).endswith("sense dada")
    assert ex.text_import(16118.03) == "16.118,03"
    assert ex.grup_de("g3_cicles2_24h") == "Grup 3"
    assert ex.grup_de("aresta:12") == "Context"


def test_les_raons_de_la_combinacio_separen_el_format():
    noms = ["g1_format", "g2_origen_sortides_24h", "g1_log_import"]
    raons = ex.raons_comb(
        noms,
        np.array([0.0, 4.0, 3.5]),
        np.array([4.0, 1.0, -0.5]),
        np.array([77]),
        np.array([3.0]),
        lambda i: f"transacció {i}",
        {"e4_s6": 1.0, "e6": 1.0},
    )
    assert raons[0]["tipus"] == "condicio" and raons[0]["element"] == "g1_format"
    assert [r["element"] for r in raons[1:]] == [
        "aresta:77",
        "g2_origen_sortides_24h",
        "g1_log_import",
    ]
    assert raons[1]["contribucio"] == pytest.approx(1.5)
    assert ex.coherent(raons)
    assert not ex.coherent([raons[0], {"tipus": "variable", "element": "g1_log_import"}])


def test_el_mapa_dels_atributs_coincideix_amb_l_amplada():
    from tfm_aml.models.logistica import columnes
    from tfm_aml.plataforma.gnn_flux import aplica_atributs

    atributs = {
        "numeriques": {
            n: {"mediana": 0.0, "mitjana": 0.0, "desviacio": 1.0}
            for n in ("g1_log_import", "g1_hora_sin", "g1_hora_cos", "g1_log_diferencia_import")
        },
        "categoriques": {"g1_format": [0, 1, 3], "g1_moneda_pagada": [0, 2]},
    }
    mapa = ex.mapa_atributs(atributs)
    amplada = aplica_atributs(np.zeros((1, len(columnes()))), columnes(), atributs).shape[1]
    assert max(c for m in mapa.values() for c in m["columnes"]) == amplada - 1
    assert list(mapa["g1_format"]["valors"]) == [0, 1, 3]


def test_el_control_limita_la_velocitat():
    c = quadre.Control(60)
    c.aplica("velocitat", 10**6)
    c.aplica("pausa")
    assert c.estat() == {"velocitat": 3600.0, "pausa": True, "maxim": False}
    c.aplica("continua")
    assert not c.estat()["pausa"]
    c.aplica("maxim")
    assert c.estat()["maxim"]
    c.aplica("velocitat", 60)
    assert c.estat() == {"velocitat": 60.0, "pausa": False, "maxim": False}


def test_la_pagina_no_te_caracters_prohibits():
    from tfm_aml.plataforma.pagina import HTML

    assert chr(124) not in HTML and "=" * 4 not in HTML and "/*DADES*/null" in HTML


def test_els_costos_de_d15():
    from tfm_aml.plataforma.sistema import costos

    c = costos(encerts=8, alertes=10, positius=20, dies=2.0, raons=[10])
    assert c["r10"]["cost_dia"] == pytest.approx((10 * 12 + 2) / 2)
    assert c["r10"]["cost_relatiu"] == pytest.approx(122 / 200)
