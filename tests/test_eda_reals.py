"""Comprovacions sobre les sortides reals del Bloc 2 (s'ometen si encara no s'han generat)."""

import json

import pytest

from tfm_aml.eda.comu import RUTA_EDA
from tfm_aml.memoria.estil import RUTA_FIGURES

pytestmark = pytest.mark.skipif(
    not (RUTA_EDA / "seguiment" / "resum.json").exists(),
    reason="Executa primer «python -m tfm_aml bloc2 tot»",
)
SORTIDES = [
    "qualitat/comprovacions.csv",
    "qualitat/duplicats.json",
    "qualitat/imports_per_classe.csv",
    "qualitat/format_per_moneda_diferent.csv",
    "qualitat/comptes_en_diversos_bancs.csv",
    "qualitat/col_lisions_bancs.csv",
    "qualitat/preu_bitcoin.csv",
    "etiquetes/prevalenca_per_particio.csv",
    "etiquetes/prevalenca_per_tram_final.csv",
    "etiquetes/prevalenca_per_payment_format.csv",
    "etiquetes/prevalenca_per_payment_currency.csv",
    "etiquetes/prevalenca_per_receiving_currency.csv",
    "etiquetes/prevalenca_per_moneda_diferent.csv",
    "etiquetes/prevalenca_per_mateix_banc.csv",
    "etiquetes/prevalenca_per_autobucle.csv",
    "etiquetes/prevalenca_per_dia_setmana.csv",
    "etiquetes/tipologies.csv",
    "etiquetes/tipologies_per_particio.csv",
    "etiquetes/tipologies_per_dia.csv",
    "etiquetes/tipologies_tram_final.csv",
    "etiquetes/durada_intents.csv",
    "etiquetes/perfil_sense_tipologia.csv",
    "etiquetes/resum.json",
    "temporal/per_dia.csv",
    "temporal/nucli_i_tram_final.csv",
    "temporal/perfil_horari.csv",
    "temporal/politiques_tram_final.csv",
    "temporal/sostre_pressupost.csv",
    "temporal/resum.json",
    "deriva/deriva_llarga_arrencada0h.csv",
    "deriva/deriva_llarga_arrencada24h.csv",
    "deriva/deriva_arrencada0h.csv",
    "deriva/deriva_arrencada24h.csv",
    "xarxa/resum_graus.json",
    "xarxa/implicats_vs_normals.csv",
    "artefactes/decimals.csv",
    "artefactes/imports_rodons.csv",
    "artefactes/benford.json",
    "artefactes/intervals_per_classe.csv",
    "artefactes/regularitat_comptes.csv",
    "camuflatge/camuflatge.json",
    "camuflatge/aillament.json",
    "camuflatge/cribratge_dreceres.csv",
    "regles/llindars.json",
    "regles/linia_base_regles.csv",
    "seguiment/format_per_dia.csv",
    "seguiment/moneda_per_particio.csv",
    "seguiment/intents_entre_particions.csv",
    "seguiment/minut_mes_carregat_per_dia.csv",
    "seguiment/hora0_per_dia.csv",
    "seguiment/prevalenca_despres_arrencada.csv",
    "temporal/per_hora.csv",
    "xarxa/distribucio_graus.csv",
    "seguiment/primeres_hores_dia1.csv",
    "seguiment/minuts_mes_carregats.csv",
    "seguiment/perfil_horari_sense_dia1.csv",
    "seguiment/autobucles_per_format.csv",
    "seguiment/riyal_per_tipologia.csv",
    "seguiment/resum.json",
]
FIGURES = [
    "prevalenca_per_format",
    "tipologies_per_dia",
    "volum_diari",
    "tram_final_per_hora",
    "perfil_horari",
    "graus_comptes",
]


def llegeix(nom: str) -> dict:
    return json.loads((RUTA_EDA / nom).read_text(encoding="utf-8"))


def test_hi_son_totes_les_sortides():
    fitxers = SORTIDES
    falten = [f for f in fitxers if not (RUTA_EDA / f).is_file()]
    assert not falten


def test_hi_son_les_sis_figures_en_pdf_i_png():
    for nom in FIGURES:
        for extensio in ("pdf", "png"):
            assert (RUTA_FIGURES / "eda" / f"{nom}.{extensio}").is_file()


def test_xifres_conegudes_de_hi_small():
    etiquetes = llegeix("etiquetes/resum.json")
    assert etiquetes["n"] == 5078345 and etiquetes["n_positius"] == 5177
    temporal = llegeix("temporal/resum.json")
    assert temporal["tall_final"] == "2022-09-11 00:00:00"
    assert temporal["politica_recomanada"] == "C"
