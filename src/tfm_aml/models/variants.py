"""Bloc 5c: variants de l'escala preregistrades a D12 (sensibilitats) i D13 (descomposició)."""

from typing import Optional

from tfm_aml.avaluacio.execucio import carpetes
from tfm_aml.models import gbdt
from tfm_aml.variables import gfp

HISTORIAL_GRUP2 = (
    "g2_origen_contraparts_noves_1h",
    "g2_origen_contraparts_noves_6h",
    "g2_origen_contraparts_noves_24h",
    "g2_origen_recencia",
    "g2_desti_contraparts_noves_1h",
    "g2_desti_contraparts_noves_6h",
    "g2_desti_contraparts_noves_24h",
    "g2_desti_recencia",
)
HISTORIAL_PARELLA = (
    "g3_parella_n",
    "g3_parella_recencia",
    "g3_inversa_n",
    "g3_inversa_recencia",
)
ESPAI_S2 = {
    "max_depth": {"tipus": "int", "minim": 3, "maxim": 12},
    "learning_rate": {"tipus": "float", "minim": 0.03, "maxim": 0.3, "log": True},
    "min_child_weight": {"tipus": "float", "minim": 1.0, "maxim": 300.0, "log": True},
    "subsample": {"tipus": "float", "minim": 0.5, "maxim": 1.0},
    "colsample_bytree": {"tipus": "float", "minim": 0.4, "maxim": 1.0},
    "reg_lambda": {"tipus": "float", "minim": 0.1, "maxim": 300.0, "log": True},
    "reg_alpha": {"tipus": "float", "minim": 0.001, "maxim": 10.0, "log": True},
}
SENSE_CANVIS_D12 = (
    "plecs, 40 proves, mostrejador TPE amb llavor 42, podador per mediana, primera prova igual que "
    "xgb_mini, màxim de 1000 arbres, scale_pos_weight i objectiu de D11"
)
SENSE_CANVIS_D13 = (
    "plecs, 40 proves, mostrejador TPE amb llavor 42, podador per mediana, primera prova igual que "
    "xgb_mini, màxim de 1000 arbres, parada anticipada de 50 rondes, espai de cerca, "
    "scale_pos_weight i objectiu de D11"
)
ESPECIFICACIO_D12 = {
    "versio": 1,
    "signatura_d11": gbdt.signatura(),
    "models": ["e3", "e4"],
    "llavors": 5,
    "variants": {
        "s1": {
            "mode": "ajust",
            "treu": list(HISTORIAL_GRUP2 + HISTORIAL_PARELLA),
            "espai": "D11",
            "rondes_parada": 50,
        },
        "s2": {"mode": "ajust", "treu": [], "espai": ESPAI_S2, "rondes_parada": 50},
        "s3": {
            "mode": "reajust",
            "treu": [],
            "espai": "D11",
            "rondes_parada": 150,
            "parametres_de": "llavor 0 del model principal del mateix plec",
        },
    },
    "sense_canvis": SENSE_CANVIS_D12,
}
ESPECIFICACIO_D13 = {
    "versio": 1,
    "signatura_d11": gbdt.signatura(),
    "signatura_d12": gbdt.signatura(ESPECIFICACIO_D12),
    "models": ["e4"],
    "llavors": 5,
    "variants": {
        "s4": {
            "mode": "ajust",
            "treu": list(HISTORIAL_PARELLA),
            "espai": "D11",
            "rondes_parada": 50,
        },
        "s5": {"mode": "ajust", "treu": list(HISTORIAL_GRUP2), "espai": "D11", "rondes_parada": 50},
    },
    "sense_canvis": SENSE_CANVIS_D13,
}
SENSE_CANVIS_D14 = (
    "plecs, 40 proves, mostrejador TPE amb llavor 42, podador per mediana, primera prova igual que "
    "xgb_mini, màxim de 1000 arbres, parada anticipada de 50 rondes, espai de cerca, variables i "
    "objectiu de D11"
)
ESPECIFICACIO_D14 = {
    "versio": 1,
    "signatura_d11": gbdt.signatura(),
    "signatura_d12": gbdt.signatura(ESPECIFICACIO_D12),
    "signatura_d13": gbdt.signatura(ESPECIFICACIO_D13),
    "models": ["e4"],
    "llavors": 5,
    "variants": {
        "s6": {
            "mode": "ajust",
            "treu": [],
            "espai": "D11",
            "rondes_parada": 50,
            "scale_pos_weight": 1.0,
        },
    },
    "calibratge": {
        "metode": "isotònica (no decreixent), fora de rang retallada als extrems",
        "ajust": "validació del mateix plec i de la mateixa llavor",
        "avaluacio": "nucli de prova del plec (sense el tram final)",
        "models": ["e4", "e4_s6"],
        "ordenacio": "les alertes es trien amb la puntuació crua; la probabilitat calibrada només "
        "s'informa",
        "metriques": "Brier, ECE amb 10 grups de la mateixa mida per quantils de la probabilitat, "
        "i quocient entre la probabilitat mitjana i la prevalença observada",
        "paritat": "probabilitats calibrades del flux iguals a les fora de línia (rtol 1e-5, atol "
        "1e-6) per a delta 60 i 900 s",
    },
    "sense_canvis": SENSE_CANVIS_D14,
}
SENSE_CANVIS_D19 = (
    "plecs, 40 proves, mostrejador TPE amb llavor 42, podador per mediana, primera prova igual que "
    "xgb_mini, màxim de 1000 arbres, parada anticipada de 50 rondes, espai de cerca i objectiu de "
    "D11, i scale_pos_weight = 1 de D14"
)
ESPECIFICACIO_D19 = {
    "versio": 1,
    "signatura_d11": gbdt.signatura(),
    "signatura_d14": gbdt.signatura(ESPECIFICACIO_D14),
    "signatura_gfp": gfp.signatura(),
    "models": ["e4"],
    "llavors": 5,
    "variants": {
        "gfp": {
            "mode": "ajust",
            "treu": [],
            "afegeix": gfp.noms_directe(),
            "espai": "D11",
            "rondes_parada": 50,
            "scale_pos_weight": 1.0,
        },
        "gfp_sp": {
            "mode": "ajust",
            "treu": list(HISTORIAL_PARELLA),
            "afegeix": gfp.noms_directe(),
            "espai": "D11",
            "rondes_parada": 50,
            "scale_pos_weight": 1.0,
        },
        "gfp_inv": {
            "mode": "ajust",
            "treu": [],
            "afegeix": gfp.noms_invers(),
            "espai": "D11",
            "rondes_parada": 50,
            "scale_pos_weight": 1.0,
        },
    },
    "semantica": "arestes d'una en una en ordre de marca de temps; dins del minut, id ascendent "
    "(gfp i gfp_sp) o descendent (gfp_inv); cada aresta veu les anteriors i ella mateixa",
    "plataforma": "només fora de línia",
    "sense_canvis": SENSE_CANVIS_D19,
}
ESPECIFICACIO_D20 = {
    "versio": 1,
    "signatura_d11": gbdt.signatura(),
    "signatura_d14": gbdt.signatura(ESPECIFICACIO_D14),
    "signatura_d19": gbdt.signatura(ESPECIFICACIO_D19),
    "signatura_gfp": gfp.signatura(),
    "models": ["e4"],
    "llavors": 5,
    "variants": {
        "gfp_alea": {
            "mode": "ajust",
            "treu": [],
            "afegeix": gfp.noms_aleatori(),
            "espai": "D11",
            "rondes_parada": 50,
            "scale_pos_weight": 1.0,
        },
    },
    "ordre_aleatori": {"clau": "splitmix64 de id_transaccio", "llavor": gfp.LLAVOR_ALEATORI},
    "semantica": "arestes d'una en una en ordre de marca de temps; dins del minut, ordre de la "
    "clau aleatòria; cada aresta veu les anteriors i ella mateixa",
    "referencia": "e4_gfp_alea és l'E4b de referència per als blocs següents; e4_gfp es reporta "
    "com a fita superior (regla C de D19)",
    "plataforma": "només fora de línia",
    "sense_canvis": SENSE_CANVIS_D19,
}
DECISIONS = {
    "D12": ESPECIFICACIO_D12,
    "D13": ESPECIFICACIO_D13,
    "D14": ESPECIFICACIO_D14,
    "D19": ESPECIFICACIO_D19,
    "D20": ESPECIFICACIO_D20,
}
VARIANTS = {v: d for d, e in DECISIONS.items() for v in e["variants"]}


def especificacio(variant: str) -> tuple[str, dict]:
    if variant not in VARIANTS:
        raise ValueError(f"Variant desconeguda: {variant} (admeses: {', '.join(VARIANTS)})")
    decisio = VARIANTS[variant]
    return decisio, DECISIONS[decisio]


def nom_model(base: str, variant: str) -> str:
    _, e = especificacio(variant)
    if base not in e["models"]:
        raise ValueError(f"La variant {variant} només existeix per a {', '.join(e['models'])}.")
    return f"{base}_{variant}"


def columnes(base: str, variant: str) -> list[str]:
    """Columnes del model principal sense les que treu la variant, en el mateix ordre, i al final
    les que afegeix (D19)."""
    _, e = especificacio(variant)
    v = e["variants"][variant]
    treu = set(v["treu"])
    return [c for c in gbdt.columnes(base) if c not in treu] + list(v.get("afegeix", []))


def descripcio(base: str, variant: str) -> dict:
    """Descripció que fa servir escala.executa_plec."""
    decisio, e = especificacio(variant)
    v = e["variants"][variant]
    espai: Optional[dict] = None if v["espai"] == "D11" else v["espai"]
    carpeta = carpetes(base)[0] if v["mode"] == "reajust" else None
    return {
        "nom": variant,
        "decisio": decisio,
        "signatura": gbdt.signatura(e),
        "mode": v["mode"],
        "espai": espai,
        "rondes_parada": int(v["rondes_parada"]),
        "scale_pos_weight": v.get("scale_pos_weight"),
        "carpeta_parametres": carpeta,
    }
