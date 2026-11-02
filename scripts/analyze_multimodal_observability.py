#!/usr/bin/env python3
"""
Statistical Analysis and Figure Generation Script (RQ01, RQ02, RQ03)
Paper: Multimodal Observability in Chaos Engineering: Evaluating Root-Cause Diagnosis
       and Overhead in Microservices
"""
import csv
from pathlib import Path
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
FIG_DIR = REPO_ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def load_csv(path):
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def vargha_delaney_a12(x, y, lower_is_better=False):
    """Computes Vargha-Delaney A12 and Cliff's Delta."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    nx, ny = len(x), len(y)
    more = 0
    same = 0
    for xi in x:
        for yj in y:
            if lower_is_better:
                if xi < yj:
                    more += 1
                elif xi == yj:
                    same += 1
            else:
                if xi > yj:
                    more += 1
                elif xi == yj:
                    same += 1
    a12 = (more + 0.5 * same) / (nx * ny)
    cliffs_d = (sum(1 if xi > yj else (-1 if xi < yj else 0) for xi in x for yj in y)) / (nx * ny)
    return a12, cliffs_d


def kaplan_meier_curve(times, events):
    """Computes step-function survival estimates S(t) = P(T > t)."""
    order = np.argsort(times)
    t_sorted = np.asarray(times, dtype=float)[order]
    e_sorted = np.asarray(events, dtype=int)[order]
    unique_times = np.unique(t_sorted)
    t_points = [0.0]
    s_points = [1.0]
    s_curr = 1.0
    n_total = len(t_sorted)
    for ut in unique_times:
        at_risk = np.sum(t_sorted >= ut)
        d_i = np.sum((t_sorted == ut) & (e_sorted == 1))
        if at_risk > 0 and d_i > 0:
            s_curr *= (1.0 - d_i / at_risk)
        t_points.append(float(ut))
        s_points.append(float(s_curr))
    if t_points[-1] < 300.0:
        t_points.append(300.0)
        s_points.append(s_curr)
    return np.array(t_points), np.array(s_points)


def logrank_test_two_sample(t1, e1, t2, e2):
    """Two-sample Mantel-Haenszel Log-Rank test for right-censored survival data."""
    t_all = np.concatenate([t1, t2])
    e_all = np.concatenate([e1, e2])
    g_all = np.concatenate([np.ones(len(t1)), np.zeros(len(t2))])
    event_times = np.unique(t_all[e_all == 1])
    O1_minus_E1 = 0.0
    V = 0.0
    for tau in event_times:
        at_risk_1 = np.sum((t1 >= tau))
        at_risk_2 = np.sum((t2 >= tau))
        n = at_risk_1 + at_risk_2
        if n <= 1:
            continue
        d1 = np.sum((t1 == tau) & (e1 == 1))
        d2 = np.sum((t2 == tau) & (e2 == 1))
        d = d1 + d2
        e_1 = d * (at_risk_1 / n)
        v_1 = (at_risk_1 * at_risk_2 * d * (n - d)) / (n**2 * (n - 1))
        O1_minus_E1 += (d1 - e_1)
        V += v_1
    chi2 = (O1_minus_E1**2) / V if V > 0 else 0.0
    p_val = 1.0 - stats.chi2.cdf(chi2, df=1)
    return chi2, p_val


def main():
    s1_rows = load_csv(DATA_DIR / "scenario1_workload_baseline.csv")
    s2_rows = load_csv(DATA_DIR / "scenario2_overhead_panoptes.csv")
    s3_rows = load_csv(DATA_DIR / "scenario3_diagnostic_trials.csv")
    s3s_rows = load_csv(DATA_DIR / "scenario3_diagnostic_trials_stratified.csv")
    s4a_rows = load_csv(DATA_DIR / "scenario4_diagnostic_trials.csv")
    s4b_rows = load_csv(DATA_DIR / "scenario4b_optimized_trials.csv")

    mtt_s3 = np.array([float(r["mttdiag_seconds"]) for r in s3_rows])
    mtt_s3s = np.array([float(r["mttdiag_seconds"]) for r in s3s_rows])
    mtt_s4a = np.array([float(r["mttdiag_seconds"]) for r in s4a_rows])
    mtt_s4b = np.array([float(r["mttdiag_seconds"]) for r in s4b_rows])

    acc_s3 = np.array([int(r["accuracy"]) for r in s3_rows])
    acc_s3s = np.array([int(r["accuracy"]) for r in s3s_rows])
    acc_s4a = np.array([int(r["accuracy"]) for r in s4a_rows])
    acc_s4b = np.array([int(r["accuracy"]) for r in s4b_rows])

    print("=================================================================")
    print("1. RQ01: DIAGNOSTIC EFFICIENCY & SURVIVAL ANALYSIS (N=30 PAIRED)")
    print("=================================================================")
    for label, arr, acc in [
        ("S3 (Vanilla CLI)", mtt_s3, acc_s3),
        ("S3-Strat (Replicated CLI)", mtt_s3s, acc_s3s),
        ("S4a (Monomodal Trace)", mtt_s4a, acc_s4a),
        ("S4b (PANOPTES Multimodal)", mtt_s4b, acc_s4b),
    ]:
        iqr = np.percentile(arr, 75) - np.percentile(arr, 25)
        resolved = arr[acc == 1]
        res_med = np.median(resolved) if len(resolved) > 0 else float("nan")
        print(
            f"{label:28s}: Med={np.median(arr):6.2f}s (IQR={iqr:6.2f}s), "
            f"Mean={np.mean(arr):6.2f}±{np.std(arr, ddof=1):6.2f}s, "
            f"Resolved Med={res_med:5.2f}s (n={len(resolved)})"
        )

    u_stat, u_p = stats.mannwhitneyu(mtt_s4b, mtt_s3, alternative="less")
    w_stat, w_p = stats.wilcoxon(mtt_s4b, mtt_s3, alternative="less")
    a12, cliffs_d = vargha_delaney_a12(mtt_s4b, mtt_s3, lower_is_better=True)
    chi2_km, p_km = logrank_test_two_sample(mtt_s4b, acc_s4b, mtt_s3, acc_s3)
    print(f"  S4b vs S3 Mann-Whitney U={u_stat:.1f}, p={u_p:.4e}")
    print(f"  S4b vs S3 Paired Wilcoxon W={w_stat:.1f}, p={w_p:.4e}")
    print(f"  Effect Size: Vargha-Delaney A12={a12:.4f}, Cliff's d={cliffs_d:.4f}")
    print(f"  Kaplan-Meier Log-Rank: Chi2={chi2_km:.2f}, p={p_km:.4e}")

    print("\n=================================================================")
    print("2. RQ02: DIAGNOSTIC ACCURACY & SPAN BIAS MITIGATION (N=30 PAIRED)")
    print("=================================================================")
    print(
        f"Global Accuracy: S3={acc_s3.sum()}/30 ({acc_s3.mean()*100:.2f}%), "
        f"S3-Strat={acc_s3s.sum()}/30 ({acc_s3s.mean()*100:.2f}%), "
        f"S4a={acc_s4a.sum()}/30 ({acc_s4a.mean()*100:.2f}%), "
        f"S4b={acc_s4b.sum()}/30 ({acc_s4b.mean()*100:.2f}%)"
    )
    table_4b_s3 = [[int(acc_s4b.sum()), 30 - int(acc_s4b.sum())], [int(acc_s3.sum()), 30 - int(acc_s3.sum())]]
    odds_ratio, fisher_p = stats.fisher_exact(table_4b_s3, alternative="greater")
    b_won_4b = int(np.sum((acc_s4b == 1) & (acc_s3 == 0)))
    c_won_s3 = int(np.sum((acc_s4b == 0) & (acc_s3 == 1)))
    mcnemar_p = stats.binomtest(b_won_4b, b_won_4b + c_won_s3, 0.5, alternative="greater").pvalue
    print(f"  Fisher's Exact (S4b vs S3, one-tailed): OR={odds_ratio:.2f}, p={fisher_p:.4e}")
    print(f"  McNemar's Paired (b={b_won_4b}, c={c_won_s3}, one-tailed): p={mcnemar_p:.4e}")

    print("\n=================================================================")
    print("3. RQ03: STEADY-STATE INSTRUMENTATION OVERHEAD (N=30, dt=16s)")
    print("=================================================================")
    s1_cpu = np.array([float(r["total_cpu_millicores"]) for r in s1_rows])
    s1_ram = np.array([float(r["total_memory_mib"]) for r in s1_rows])
    s2_work_cpu = np.array([float(r["workload_cpu_millicores"]) for r in s2_rows])
    s2_work_ram = np.array([float(r["workload_memory_mib"]) for r in s2_rows])
    s2_obs_cpu = np.array([float(r["panoptes_cpu_millicores"]) for r in s2_rows])
    s2_obs_ram = np.array([float(r["panoptes_memory_mib"]) for r in s2_rows])
    prop_cpu_tax = (s2_obs_cpu / s2_work_cpu) * 100.0
    w_ov_stat, w_ov_p = stats.wilcoxon(prop_cpu_tax - 15.0, alternative="less")
    print(f"  S1 Base Workload: CPU={s1_cpu.mean():.1f}±{s1_cpu.std(ddof=1):.1f} mCPU, RAM={s1_ram.mean():.1f}±{s1_ram.std(ddof=1):.1f} MiB")
    print(f"  S2 OTel Workload: CPU={s2_work_cpu.mean():.1f}±{s2_work_cpu.std(ddof=1):.1f} mCPU, RAM={s2_work_ram.mean():.1f}±{s2_work_ram.std(ddof=1):.1f} MiB")
    print(f"  S2 PANOPTES Obs.: CPU={s2_obs_cpu.mean():.1f}±{s2_obs_cpu.std(ddof=1):.1f} mCPU, RAM={s2_obs_ram.mean():.1f}±{s2_obs_ram.std(ddof=1):.1f} MiB")
    print(f"  Proportional CPU Tax: {prop_cpu_tax.mean():.2f}% ± {prop_cpu_tax.std(ddof=1):.2f}% (Med={np.median(prop_cpu_tax):.2f}%), Wilcoxon p(<15%)={w_ov_p:.4e}")

    # -------------------------------------------------------------------------
    # Regenerate Figure 2: Kaplan-Meier Survival Curve (without internal title)
    # -------------------------------------------------------------------------
    plt.rcParams.update({"font.size": 10, "font.family": "sans-serif"})
    fig, ax = plt.subplots(figsize=(8.0, 4.5), dpi=300)
    t3, s3_surv = kaplan_meier_curve(mtt_s3, acc_s3)
    t3s, s3s_surv = kaplan_meier_curve(mtt_s3s, acc_s3s)
    t4b, s4b_surv = kaplan_meier_curve(mtt_s4b, acc_s4b)

    ax.step(t3, s3_surv, where="post", color="#34495e", linewidth=2.3, label="S3: Vanilla CLI Baseline (Acc=20.0%)")
    ax.step(t3s, s3s_surv, where="post", color="#7f8c8d", linestyle="--", linewidth=2.0, label="S3-Strat: Vanilla Replicated (Acc=23.3%)")
    ax.plot([0, 157], [1.0, 1.0], color="#e67e22", linestyle=":", linewidth=2.3, label="S4a: Monomodal Trace RCA (Acc=0.0%)")
    ax.step(t4b, s4b_surv, where="post", color="#2ecc71", linewidth=2.6, label="S4b: PANOPTES Multimodal RCA (Acc=83.3%)")
    ax.axvline(x=300, color="#e74c3c", linestyle="--", linewidth=1.4, alpha=0.85, label="Operational Timeout Ceiling (300 s)")

    ax.set_xlabel("Diagnostic Latency (MTTDiag) in Seconds", fontweight="bold")
    ax.set_ylabel("Probability of Fault Remaining Undiagnosed P(T > t)", fontweight="bold")
    ax.set_xlim(0, 310)
    ax.set_ylim(0.0, 1.05)
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(loc="center right", frameon=True, fontsize=9)
    fig.tight_layout()
    km_out = FIG_DIR / "kaplan_meier_survival_curve.png"
    fig.savefig(km_out, dpi=300)
    plt.close(fig)
    print(f"\nSaved figure: {km_out}")

    # -------------------------------------------------------------------------
    # Regenerate Figure 3: Root-Cause Accuracy Comparison (without internal title)
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7.5, 4.3), dpi=300)
    regimes = ["S3: Vanilla CLI", "S3-Strat: Vanilla Rep.", "S4a: Monomodal Trace", "S4b: PANOPTES Multimodal"]
    accs = [acc_s3.mean() * 100.0, acc_s3s.mean() * 100.0, acc_s4a.mean() * 100.0, acc_s4b.mean() * 100.0]
    colors = ["#34495e", "#7f8c8d", "#e67e22", "#2ecc71"]
    bars = ax.bar(regimes, accs, color=colors, width=0.58, edgecolor="black", linewidth=0.6)
    for bar, val in zip(bars, accs):
        ax.text(bar.get_x() + bar.get_width() / 2.0, val + 2.0, f"{val:.1f}%", ha="center", va="bottom", fontweight="bold", fontsize=10)
    ax.set_ylabel("Root-Cause Diagnostic Accuracy (%)", fontweight="bold")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    fig.tight_layout()
    acc_out = FIG_DIR / "final_accuracy_comparison.png"
    fig.savefig(acc_out, dpi=300)
    plt.close(fig)
    print(f"Saved figure: {acc_out}")


if __name__ == "__main__":
    main()
