"""Rutes del projecte i lectura dels fitxers de configuració."""

from pathlib import Path
from typing import Any

import yaml

ARREL = Path(__file__).resolve().parents[2]
RUTA_CONFIGS = ARREL / "configs"
RUTA_DADES = ARREL / "data"
RUTA_DADES_ORIGINALS = RUTA_DADES / "raw"
RUTA_DADES_INTERMEDIES = RUTA_DADES / "interim"
RUTA_DADES_PROCESSADES = RUTA_DADES / "processed"
RUTA_INFORMES = ARREL / "reports"
RUTA_REGISTRES_EXECUCIO = ARREL / "logs"


def carrega_yaml(nom: str) -> dict[str, Any]:
    """Llegeix un fitxer YAML de la carpeta configs."""
    with open(RUTA_CONFIGS / nom, encoding="utf-8") as fitxer:
        return yaml.safe_load(fitxer) or {}
