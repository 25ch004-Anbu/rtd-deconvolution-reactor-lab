from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from rtd_lab.rtd import rtd_moments, segregated_first_order_conversion, tanks_in_series_e


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    t = np.linspace(0.0, 25.0, 250)
    c_true = 10.0 * tanks_in_series_e(t, n=4.2, t_mean=6.0)
    m = rtd_moments(t, c_true)
    e_fit = tanks_in_series_e(t, m["N_tanks"], m["t_mean"])
    x_seg = segregated_first_order_conversion(t, m["E"], k=0.25)
    x_pfr = 1.0 - float(np.exp(-0.25 * m["t_mean"]))
    x_cstr = (0.25 * m["t_mean"]) / (1.0 + 0.25 * m["t_mean"])

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.4), dpi=180)
    axes[0].plot(t, m["E"], lw=2, label="Measured E(t) (synthetic)")
    axes[0].plot(t, e_fit, "--", lw=1.8, label=f"TIS Fit (N={m['N_tanks']:.2f})")
    axes[0].set(xlabel="Time (min)", ylabel="E(t) (1/min)", title="RTD Curve & Tanks-in-Series Fit")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].plot(t, m["F"], color="#0f766e", lw=2)
    axes[1].set(xlabel="Time (min)", ylabel="F(t)", title="Cumulative Age Distribution F(t)")
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    summary = {"project_id": "B-03", "data_origin": "synthetic_pulse_tracer", "t_mean": m["t_mean"], "N_tanks": m["N_tanks"], "X_segregated": x_seg, "X_PFR": x_pfr, "X_CSTR": x_cstr}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# B-03 Verification Report\n\n- **Mean residence time:** {m['t_mean']:.3f} min | **N_tanks:** {m['N_tanks']:.2f}\n- **1st-order conversion:** CSTR={x_cstr:.3f} < Real={x_seg:.3f} < PFR={x_pfr:.3f}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
