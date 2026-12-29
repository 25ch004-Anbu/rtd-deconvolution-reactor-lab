"""RTD moments, Tanks-in-Series fitting, and segregated-flow conversion."""
from __future__ import annotations

import numpy as np
from scipy.special import gamma


def rtd_moments(t: np.ndarray, c: np.ndarray) -> dict[str, object]:
    c_pos = np.maximum(c, 0.0)
    area = float(np.trapezoid(c_pos, t))
    e = c_pos / max(area, 1e-12)
    f = np.concatenate([[0.0], np.cumsum(0.5 * (e[1:] + e[:-1]) * np.diff(t))])
    t_mean = float(np.trapezoid(t * e, t))
    var = float(np.trapezoid(((t - t_mean) ** 2) * e, t))
    n_tis = (t_mean**2) / max(var, 1e-12)
    return {"E": e, "F": f, "area": area, "t_mean": t_mean, "variance": var, "sigma_theta2": var / (t_mean**2), "N_tanks": n_tis}


def tanks_in_series_e(t: np.ndarray, n: float, t_mean: float) -> np.ndarray:
    theta = np.maximum(t / t_mean, 1e-12)
    return (n**n) * (theta ** (n - 1.0)) * np.exp(-n * theta) / (t_mean * gamma(n))


def segregated_first_order_conversion(t: np.ndarray, e: np.ndarray, k: float) -> float:
    return float(1.0 - np.trapezoid(np.exp(-k * t) * e, t))
