"""Density relations used to put volumetric meters on a mass basis.

A density spec in the balance model is one of:

``{"tag": "DI-201", "units": "kg/m3", "accuracy_abs": 1.0}``
    a measured density (inline densitometer, Coriolis density output).

``{"correlation": "<name>", "params": {...}, "w": <composition ref>, "T": <temperature ref>,
"accuracy_abs": 3.0}``
    a relation in concentration and temperature. Names:

    * ``water``: pure water, Kell-type polynomial, 0-150 degC.
    * ``linear_wT``: ``rho = (a + b w) (1 - c (T - Tref))``, the usual engineering fit
      for an aqueous solution; parameters ``a, b, c, Tref``.
    * ``poly_wT``: ``rho = sum c_ij w^i (T - Tref)^j``; parameter ``coef`` is a nested list.
    * ``table``: bilinear interpolation in a table given as ``w``, ``T`` and ``rho`` lists.

``{"value": 998.0, "accuracy_abs": 2.0}``
    a fixed density.

``w`` and ``T`` refer to a tag (``{"tag": ..., "units": ...}``) or a fixed value
(``{"value": ...}``); ``w`` is a mass fraction after unit conversion.
"""

from __future__ import annotations

import numpy as np

__all__ = ["density", "CORRELATIONS"]


def _water(T, params=None):
    T = np.asarray(T, dtype=float)
    # Kell (1975) for 0-150 degC, kg/m3
    num = (999.83952 + 16.945176 * T - 7.9870401e-3 * T**2 - 46.170461e-6 * T**3
           + 105.56302e-9 * T**4 - 280.54253e-12 * T**5)
    return num / (1.0 + 16.879850e-3 * T)


def _linear_wT(w, T, params):
    a = params.get("a", 1000.0)
    b = params["b"]
    c = params.get("c", 0.0)
    tref = params.get("Tref", 20.0)
    return (a + b * np.asarray(w, float)) * (1.0 - c * (np.asarray(T, float) - tref))


def _poly_wT(w, T, params):
    coef = params["coef"]
    tref = params.get("Tref", 20.0)
    w = np.asarray(w, float)
    dt = np.asarray(T, float) - tref
    out = np.zeros(np.broadcast(w, dt).shape)
    for i, row in enumerate(coef):
        for j, c in enumerate(row):
            out = out + c * w**i * dt**j
    return out


def _table(w, T, params):
    from scipy.interpolate import RegularGridInterpolator

    ws = np.asarray(params["w"], float)
    ts = np.asarray(params["T"], float)
    rho = np.asarray(params["rho"], float).reshape(len(ws), len(ts))
    f = RegularGridInterpolator((ws, ts), rho, bounds_error=False, fill_value=None)
    w = np.asarray(w, float)
    T = np.asarray(T, float)
    pts = np.stack(np.broadcast_arrays(w, T), axis=-1)
    return f(pts)


CORRELATIONS = {
    "water": lambda w, T, p: _water(T, p),
    "linear_wT": _linear_wT,
    "poly_wT": _poly_wT,
    "table": _table,
}


def density(name: str, w, T, params: dict | None = None):
    """Evaluate a named density relation (kg/m3) at mass fraction ``w`` and ``T`` degC."""
    if name not in CORRELATIONS:
        raise ValueError(f"unknown density correlation {name!r}; known: {sorted(CORRELATIONS)}")
    return CORRELATIONS[name](w, T, params or {})
