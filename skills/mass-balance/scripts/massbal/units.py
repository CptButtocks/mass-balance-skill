"""Engineering units: recognise what a tag measures from its units, and convert to base units.

Base units used everywhere inside the skill:

==============  =========
quantity        base unit
==============  =========
mass_flow       kg/h
volume_flow     m3/h
density         kg/m3
fraction        mass fraction (0-1)
temperature     degC
length          m
mass            kg
volume          m3
==============  =========
"""

from __future__ import annotations

import re

import numpy as np

__all__ = ["quantity_of", "to_base", "BASE_UNITS", "normalise_units"]

BASE_UNITS = {
    "mass_flow": "kg/h",
    "volume_flow": "m3/h",
    "density": "kg/m3",
    "fraction": "mass fraction",
    "temperature": "degC",
    "length": "m",
    "mass": "kg",
    "volume": "m3",
}

# factor such that base = value * factor
_FACTORS: dict[str, dict[str, float]] = {
    "mass_flow": {
        "kg/h": 1.0, "kg/hr": 1.0, "kgh": 1.0, "kg/s": 3600.0, "kg/min": 60.0,
        "t/h": 1000.0, "te/h": 1000.0, "tonne/h": 1000.0, "tph": 1000.0, "mt/h": 1000.0,
        "t/d": 1000.0 / 24.0, "tpd": 1000.0 / 24.0, "kg/d": 1.0 / 24.0,
        "lb/h": 0.45359237, "lb/hr": 0.45359237, "lbs/hr": 0.45359237, "pph": 0.45359237,
        "klb/h": 453.59237, "klb/hr": 453.59237, "lb/s": 0.45359237 * 3600.0,
        "lb/min": 0.45359237 * 60.0, "g/s": 3.6, "g/min": 0.06,
    },
    "volume_flow": {
        "m3/h": 1.0, "m3/hr": 1.0, "m³/h": 1.0, "nm3/h": None,  # normal volumes are gas; refuse
        "m3/s": 3600.0, "m3/min": 60.0, "m3/d": 1.0 / 24.0,
        "l/h": 0.001, "l/min": 0.06, "l/s": 3.6, "lpm": 0.06, "lps": 3.6,
        "gpm": 0.227124707, "usgpm": 0.227124707, "us gpm": 0.227124707,
        "igpm": 0.27276, "bbl/d": 0.158987295 / 24.0, "bpd": 0.158987295 / 24.0,
        "bbl/h": 0.158987295, "ft3/h": 0.0283168466, "cfh": 0.0283168466,
        "ft3/min": 0.0283168466 * 60.0, "cfm": 0.0283168466 * 60.0,
    },
    "density": {
        "kg/m3": 1.0, "kg/m³": 1.0, "g/l": 1.0, "g/cm3": 1000.0, "g/cc": 1000.0,
        "g/ml": 1000.0, "kg/l": 1000.0, "kg/dm3": 1000.0,
        "lb/ft3": 16.01846337, "lb/gal": 119.8264273, "sg": 999.016, "s.g.": 999.016,
    },
    "fraction": {
        "wt%": 0.01, "wt %": 0.01, "w/w%": 0.01, "%w/w": 0.01, "mass%": 0.01,
        "mass fraction": 1.0, "mass frac": 1.0, "kg/kg": 1.0, "frac": 1.0,
        "ppm": 1e-6, "ppmw": 1e-6, "mg/kg": 1e-6, "g/kg": 1e-3, "ppb": 1e-9,
        "brix": 0.01, "°brix": 0.01,
    },
    "length": {"m": 1.0, "mm": 0.001, "cm": 0.01, "ft": 0.3048, "in": 0.0254},
    "mass": {"kg": 1.0, "t": 1000.0, "te": 1000.0, "tonne": 1000.0, "lb": 0.45359237},
    "volume": {"m3": 1.0, "l": 0.001, "gal": 0.003785411784, "bbl": 0.158987295, "ft3": 0.0283168466},
}

_TEMPERATURE = {"degc", "°c", "c", "deg c", "degf", "°f", "f", "deg f", "k", "kelvin"}


def normalise_units(units: str | None) -> str:
    if units is None:
        return ""
    u = str(units).strip().lower()
    u = u.replace("³", "3").replace("·", "/").replace(" per ", "/")
    u = re.sub(r"\s*/\s*", "/", u)
    return u


def quantity_of(units: str | None) -> str | None:
    """Which physical quantity a tag measures, judged from its engineering units.

    Returns one of the keys of :data:`BASE_UNITS`, ``"percent"`` for a bare ``%``
    (ambiguous: valve position, level or concentration), or ``None``.
    """
    u = normalise_units(units)
    if not u:
        return None
    if u in _TEMPERATURE:
        return "temperature"
    if u in ("%", "pct", "percent"):
        return "percent"
    for q, table in _FACTORS.items():
        if u in table:
            return q if table[u] is not None else None
    return None


def to_base(values, units: str | None, quantity: str | None = None):
    """Convert values in ``units`` to the base unit of their quantity."""
    u = normalise_units(units)
    q = quantity or quantity_of(units)
    arr = np.asarray(values, dtype=float)
    if q == "temperature":
        if u in ("degf", "°f", "f", "deg f"):
            return (arr - 32.0) / 1.8
        if u in ("k", "kelvin"):
            return arr - 273.15
        return arr
    if q == "percent":
        # Only meaningful for a concentration; the caller decides.
        return arr * 0.01
    if q is None or q not in _FACTORS:
        raise ValueError(f"cannot convert units {units!r}")
    factor = _FACTORS[q].get(u)
    if factor is None:
        raise ValueError(f"units {units!r} are not a known {q} unit")
    return arr * factor
