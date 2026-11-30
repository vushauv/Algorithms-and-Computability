"""Draws the Stage 4 graphs from bench/results/*.tsv into bench/plots/*.png.

    pip install -r bench/plots/requirements.txt
    python3 bench/plots/plot.py     (set-up in bench/plots/README.md)

Every point is the time of one call on the slowest set of a file (the median
of the runs of that set). Not the median over the sets: a random set with an
odd sum is answered at once by the preliminary check, in about a microsecond.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
RESULTS = HERE.parent / "results"


def load(name):
    df = pd.read_csv(RESULTS / f"{name}.tsv", sep="\t", comment="#", dtype={"d": str})
    df = df[df.status == "ok"].copy()
    # The parameters of a file are in its name: trap_n30, random_d25_n10000, n100_T1000.
    df["family"] = df.file.str.extract(r"^([a-z]+)", expand=False)
    df["D"] = df.file.str.extract(r"_d(\d+)", expand=False).astype(float)
    df["T_file"] = df.file.str.extract(r"_T(\d+)", expand=False).astype(float)
    # The 5-minute rule cuts a series without marking it: drop the files with
    # fewer rows than the others of the experiment.
    keys = ["algorithm", "arithmetic", "base", "file"]
    rows = df.groupby(keys, dropna=False).time_s.transform("size")
    return df[rows == rows.mode()[0]]


def slowest(df, x):
    """The time of the slowest set for each value of the column x."""
    return df.groupby([x, "set"]).time_s.median().groupby(x).max()


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / f"{name}.png", dpi=150)
    plt.close(fig)


def time_plot(name, x, by, xlabel, title, logx=True):
    """Time against the column x, one curve per value of the columns by."""
    df = load(name)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for label, part in df.groupby(by):
        time = slowest(part, x)
        ax.plot(time.index, time.values, marker="o", ms=3, label=" ".join(label))
    if logx:
        ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("time of one call, s")
    ax.set_title(title)
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    save(fig, name)


def faster_map():
    """E5: which exact algorithm is faster at each (n, T), with the rule of SOLVE."""
    df = load("E5")
    time = df.groupby(["n", "T_file", "algorithm"]).time_s.median().unstack().reset_index()
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for dp_wins, part in time.groupby(time.dp < time.mitm):
        ax.scatter(part.n, part.T_file, s=80, marker="s" if dp_wins else "o",
                   label="dynamic programming faster" if dp_wins else "meet in the middle faster")
    n = sorted(time.n.unique())
    ax.plot(n, [32 * 2 ** (k / 2) for k in n], "k--", label="T / 32 = 2^(n/2)")
    ax.set_yscale("log")
    ax.set_xticks(n)
    ax.set_xlabel("n")
    ax.set_ylabel("T")
    ax.set_title("E5: the faster exact algorithm (boost)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    save(fig, "E5")


def quality():
    """E6: the discrepancy d of Karmarkar-Karp, and the balanced sets it misses."""
    df = load("E6")
    df["d"] = df.d.astype(float)
    fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4.5))
    for (family, digits), part in df.groupby(["family", "D"]):
        median = part.groupby("n").d.median()
        left.plot(median.index, median.values, marker="o", ms=3, label=f"{family}, D = {digits:.0f}")
    left.set_xscale("log")
    left.set_yscale("symlog")  # d is often 0
    left.set_ylim(bottom=-0.5)
    left.set_xlabel("n")
    left.set_ylabel("median d")
    left.set_title("E6: discrepancy of Karmarkar-Karp")
    left.grid(True, alpha=0.3)
    left.legend()

    yes = df[df.family == "yes"]
    missed = (yes.d > 0).groupby(yes.n).mean()
    right.plot(missed.index, missed.values, marker="o", ms=3)
    right.set_xscale("log")
    right.set_ylim(-0.05, 1.05)
    right.set_xlabel("n")
    right.set_ylabel("share of balanced sets with d > 0")
    right.set_title("E6: balanced sets that Karmarkar-Karp misses")
    right.grid(True, alpha=0.3)
    save(fig, "E6")


def bases():
    """A4: time against the base of own, boost and native as horizontal lines."""
    df = load("A4")
    names = {"kk": "Karmarkar-Karp, n = 10000", "mitm": "meet in the middle, n = 30"}
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    for ax, (algorithm, title) in zip(axes, names.items()):
        part = df[df.algorithm == algorithm]
        own = part[part.arithmetic == "own"]
        for digits, series in own.groupby("D"):
            time = slowest(series, "base")
            ax.plot(time.index, time.values, marker="o", ms=3, label=f"own, D = {digits:.0f}")
        others = part[part.arithmetic != "own"].groupby(["arithmetic", "D"])
        for i, ((arithmetic, digits), series) in enumerate(others):
            ax.axhline(slowest(series, "file").max(), ls="--", color=f"C{i + 2}",
                       label=f"{arithmetic}, D = {digits:.0f}")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("base of own")
        ax.set_ylabel("time of one call, s")
        ax.set_title(f"A4: {title}")
        ax.grid(True, which="both", alpha=0.3)
        ax.legend()
    save(fig, "A4")


if __name__ == "__main__":
    time_plot("E1", "n", ["arithmetic", "family"], "n", "E1: brute force", logx=False)
    time_plot("E2", "n", ["arithmetic", "family"], "n", "E2: meet in the middle", logx=False)
    time_plot("E3a", "T_file", ["arithmetic"], "T", "E3a: dynamic programming, n = 100")
    time_plot("E3b", "n", ["arithmetic"], "n", "E3b: dynamic programming, T = 10^7")
    time_plot("E4", "n", ["arithmetic"], "n", "E4: Karmarkar-Karp")
    faster_map()
    quality()
    time_plot("E7", "n", ["family"], "n", "E7: SOLVE (boost)")
    time_plot("A1", "D", ["arithmetic"], "digits of a number", "A1: Karmarkar-Karp, n = 10000")
    time_plot("A2", "D", ["arithmetic"], "digits of a number", "A2: meet in the middle, n = 30")
    time_plot("A3", "D", ["arithmetic"], "digits of a number", "A3: brute force, n = 20")
    bases()
    print(f"graphs written to {HERE}")
