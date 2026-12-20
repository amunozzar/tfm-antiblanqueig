"""Proves del Bloc 2 (anàlisi exploratòria) amb dades sintètiques petites."""

from datetime import date, datetime, timedelta

import numpy as np
import polars as pl

from tfm_aml.eda import camuflatge, comu, etiquetes, regles, temporal


def marques_per_hora(recomptes: list[int]) -> pl.Series:
    inici = datetime(2022, 9, 1)
    marques = [inici + timedelta(hours=h) for h, n in enumerate(recomptes) for _ in range(n)]
    return pl.Series("timestamp", marques)


# Tram final


def test_el_tram_final_comenca_despres_de_l_ultima_hora_de_nucli():
    marques = marques_per_hora([250, 300, 220, 10, 0, 5])
    tall, per_hora = comu.tall_final(marques, minim=200)
    assert tall == datetime(2022, 9, 1, 3)
    assert per_hora["n"].to_list() == [250, 300, 220, 10, 5]


def test_una_hora_de_nucli_aillada_despres_d_un_buit_allarga_el_nucli():
    marques = marques_per_hora([250, 5, 260, 5])
    tall, _ = comu.tall_final(marques, minim=200)
    assert tall == datetime(2022, 9, 1, 3)


# Estadístics


def test_nombre_de_decimals():
    imports = np.array([100.0, 12.5, 0.07, 3.14159, 0.123456789])
    assert comu.n_decimals(imports).tolist() == [0, 1, 2, 5, 8]


def test_el_psi_de_dues_distribucions_iguals_es_zero_i_creix_amb_la_diferencia():
    assert comu.psi_recomptes([10, 20, 30], [1, 2, 3]) == 0.0
    assert comu.psi_recomptes([10, 20, 30], [30, 20, 10]) > 0.25
    assert comu.psi_categorica({"a": 5, "b": 5}, {"a": 5, "c": 5}) > 1


def test_la_fila_d_efecte_retorna_none_amb_grups_petits():
    assert comu.fila_efecte("x", np.arange(15), [1] * 5 + [0] * 10) is None
    fila = comu.fila_efecte("x", np.arange(30), [0] * 15 + [1] * 15)
    assert fila["auc"] == 1.0 and fila["rank_biserial"] == 1.0


def test_el_sostre_de_recall_limita_els_positius_de_cada_dia():
    transaccions = pl.DataFrame(
        {"dia": [date(2022, 9, 1)] * 5 + [date(2022, 9, 2)] * 2, "is_laundering": [1] * 7}
    )
    assert temporal.sostre(transaccions, 2) == 4 / 7
    assert temporal.sostre(transaccions, 10) == 1.0


def test_prevalenca_per_variable():
    taula = pl.DataFrame({"is_laundering": [1, 0, 0, 1], "f": ["a", "a", "b", "b"]})
    resultat = etiquetes.prevalenca_per(taula, "f")
    assert resultat["prevalenca"].to_list() == [0.5, 0.5]
    assert resultat["quota_positius"].to_list() == [0.5, 0.5]


# Finestres de les regles


def test_les_finestres_de_24_hores_exclouen_el_mateix_minut_i_les_antigues():
    inici = datetime(2022, 9, 1)
    taula = pl.DataFrame(
        {
            "id_transaccio": [0, 1, 2, 3],
            "timestamp": [inici, inici, inici + timedelta(hours=1), inici + timedelta(hours=25)],
            "compte_origen": ["A", "A", "A", "A"],
            "compte_desti": ["B", "C", "B", "B"],
        }
    )
    resultat = regles.afegeix_velocitat(taula)
    assert resultat["n_sortints_24h"].to_list() == [0, 0, 2, 1]
    assert resultat["n_entrants_24h"].to_list() == [0, 0, 1, 1]


# Traducció de les taules antigues


# Estil de les figures


# Marques del cribratge (D16)


def fila_cribratge(**valors) -> dict:
    fila = {"binaria": True, "auc_simetrica": 0.55, "n_grup": 1000}
    return {**fila, **valors}


def test_regla_de_les_marques_del_cribratge():
    prevalenca = 0.001
    decideix = camuflatge.decideix_marca
    assert (
        decideix(fila_cribratge(lift_grup=7.5, quota_positius_grup=0.83), prevalenca) == "drecera"
    )
    assert (
        decideix(fila_cribratge(lift_grup=3.43, quota_positius_grup=0.06), prevalenca)
        == "enriquida"
    )
    assert decideix(fila_cribratge(lift_grup=3.43, quota_positius_grup=0.04), prevalenca) == ""
    exclosa = fila_cribratge(lift_grup=0.0, quota_positius_grup=0.0, n_grup=20000)
    assert decideix(exclosa, prevalenca) == "exclusio_estructural"
    continua = {"binaria": False, "auc_simetrica": 0.95, "n_grup": None}
    assert decideix(continua, prevalenca) == "drecera"
