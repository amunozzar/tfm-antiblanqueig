"""Mesura de l'energia i de les emissions d'un càlcul amb CodeCarbon (Courty et al., 2024)."""

import logging
from collections.abc import Iterator
from contextlib import contextmanager, suppress

PAIS = "ESP"


@contextmanager
def mesura_emissions(projecte: str, caixa: dict) -> Iterator[None]:
    """Desa a caixa["kg_co2"] els quilograms de CO2 equivalent emesos dins del bloc."""
    caixa["kg_co2"] = float("nan")
    mesurador = None
    try:
        from codecarbon import OfflineEmissionsTracker

        logging.getLogger("codecarbon").setLevel(logging.ERROR)
        mesurador = OfflineEmissionsTracker(
            project_name=projecte, country_iso_code=PAIS, output_methods=[], log_level="error"
        )
        mesurador.start()
    except Exception:
        mesurador = None
    try:
        yield
    finally:
        if mesurador is not None:
            with suppress(Exception):
                caixa["kg_co2"] = float(mesurador.stop())
