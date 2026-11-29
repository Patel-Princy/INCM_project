"""
evaluate_models.py
==================
Author: Princy (INCM Course Project)
Branch: Princy-work

Purpose:
--------
Evaluates and visualizes the project's two FHN pipelines without conflating them:
1. Main-Study Benchmark (Ashish Phase 3B / Phase 4B / Phase 4C):
   - Reads results/phase4c/fhn_detailed_comparison.csv and results/phase4b/fhn_calibration_metrics.csv
     to compute held-out metrics (model_evaluation_metrics.csv) and COARSE/FINEST F-I curves
     (l23_fi_curve.png, l5_fi_curve.png) comparing Biological Recording, Detailed Allen NEURON
     Model, and Ashish's Dimensional 8-Parameter RK4 FHN Model.
2. Student Pipeline Comparison (Princy Standalone Forward-Euler FHN):
   - Reads results/phase5/{l23,l5}_fhn_simulation_results.csv to compute student held-out metrics
     (student_euler_fhn_evaluation_metrics.csv) and simulates fhn_euler_simulate over the exact
     500 ms calibration window (l23_voltage_comparison.png, l5_voltage_comparison.png) alongside
     Biological Recording and (when cached on disk) the Detailed Allen Model.

Target populations (student subset):
- Layer 2/3 Spiny Excitatory Neuron (Specimen 318808427, Pop B)
- Layer 5 Spiny Excitatory Neuron   (Specimen 471129934, Pop C)
"""

import json
import pathlib
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for generating image files
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import h5py

from fhn_simulation import fhn_euler_simulate

# Setup paths
REPO_ROOT = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = REPO_ROOT / "results" / "phase5"
FIGURES_DIR = RESULTS_DIR / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)
NWB_CACHE_DIR = REPO_ROOT / "data" / "nwb_cache"


def load_nwb_trace(specimen_id: int, sweep_number: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Loads time (ms), voltage (mV), and current (pA) from local NWB file."""
    nwb_path = NWB_CACHE_DIR / f"{specimen_id}.nwb"
    with h5py.File(nwb_path, "r") as nwb:
        swp_rec = nwb["acquisition"]["timeseries"][f"Sweep_{sweep_number}"]
        swp_stim = nwb["stimulus"]["presentation"][f"Sweep_{sweep_number}"]
        
        v_mv = swp_rec["data"][:] * 1000.0  # V -> mV
        rate = float(swp_rec["starting_time"].attrs["rate"])
        t_ms = (np.arange(len(v_mv)) / rate) * 1000.0
        i_pa = swp_stim["data"][:] * 1e12  # A -> pA
        
    return t_ms, v_mv, i_pa


def _load_calibration_points() -> dict[str, dict[str, float | int]]:
    """
    Loads Phase 4B calibration counts (Experimental, Detailed NEURON, Dimensional RK4 FHN)
    from results/phase4b/fhn_calibration_metrics.csv to avoid stale hardcoded counts.
    """
    cal_path = REPO_ROOT / "results" / "phase4b" / "fhn_calibration_metrics.csv"
    if not cal_path.exists():
        # Pop C Detailed fired 8 spikes on Calibration Sweep 51 (Phase 3 / Phase 4B summary)
        return {
            "B": {"amp": 190.0, "rec": 19, "det": 19, "fhn": 17},
            "C": {"amp": 410.0, "rec": 9, "det": 8, "fhn": 9},
        }
    df_cal = pd.read_csv(cal_path)
    out: dict[str, dict[str, float | int]] = {}
    for pop in ("B", "C"):
        row = df_cal[df_cal["population"] == pop].iloc[0]
        out[pop] = {
            "amp": float(row["stimulus_amplitude_pa"]),
            "rec": int(row["spikes_exp"]),
            "det": int(row["spikes_detailed"]),
            "fhn": int(row["spikes_fhn"]),
        }
    return out


def compute_heldout_metrics() -> pd.DataFrame:
    """
    Computes summary quantitative metrics across all held-out sweeps
    using the repository's comparison manifest (results/phase4c/fhn_detailed_comparison.csv),
    which evaluates Ashish's Detailed Allen NEURON models and Dimensional RK4 FHN models.
    Also emits a companion summary (student_euler_fhn_evaluation_metrics.csv) from the
    student Forward-Euler FHN pipeline outputs without changing model_evaluation_metrics.csv.
    """
    comp_path = REPO_ROOT / "results" / "phase4c" / "fhn_detailed_comparison.csv"
    if not comp_path.exists():
        raise FileNotFoundError(f"Missing comparison CSV: {comp_path}")
        
    df = pd.read_csv(comp_path)
    
    summary_rows = []
    for pop, layer, spec_id in [("B", "L2/3", 318808427), ("C", "L5", 471129934)]:
        sub = df[df["population"] == pop]
        n_heldout = len(sub)
        
        # Subthreshold sweeps: sweeps where recorded spikes == 0
        subthresh = sub[sub["spikes_rec"] == 0]
        
        # Mean absolute spike error on held-out sweeps
        mae_spikes_det = float(sub["spikes_delta_det"].abs().mean())
        mae_spikes_fhn = float(sub["spikes_delta_fhn"].abs().mean())
        
        # Signed mean over held-out sweeps of (spike count in the 1.0 s step, model minus recorded).
        # Numerically equal to the firing-rate difference in Hz because the step is 1.0 s.
        # Positive means the model fires more than recorded.
        # Over- and under-firing sweeps can cancel; see the mean absolute spike error columns for unsigned error.
        mean_rate_diff_det = float(sub["spikes_delta_det"].mean())  # 1s duration
        mean_rate_diff_fhn = float(sub["spikes_delta_fhn"].mean())
        
        # Subthreshold RMSE during stimulus
        sub_rmse_det = float(subthresh["rmse_during_det_mv"].mean())
        sub_rmse_fhn = float(subthresh["rmse_during_fhn_mv"].mean())
        
        # Overall Step RMSE across all held-out sweeps
        step_rmse_det = float(sub["rmse_during_det_mv"].mean())
        step_rmse_fhn = float(sub["rmse_during_fhn_mv"].mean())
        
        summary_rows.append({
            "layer": layer,
            "population": pop,
            "specimen_id": spec_id,
            "num_heldout_sweeps": n_heldout,
            "detailed_subthreshold_rmse_mv": round(sub_rmse_det, 2),
            "fhn_subthreshold_rmse_mv": round(sub_rmse_fhn, 2),
            "detailed_mean_step_rmse_mv": round(step_rmse_det, 2),
            "fhn_mean_step_rmse_mv": round(step_rmse_fhn, 2),
            "detailed_mean_spike_error": round(mae_spikes_det, 2),
            "fhn_mean_spike_error": round(mae_spikes_fhn, 2),
            "detailed_mean_rate_diff_hz": round(mean_rate_diff_det, 2),
            "fhn_mean_rate_diff_hz": round(mean_rate_diff_fhn, 2),
        })
        
    df_summary = pd.DataFrame(summary_rows)
    out_csv = RESULTS_DIR / "model_evaluation_metrics.csv"
    df_summary.to_csv(out_csv, index=False)
    print(f"Saved Detailed NEURON & Dimensional RK4 FHN metrics to: {out_csv.name}")

    # Companion summary for Princy's standalone Dimensionless Forward-Euler FHN pipeline
    student_rows = []
    for pop, layer, spec_id, tag in [("B", "L2/3", 318808427, "l23"), ("C", "L5", 471129934, "l5")]:
        sim_path = RESULTS_DIR / f"{tag}_fhn_simulation_results.csv"
        if sim_path.exists():
            df_stu = pd.read_csv(sim_path)
            held = df_stu[df_stu["split_type"] == "HELD_OUT_TEST"].copy()
            signed_delta = held["fhn_simulated_spikes"] - held["recorded_spikes"]
            student_rows.append({
                "layer": layer,
                "population": pop,
                "specimen_id": spec_id,
                "fhn_variant": "Dimensionless Forward-Euler FHN (Student, fhn_simulation.py)",
                "num_heldout_sweeps": len(held),
                "euler_fhn_mean_spike_error": round(float(held["spike_count_error"].mean()), 2),
                "euler_fhn_signed_rate_diff_hz": round(float(signed_delta.mean()), 2),
                "recorded_spiking_sweeps": int((held["recorded_spikes"] > 0).sum()),
                "euler_fhn_spiking_sweeps": int((held["fhn_simulated_spikes"] > 0).sum()),
            })
    if student_rows:
        df_student = pd.DataFrame(student_rows)
        stu_csv = RESULTS_DIR / "student_euler_fhn_evaluation_metrics.csv"
        df_student.to_csv(stu_csv, index=False)
        print(f"Saved Student Forward-Euler FHN metrics to: {stu_csv.name}")

    return df_summary


def plot_fi_curves():
    """
    Plots the Firing Rate vs. Current (F-I) curve for Layer 2/3 and Layer 5,
    comparing Biological Recording, Detailed Allen Model (Phase 3B), and
    Dimensional RK4 FHN Model (Phase 4B/4C) across COARSE (lines) and FINEST (markers).
    """
    comp_path = REPO_ROOT / "results" / "phase4c" / "fhn_detailed_comparison.csv"
    df = pd.read_csv(comp_path)
    cal_points = _load_calibration_points()
    
    for pop, layer, spec_id in [("B", "L2/3", 318808427), ("C", "L5", 471129934)]:
        sub = df[df["population"] == pop].copy()
        cal = cal_points[pop]

        # Separate COARSE protocol sweeps (+ calibration sweep) from FINEST sweeps
        coarse_sub = sub[sub["protocol_family"] == "COARSE"].copy()
        finest_sub = sub[sub["protocol_family"] == "FINEST"].copy()

        currents = coarse_sub["stimulus_amplitude_pa"].tolist() + [cal["amp"]]
        spk_rec = coarse_sub["spikes_rec"].tolist() + [cal["rec"]]
        spk_det = coarse_sub["spikes_det"].tolist() + [cal["det"]]
        spk_fhn = coarse_sub["spikes_fhn"].tolist() + [cal["fhn"]]

        sorted_indices = np.argsort(currents)
        currents = np.array(currents)[sorted_indices]
        spk_rec = np.array(spk_rec)[sorted_indices]
        spk_det = np.array(spk_det)[sorted_indices]
        spk_fhn = np.array(spk_fhn)[sorted_indices]

        plt.figure(figsize=(8.5, 5.2))
        plt.plot(currents, spk_rec, "o-", color="black", linewidth=2.0, markersize=6, label="Biological Recording (COARSE)")
        plt.plot(currents, spk_det, "s--", color="#1f77b4", linewidth=1.8, markersize=5, label="Detailed Allen Model (Phase 3B, COARSE)")
        plt.plot(currents, spk_fhn, "^-.", color="#ff7f0e", linewidth=1.8, markersize=5, label="Dimensional RK4 FHN (Phase 4C, COARSE)")

        if not finest_sub.empty:
            plt.scatter(finest_sub["stimulus_amplitude_pa"], finest_sub["spikes_rec"], marker="o", facecolors="none", edgecolors="black", s=55, linewidths=1.3, zorder=5, label="Biological Recording (FINEST)")
            plt.scatter(finest_sub["stimulus_amplitude_pa"], finest_sub["spikes_det"], marker="s", facecolors="none", edgecolors="#1f77b4", s=50, linewidths=1.3, zorder=5, label="Detailed Allen Model (FINEST)")
            plt.scatter(finest_sub["stimulus_amplitude_pa"], finest_sub["spikes_fhn"], marker="^", facecolors="none", edgecolors="#ff7f0e", s=55, linewidths=1.3, zorder=5, label="Dimensional RK4 FHN (FINEST)")

        plt.axvline(x=cal["amp"], color="gray", linestyle=":", label=f"Calibration Current (+{int(cal['amp'])} pA)")
        
        plt.title(f"F-I Curve — {layer} (Specimen {spec_id})\nPhase 4C Dimensional RK4 FHN & Detailed Model", fontsize=11, fontweight="bold")
        plt.xlabel("Injected Current Step (pA)", fontsize=11)
        plt.ylabel("Firing Rate (Hz) / Spikes in 1 s Step", fontsize=11)
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.legend(frameon=True, fontsize=8.5, ncol=2)
        plt.tight_layout()
        
        out_fig = FIGURES_DIR / f"{'l23' if pop == 'B' else 'l5'}_fi_curve.png"
        plt.savefig(out_fig, dpi=200)
        plt.close()
        print(f"Generated F-I curve plot: {out_fig.name}")


def plot_voltage_overlays():
    """
    Plots an overlay of the somatic membrane potential during calibration (500 ms window):
    Biological Recording vs. Detailed Allen Model (if traces.npz present) vs.
    Student Dimensionless Forward-Euler FHN Model (fhn_fitted_parameters_student.csv).
    """
    params_path = RESULTS_DIR / "fhn_fitted_parameters_student.csv"
    df_params = pd.read_csv(params_path)
    v_scale_mv = 30.0  # Consistent with fhn_simulation.evaluate_fhn_on_dataset (v_scale_mv=30.0)

    configs = [
        {"layer": "L2/3", "pop": "B", "specimen_id": 318808427, "sweep": 40, "tag": "l23"},
        {"layer": "L5", "pop": "C", "specimen_id": 471129934, "sweep": 51, "tag": "l5"},
    ]
    
    for cfg in configs:
        spec_id = cfg["specimen_id"]
        swp = cfg["sweep"]
        layer = cfg["layer"]

        prow = df_params[df_params["population"] == cfg["pop"]].iloc[0]
        amp = float(prow["target_current_pa"])
        sweeps_df = pd.read_csv(RESULTS_DIR / f"{cfg['tag']}_extracted_sweeps.csv")
        v_rest = float(sweeps_df[sweeps_df["sweep_number"] == swp].iloc[0]["baseline_voltage_mv"])
        
        # 1. Load biological recording (200 kHz -> dt = 0.005 ms)
        t_rec, v_rec, _ = load_nwb_trace(spec_id, swp)
        
        # Focus plot on a representative 500 ms window across step onset (1000 ms to 1500 ms)
        plot_mask = (t_rec >= 1000.0) & (t_rec <= 1500.0)
        t_window = t_rec[plot_mask] - 1000.0  # 0.0 to 500.0 ms (onset at t=20 ms)
        v_rec_window = v_rec[plot_mask]

        # 2. Simulate Student Forward-Euler FHN across exact 500 ms window (NOT len(t_window) steps!)
        dt_ms = 0.05
        duration_ms = float(t_window[-1] - t_window[0])
        n_fhn_steps = int(round(duration_ms / dt_ms)) + 1
        i_stim = np.zeros(n_fhn_steps)
        stim_on_idx = int(round(20.0 / dt_ms))
        i_stim[stim_on_idx:] = float(prow["gamma_gain"]) * amp
        
        t_fhn, v_fhn_dim, _ = fhn_euler_simulate(
            i_stim,
            dt_ms=dt_ms,
            tau_ms=float(prow["tau_ms"]),
            a=float(prow["a"]),
            b=float(prow["b"]),
            eps=float(prow["eps"]),
        )
        # Convert dimensionless v to mV matching fhn_simulation.py (v_scale_mv=30.0):
        v_fhn_mv = v_rest + v_scale_mv * (v_fhn_dim - (-1.2))
        
        # 3. Create Plot
        fig, (ax_curr, ax_volt) = plt.subplots(2, 1, figsize=(9.2, 6.2), sharex=True, gridspec_kw={"height_ratios": [1, 3]})
        
        # Upper subplot: Stimulus Current
        i_plot = np.zeros(len(t_window))
        i_plot[t_window >= 20.0] = amp
        ax_curr.plot(t_window, i_plot, color="red", linewidth=1.5)
        ax_curr.set_ylabel("Current (pA)", fontsize=10)
        ax_curr.grid(True, linestyle="--", alpha=0.5)
        ax_curr.set_title(
            f"Calibration Sweep {swp} (+{int(amp)} pA, 0–500 ms Window) — {layer} (Specimen {spec_id})\n"
            "Recorded vs. Detailed Allen Model vs. Student Forward-Euler FHN",
            fontsize=11,
            fontweight="bold",
        )
        
        # Lower subplot: Voltage Traces
        ax_volt.plot(t_window, v_rec_window, color="black", linewidth=1.3, alpha=0.9, label="Biological Recording")

        det_npz = REPO_ROOT / "results" / "phase3" / "detailed_model" / str(spec_id) / "traces.npz"
        if det_npz.exists():
            d = np.load(det_npz)
            dt_arr = d["t_ms"]
            det_mask = (dt_arr >= 1000.0) & (dt_arr <= 1500.0)
            ax_volt.plot(
                dt_arr[det_mask] - 1000.0,
                d["v_sim_mv"][det_mask],
                color="#1f77b4",
                linestyle="-.",
                linewidth=1.1,
                alpha=0.85,
                label="Detailed Allen Model (Phase 3)",
            )

        ax_volt.plot(
            t_fhn,
            v_fhn_mv,
            color="#ff7f0e",
            linestyle="--",
            linewidth=1.4,
            label=f"Student Forward-Euler FHN (v_scale={int(v_scale_mv)} mV)",
        )
        
        ax_volt.set_xlim(0.0, 500.0)
        ax_volt.set_xlabel("Time from 1000 ms (ms; step onset at t = 20 ms)", fontsize=11)
        ax_volt.set_ylabel("Membrane Potential (mV)", fontsize=11)
        ax_volt.legend(loc="upper right", frameon=True, fontsize=9)
        ax_volt.grid(True, linestyle="--", alpha=0.5)
        
        plt.tight_layout()
        out_fig = FIGURES_DIR / f"{cfg['tag']}_voltage_comparison.png"
        plt.savefig(out_fig, dpi=200)
        plt.close()
        print(f"Generated voltage comparison plot: {out_fig.name}")


def main():
    print("=" * 60)
    print("INCM Task 3: Performance Evaluation & Feature Comparison")
    print("=" * 60)

    # 1. Compute summary quantitative metrics on held-out sweeps
    df_metrics = compute_heldout_metrics()
    print("\nSummary Evaluation Metrics (Held-Out Sweeps):")
    print(df_metrics.to_string(index=False))

    # 2. Generate F-I curves
    print("\nGenerating F-I curves...")
    plot_fi_curves()

    # 3. Generate Voltage overlay plots
    print("\nGenerating voltage comparison overlays...")
    plot_voltage_overlays()

    print("\nEvaluation and plotting completed successfully!")


if __name__ == "__main__":
    main()
