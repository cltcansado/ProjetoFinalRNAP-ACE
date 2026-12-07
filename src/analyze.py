"""Aggregates results/*/episodes.jsonl into tables (results/tables) and figures (figures/)."""
import glob
import json
import os
from collections import defaultdict

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import binomtest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
FIG = os.path.join(ROOT, "figures")
TAB = os.path.join(RES, "tables")

INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
ARMS = {  # label, fixed categorical slot
    "static": ("Estático (A)", "#2a78d6"),
    "naive": ("Memória por resumo (B)", "#eb6834"),
    "ace": ("ACE (C)", "#1baf7a"),
    "ace_R14": ("ACE + Reflector 14B (D)", "#eda100"),
    "ace_C14": ("ACE + Curator 14B (E)", "#e87ba4"),
    "ace_rag": ("ACE + recuperação (F)", "#6a4fc9"),
}
# Frozen-playbook probe (fixed playbook, held-out tasks): one arm per playbook source.
PROBE_ARMS = {
    "frozen": ("Playbook ACE 7B congelado", "#1baf7a"),
    "frozen_C14": ("Playbook ACE c/ Curator 14B", "#e87ba4"),
    "placebo": ("Placebo (mesmo tamanho)", "#898781"),
}
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": AXIS, "axes.labelcolor": INK2,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True,
    "figure.facecolor": "white", "axes.facecolor": "white", "legend.frameon": False,
    "lines.linewidth": 1.6, "savefig.dpi": 300, "savefig.bbox": "tight",
})


def decimal_comma(ax):
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))


def arm_key(cfg):
    if cfg["arm"] == "frozen":
        stem = os.path.basename(cfg.get("playbook") or "")
        return "placebo" if "placebo" in stem else "frozen_C14" if "C14" in stem else "frozen"
    if cfg["arm"] != "ace":
        return cfg["arm"]
    if cfg.get("reflector_model"):
        return "ace_R14"
    if cfg.get("curator_model"):
        return "ace_C14"
    return "ace"


def load_runs():
    runs = []
    for d in sorted(glob.glob(os.path.join(RES, "*", "episodes.jsonl"))):
        run_dir = os.path.dirname(d)
        with open(os.path.join(run_dir, "config.json"), encoding="utf-8") as f:
            cfg = json.load(f)
        with open(d, encoding="utf-8") as f:
            eps = [json.loads(l) for l in f]
        if not eps:
            continue
        runs.append({"name": os.path.basename(run_dir), "dir": run_dir, "cfg": cfg, "arm": arm_key(cfg),
                     "model": cfg["model"], "seed": cfg["seed"], "eps": eps, "complete": len(eps) == len(cfg["order"]),
                     "heldout": cfg.get("start_index", 0) > 0 or cfg.get("limit") is not None})
    return runs


def main_runs(runs):
    """Runs of the original study (full 257-task stream), used by the original tables/figures."""
    return [r for r in runs if not r["heldout"] and r["arm"] in ARMS]


def bootstrap_ci(x, n=5000, seed=0):
    x = np.asarray(x, dtype=float)
    rng = np.random.default_rng(seed)
    means = rng.choice(x, (n, len(x))).mean(1)
    return np.percentile(means, [2.5, 97.5])


def tokens(eps, roles=None):
    tot = 0
    for e in eps:
        for c in e["gen_calls"] + e["mem_calls"]:
            if roles is None or c["role"] in roles:
                tot += c["prompt_tokens"] + c["completion_tokens"]
    return tot


def summary_table(runs):
    rows = []
    for r in runs:
        eps = r["eps"]
        acc = np.array([e["correct"] for e in eps], float)
        lo, hi = bootstrap_ci(acc)
        half = len(eps) // 2
        mem = [e["memory"] for e in eps]
        row = {
            "run": r["name"], "arm": r["arm"], "model": r["model"], "seed": r["seed"], "n": len(eps), "complete": r["complete"],
            "acc_question": acc.mean(), "ci_lo": lo, "ci_hi": hi,
            "acc_prop_subq": np.mean([e["sub_score"] for e in eps]),
            "acc_subq": sum(sum(e["correctness"].values()) for e in eps) / sum(e["n_sub"] for e in eps),
            "acc_first_half": acc[:half].mean(), "acc_second_half": acc[half:].mean(),
            "answered_rate": np.mean([e["answered"] for e in eps]),
            "exec_error_rate": np.mean([e["n_exec_errors"] / max(e["n_code_turns"], 1) for e in eps]),
            "mean_code_turns": np.mean([e["n_code_turns"] for e in eps]),
            "zero_code_rate": np.mean([e["n_code_turns"] == 0 for e in eps]),
            "premature_answer_rate": np.mean([e.get("n_premature_answers", 0) > 0 for e in eps]),
            "mean_ctx_tokens": np.mean([e["context_tokens"] for e in eps]),
            "final_ctx_tokens": eps[-1]["context_tokens"],
            "gen_tokens_M": tokens(eps, {"generator"}) / 1e6,
            "adapt_tokens_M": tokens(eps, {"reflector", "curator", "summarizer"}) / 1e6,
            "hours": sum(e["seconds_total"] for e in eps) / 3600,
            "adapt_hours": sum(e["seconds_total"] - e["seconds_gen"] for e in eps) / 3600,
        }
        for lvl in ("easy", "medium", "hard"):
            sel = [e["correct"] for e in eps if e["level"] == lvl]
            row[f"acc_{lvl}"] = np.mean(sel) if sel else np.nan
        if r["arm"].startswith("ace"):
            row.update({
                "reflector_json_ok": np.mean([m.get("reflector_parsed", False) for m in mem]),
                "curator_json_ok": np.mean([m.get("curator_parsed", False) for m in mem]),
                "bullets_final": mem[-1].get("total_bullets", 0),
                "bullets_added": sum(len(m.get("added", [])) for m in mem),
                "bullets_dedup": sum(m.get("n_dedup", 0) for m in mem),
                "bullets_pruned": sum(m.get("n_pruned", 0) for m in mem),
                "curator_empty_ops_rate": np.mean([m.get("n_ops", 0) == 0 for m in mem]),
                "gen_cites_bullets_rate": np.mean([len(m.get("bullets_used", [])) > 0 for m in mem[1:]]) if len(mem) > 1 else np.nan,
                "tags_per_episode": np.mean([m.get("n_tagged", 0) for m in mem]),
            })
        if r["arm"] in PROBE_ARMS:  # fixed playbook from the first task on: every episode counts
            row["gen_cites_bullets_rate"] = np.mean([len(m.get("bullets_used", [])) > 0 for m in mem])
        rows.append(row)
    return pd.DataFrame(rows)


def probe_table(runs, seed=0):
    """Frozen-playbook probe: per generator model, accuracy on the held-out tasks without context
    (static) vs. with each fixed playbook. The static baseline is restricted to exactly the same
    task ids, so every comparison is paired (McNemar)."""
    probe = [r for r in runs if r["arm"] in PROBE_ARMS and r["complete"] and r["seed"] == seed]
    tag = lambda r: r["cfg"].get("tag") or ""  # tag = hardware: pair only runs from the same GPU
    statics = {}
    for r in runs:  # prefer a held-out static run; fall back to the full-stream one (same order)
        if r["arm"] == "static" and r["complete"] and r["seed"] == seed:
            k = (r["model"], tag(r))
            if k not in statics or r["heldout"]:
                statics[k] = r
    rows = []
    for r in probe:
        base = statics.get((r["model"], tag(r)))
        b = {e["id"]: e for e in r["eps"]}
        a = {e["id"]: e for e in base["eps"]} if base else {}
        ids = sorted(a.keys() & b.keys())
        if not ids:
            continue
        ca = np.array([a[i]["correct"] for i in ids], float)
        cb = np.array([b[i]["correct"] for i in ids], float)
        n01, n10 = int(((ca == 0) & (cb == 1)).sum()), int(((ca == 1) & (cb == 0)).sum())
        cited = [len(b[i]["memory"].get("bullets_used", [])) > 0 for i in ids]
        acc_c = [b[i]["correct"] for i in ids if b[i]["memory"].get("bullets_used")]
        acc_nc = [b[i]["correct"] for i in ids if not b[i]["memory"].get("bullets_used")]
        rows.append({
            "model": r["model"], "tag": tag(r), "probe_arm": r["arm"], "n_tasks": len(ids),
            "acc_static": ca.mean(), "acc_probe": cb.mean(), "delta_pp": 100 * (cb.mean() - ca.mean()),
            "wins": n01, "losses": n10,
            "mcnemar_p": binomtest(n01, n01 + n10, 0.5).pvalue if n01 + n10 else 1.0,
            "cite_rate": np.mean(cited), "acc_when_cited": np.mean(acc_c) if acc_c else np.nan,
            "acc_when_not_cited": np.mean(acc_nc) if acc_nc else np.nan,
            "answered_static": np.mean([a[i]["answered"] for i in ids]),
            "answered_probe": np.mean([b[i]["answered"] for i in ids]),
            "exec_err_static": np.mean([a[i]["n_exec_errors"] / max(a[i]["n_code_turns"], 1) for i in ids]),
            "exec_err_probe": np.mean([b[i]["n_exec_errors"] / max(b[i]["n_code_turns"], 1) for i in ids]),
            "code_turns_static": np.mean([a[i]["n_code_turns"] for i in ids]),
            "code_turns_probe": np.mean([b[i]["n_code_turns"] for i in ids]),
            "static_run": base["name"], "probe_run": r["name"],
        })
    df = pd.DataFrame(rows)
    return df.sort_values(["acc_static", "probe_arm"]) if len(df) else df


def short_model(m):
    return m.replace("qwen2.5-coder", "q2.5-coder").replace("qwen2.5", "q2.5").replace("qwen3", "q3").replace(":latest", "")


def fig_probe(pt):
    """Left: accuracy gain from the fixed playbook vs. the generator's own (static) accuracy.
    Right: how often the generator cites any bullet, same x axis."""
    if pt.empty:
        return
    # No trend line: with 6 models the rank correlation is not significant, and a fitted line
    # would suggest a relation the data do not support. Marker shape = model family.
    def marker(m):
        return "^" if m.startswith("llama") else ("o" if m.startswith("qwen") else "s")

    def label_offset(x):
        # labels to the left of points near the right edge, so they do not collide or clip
        return ((-4, 3), "right") if x >= 62 else ((4, 3), "left")

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9))
    for arm, (label, color) in PROBE_ARMS.items():
        d = pt[pt.probe_arm == arm]
        if d.empty:
            continue
        first = True
        for _, r in d.iterrows():
            x, mk = 100 * r.acc_static, marker(r.model)
            kw = dict(s=20, color=color, marker=mk, zorder=3, linewidths=0, label=label if first else None)
            axes[0].scatter(x, r.delta_pp, **kw)
            axes[1].scatter(x, 100 * r.cite_rate, **kw)
            first = False
            if arm == "frozen":
                (dx, dy), ha = label_offset(x)
                for ax, y in ((axes[0], r.delta_pp), (axes[1], 100 * r.cite_rate)):
                    ddx, ddy, hha = dx, dy, ha
                    if ax is axes[1] and y >= 90:   # top row: labels below and to the left, so they do not collide
                        ddx, ddy, hha = -4, -9, "right"
                    ax.annotate(short_model(r.model), (x, y), xytext=(ddx, ddy), textcoords="offset points",
                                fontsize=6, color=INK2, ha=hha)
    axes[0].axhline(0, color=AXIS, linewidth=0.8)
    axes[0].set_ylabel("Ganho com o playbook (p.p.)")
    axes[1].set_ylabel("Tarefas em que cita ≥1 bullet (%)")
    axes[1].set_ylim(-5, 108)
    for ax in axes:
        ax.set_xlabel("Acurácia do gerador sem contexto (%)")
    from matplotlib.lines import Line2D
    fam = [Line2D([], [], marker="o", color=INK2, linestyle="", markersize=4, label="Qwen2.5"),
           Line2D([], [], marker="^", color=INK2, linestyle="", markersize=4, label="Llama 3.x")]
    h, _ = axes[0].get_legend_handles_labels()
    fig.legend(handles=h + fam, fontsize=6, loc="lower center", ncol=len(h) + len(fam), frameon=False,
               bbox_to_anchor=(0.5, 0.0), columnspacing=1.2, handletextpad=0.3)
    fig.subplots_adjust(wspace=0.32, bottom=0.24)
    fig.savefig(os.path.join(FIG, "fig_probe_models.pdf"))
    fig.savefig(os.path.join(FIG, "fig_probe_models.png"))
    plt.close(fig)


def paired_tests(runs, base_arm="static"):
    """McNemar exact tests between arms that share model+seed (same task order)."""
    by = {(r["arm"], r["model"], r["seed"]): r for r in runs if r["complete"]}
    rows = []
    for (arm, model, seed), r in by.items():
        if arm == base_arm:
            continue
        base = by.get((base_arm, model, seed))
        if not base:
            continue
        a = {e["id"]: e["correct"] for e in base["eps"]}
        b = {e["id"]: e["correct"] for e in r["eps"]}
        ids = sorted(a.keys() & b.keys())
        n01 = sum((not a[i]) and b[i] for i in ids)
        n10 = sum(a[i] and not b[i] for i in ids)
        p = binomtest(n01, n01 + n10, 0.5).pvalue if n01 + n10 else 1.0
        acc_a, acc_b = np.mean([a[i] for i in ids]), np.mean([b[i] for i in ids])
        rows.append({"model": model, "seed": seed, "arm": arm, "acc_static": acc_a, "acc_arm": acc_b,
                     "delta_pp": 100 * (acc_b - acc_a), "rel_gain_pct": 100 * (acc_b - acc_a) / acc_a,
                     "wins": n01, "losses": n10, "mcnemar_p": p})
    return pd.DataFrame(rows)


def label_ends(ax, items, min_gap=0.025):
    """Direct labels at line ends, nudged apart vertically so they never collide."""
    items = sorted(items, key=lambda t: t[1])
    ys = [y for _, y, _ in items]
    for i in range(1, len(ys)):
        ys[i] = max(ys[i], ys[i - 1] + min_gap)
    for (x, _, text), y in zip(items, ys):
        ax.annotate(text, (x, y), xytext=(4, 0), textcoords="offset points", va="center", fontsize=7, color=INK2)


def fig_learning_curves(runs, model="qwen2.5:7b", window=50):
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.5), sharey=True)
    groups = [("static", "naive", "ace"), ("ace", "ace_R14", "ace_C14", "ace_rag")]
    titles = ["Configurações principais (média de 2 sementes;\nfaixa = mín–máx)", "Diagnóstico de papéis\n(semente 0)"]
    for ax, arms, title in zip(axes, groups, titles):
        ends = []
        for arm in arms:
            rs = [r for r in runs if r["arm"] == arm and r["model"] == model and r["complete"]]
            if ax is axes[1]:
                rs = [r for r in rs if r["seed"] == 0]
            if not rs:
                continue
            curves = np.array([pd.Series([e["correct"] for e in r["eps"]], dtype=float).rolling(window).mean().values for r in rs])
            x = np.arange(1, curves.shape[1] + 1)
            label, color = ARMS[arm]
            mean = np.nanmean(curves, 0)
            if len(rs) > 1:
                ax.fill_between(x, np.nanmin(curves, 0), np.nanmax(curves, 0), color=color, alpha=0.15, linewidth=0)
            ax.plot(x, mean, color=color, label=f"{label} (n={len(rs)})")
            ends.append((x[-1], mean[-1], label.split(" (")[0].replace("ACE + ", "+").replace("Memória por resumo", "Resumo")))
        label_ends(ax, ends)
        ax.set_title(title, fontsize=8, color=INK, loc="left")
        ax.set_xlabel("Índice da tarefa na sequência")
        ax.set_xlim(window, None)
    fig.subplots_adjust(wspace=0.3)
    axes[0].set_ylabel(f"Média móvel da acurácia (janela={window})")
    decimal_comma(axes[0])
    for ax in axes:
        ax.legend(loc="lower left", fontsize=6.5)
    fig.savefig(os.path.join(FIG, "fig_learning_curves.pdf"))
    fig.savefig(os.path.join(FIG, "fig_learning_curves.png"))
    plt.close(fig)


def fig_accuracy_bars(df, model="qwen2.5:7b"):
    d = df[(df.model == model) & df.complete]
    order = [a for a in ARMS if a in set(d.arm)]
    fig, ax = plt.subplots(figsize=(3.4 + 0.5 * max(0, len(order) - 5), 2.3))
    for i, arm in enumerate(order):
        sub = d[d.arm == arm]
        m = sub.acc_question.mean()
        ax.bar(i, m, width=0.6, color=ARMS[arm][1], edgecolor="white", linewidth=1)
        if len(sub) > 1:
            ax.scatter([i] * len(sub), sub.acc_question, s=10, color=INK, zorder=3, linewidths=0)
        else:
            ax.errorbar(i, m, yerr=[[m - sub.ci_lo.iloc[0]], [sub.ci_hi.iloc[0] - m]], color=INK, capsize=2, linewidth=0.8)
        top = sub.acc_question.max() if len(sub) > 1 else sub.ci_hi.iloc[0]
        ax.text(i, top + 0.02, f"{100 * m:.1f}%".replace(".", ","), ha="center", fontsize=7, color=INK)
    short = {"static": "Estático\n(A)", "naive": "Resumo\n(B)", "ace": "ACE\n(C)",
             "ace_R14": "Refl. 14B\n(D)", "ace_C14": "Cur. 14B\n(E)", "ace_rag": "Recup.\n(F)"}
    ax.set_xticks(range(len(order)), [short[a] for a in order], fontsize=6)
    ax.set_ylabel("Acurácia por pergunta (ABQ)")
    ax.set_ylim(0, min(1, d.acc_question.max() + 0.15))
    decimal_comma(ax)
    ax.grid(axis="x", visible=False)
    fig.savefig(os.path.join(FIG, "fig_accuracy_bars.pdf"))
    fig.savefig(os.path.join(FIG, "fig_accuracy_bars.png"))
    plt.close(fig)


def fig_context_growth(runs, model="qwen2.5:7b"):
    fig, ax = plt.subplots(figsize=(3.4, 2.2))
    for arm in ("naive", "ace", "ace_R14", "ace_C14"):
        rs = [r for r in runs if r["arm"] == arm and r["model"] == model and r["seed"] == 0 and r["complete"]]
        if not rs:
            continue
        y = [e["context_tokens"] for e in rs[0]["eps"]]
        label, color = ARMS[arm]
        ax.plot(np.arange(1, len(y) + 1), y, color=color, label=label)
    ax.set_xlabel("Índice da tarefa na sequência")
    ax.set_ylabel("Tamanho do contexto (tokens)")
    ax.legend(fontsize=6.5)
    fig.savefig(os.path.join(FIG, "fig_context_growth.pdf"))
    fig.savefig(os.path.join(FIG, "fig_context_growth.png"))
    plt.close(fig)


def fig_playbook_dynamics(runs, model="qwen2.5:7b"):
    """Cumulative helpful vs harmful tags from the Reflector: does the counter signal carry information?"""
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.1), sharey=True)
    for ax, arm in zip(axes, ("ace", "ace_R14", "ace_C14")):
        rs = [r for r in runs if r["arm"] == arm and r["model"] == model and r["seed"] == 0 and r["complete"]]
        if not rs:
            ax.set_visible(False)
            continue
        playbook = json.load(open(os.path.join(rs[0]["dir"], "state.json"), encoding="utf-8"))["memory"]["bullets"]
        added = np.cumsum([len(e["memory"].get("added", [])) for e in rs[0]["eps"]])
        alive = [e["memory"].get("total_bullets", 0) for e in rs[0]["eps"]]
        x = np.arange(1, len(added) + 1)
        ax.plot(x, added, color=AXIS, label="bullets adicionados (acum.)")
        ax.plot(x, alive, color=ARMS[arm][1], label="bullets no playbook")
        ax.set_title(f"{ARMS[arm][0]}\n{len(playbook)} bullets finais", fontsize=7, color=INK, loc="left")
        ax.set_xlabel("Índice da tarefa")
    axes[0].set_ylabel("Bullets")
    axes[0].legend(fontsize=6)
    fig.savefig(os.path.join(FIG, "fig_playbook_dynamics.pdf"))
    fig.savefig(os.path.join(FIG, "fig_playbook_dynamics.png"))
    plt.close(fig)


def bullet_usefulness(runs):
    """Accuracy when the generator cites >=1 bullet vs. when it cites none (ACE arms)."""
    rows = []
    for r in runs:
        if not (r["arm"].startswith("ace") or r["arm"] in PROBE_ARMS) or not r["complete"]:
            continue
        cited = [e["correct"] for e in r["eps"][1:] if e["memory"].get("bullets_used")]
        none = [e["correct"] for e in r["eps"][1:] if not e["memory"].get("bullets_used")]
        rows.append({"run": r["name"], "n_cited": len(cited), "acc_cited": np.mean(cited) if cited else np.nan,
                     "n_not_cited": len(none), "acc_not_cited": np.mean(none) if none else np.nan})
    return pd.DataFrame(rows)


def concept_table(runs, model="qwen2.5:7b"):
    acc = defaultdict(lambda: defaultdict(list))
    for r in runs:
        if r["model"] != model or not r["complete"] or r["arm"] not in ("static", "naive", "ace"):
            continue
        for e in r["eps"]:
            for c in e["concepts"]:
                acc[c][r["arm"]].append(e["correct"])
    rows = [{"concept": c, "n_per_run": len(v.get("static", [])) // max(1, sum(1 for r in runs if r["arm"] == "static" and r["model"] == model and r["complete"])),
             **{a: np.mean(v[a]) for a in ("static", "naive", "ace") if v.get(a)}} for c, v in acc.items()]
    return pd.DataFrame(rows).sort_values("concept") if rows else pd.DataFrame()


def main():
    os.makedirs(FIG, exist_ok=True)
    os.makedirs(TAB, exist_ok=True)
    runs = load_runs()
    df = summary_table(runs)
    df.to_csv(os.path.join(TAB, "summary.csv"), index=False, float_format="%.4f")
    pt = paired_tests(runs)
    pt.to_csv(os.path.join(TAB, "paired_vs_static.csv"), index=False, float_format="%.4f")
    # same test against the full ACE (C); columns named acc_static/... hold the ACE baseline here
    paired_tests(runs, base_arm="ace").rename(columns={"acc_static": "acc_ace"}).to_csv(
        os.path.join(TAB, "paired_vs_ace.csv"), index=False, float_format="%.4f")
    bu = bullet_usefulness(runs)
    bu.to_csv(os.path.join(TAB, "bullet_citation.csv"), index=False, float_format="%.4f")
    ct = concept_table(main_runs(runs))
    ct.to_csv(os.path.join(TAB, "concepts.csv"), index=False, float_format="%.4f")
    probe = probe_table(runs)
    probe.to_csv(os.path.join(TAB, "probe_models.csv"), index=False, float_format="%.4f")

    agg = df[df.complete].groupby(["model", "arm"]).agg(
        n_seeds=("seed", "count"), acc_mean=("acc_question", "mean"), acc_std=("acc_question", "std"),
        prop_subq=("acc_prop_subq", "mean"), first_half=("acc_first_half", "mean"), second_half=("acc_second_half", "mean"),
        ctx_mean=("mean_ctx_tokens", "mean"), adapt_tokens_M=("adapt_tokens_M", "mean"), hours=("hours", "mean")).reset_index()
    agg.to_csv(os.path.join(TAB, "by_arm.csv"), index=False, float_format="%.4f")

    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 40)
    print(df.drop(columns=["run"]).round(3).to_string())
    print("\n", agg.round(3).to_string())
    print("\n", pt.round(4).to_string())
    print("\n", bu.round(3).to_string())
    if len(probe):
        print("\n== Frozen-playbook probe (held-out tasks) ==\n",
              probe.drop(columns=["static_run", "probe_run"]).round(3).to_string())
        fig_probe(probe)

    main = main_runs(runs)
    main_df = df[df.run.isin({r["name"] for r in main})]
    if not main_df.complete.any():
        return
    fig_learning_curves(main)
    fig_accuracy_bars(main_df)
    fig_context_growth(main)
    fig_playbook_dynamics(main)


if __name__ == "__main__":
    main()
