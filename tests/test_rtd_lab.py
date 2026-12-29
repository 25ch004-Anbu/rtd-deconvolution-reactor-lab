import numpy as np
import pytest

from rtd_lab.rtd import rtd_moments, segregated_first_order_conversion, tanks_in_series_e


def test_rtd_normalization_and_recovery():
    t = np.linspace(0.0, 40.0, 400)
    e = tanks_in_series_e(t, n=5.0, t_mean=6.0)
    m = rtd_moments(t, e)
    assert m["t_mean"] == pytest.approx(6.0, abs=0.05)
    assert m["N_tanks"] == pytest.approx(5.0, abs=0.1)
    assert np.trapezoid(m["E"], t) == pytest.approx(1.0, abs=1e-6)
    x = segregated_first_order_conversion(t, m["E"], 0.2)
    assert 0.5 < x < 0.8
