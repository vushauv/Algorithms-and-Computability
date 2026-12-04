"""Draws the Stage 4 graphs from bench/results/*.tsv into bench/plots/*.png.

    pip install -r bench/plots/requirements.txt
    python3 bench/plots/plot.py     (set-up in bench/plots/README.md)

The time of a set is the median of its runs, and a point is the median over
the sets of a file. E7 is the exception, its point is the slowest set: a random
set with an odd sum is answered at once by the preliminary check, in about a
microsecond, and the median would mix the two kinds of sets.
"""
import math
from pathlib import Path

import matplotlib
import numpy as np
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
    # A file over the time limit has no rows (bench leaves it out whole). Kept
    # for older data, where such a file was cut short: drop the files with
    # fewer rows than the others of the experiment.
    keys = ["algorithm", "arithmetic", "base", "file"]
    rows = df.groupby(keys, dropna=False).time_s.transform("size")
    return df[rows == rows.mode()[0]]


def typical(df, x):
    """The median over the sets of the time of a set, for each value of the column x."""
    return df.groupby([x, "set"]).time_s.median().groupby(x).median()


def slowest(df, x):
    """The time of the slowest set for each value of the column x."""
    return df.groupby([x, "set"]).time_s.median().groupby(x).max()


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / f"{name}.png", dpi=150)
    plt.close(fig)


def time_plot(name, x, by, xlabel, title, logx=True, reference=None, mark=None,
              point=typical):
    """Time against the column x, one curve per value of the columns by.

    reference = (label, f) adds the curve c * f(x) of the complexity bound,
    with c the median of time / f(x) over the points of the longest curve, so
    that neither the fixed cost of a call at the small sizes nor one slow
    point at the end moves the line.
    mark = (label, value) adds a vertical line at x = value.
    point is the statistic over the sets of a file, typical or slowest.
    """
    df = load(name)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    longest = None
    for label, part in df.groupby(by):
        time = point(part, x)
        ax.plot(time.index, time.values, marker="o", ms=3, label=" ".join(label))
        if longest is None or time.index[-1] > longest.index[-1]:
            longest = time
    if reference:
        label, f = reference
        c = np.median([t / f(v) for v, t in longest.items()])
        xs = sorted(df[x].unique())
        ax.plot(xs, [c * f(v) for v in xs], "k--", lw=1, label=label)
    if mark:
        ax.axvline(mark[1], color="gray", ls=":", label=mark[0])
    if logx:
        ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("time of one call, s")
    ax.set_title(title)
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    save(fig, name)


def dp_against_n():
    """E3b: dynamic programming against n at a fixed T, with the fit a + b * n.

    The tables are allocated and cleared whatever n is, hence the constant a.
    The sets of a file have targets between 0.7 and 1.4 times 10^7, and the
    time has a step at T = 2^23 (about 8.4 * 10^6), where the first-reach
    table of 4T bytes reaches 32 MiB: a set just above it takes 10 to 18 ms
    longer than one just below (n = 5: 2 ms at T = 6.9 * 10^6, 15 ms at
    T = 10.8 * 10^6). A file has 2 sets, so the points at n = 5 and n = 10
    are the median of one set on each side of the step and lie below the
    line; hence the fit uses n >= 20 only. Most of a (about 19 ms) is paid
    above the step. n = 2 is left out: one of its two numbers is above T and
    the answer is NO before any table.
    """
    df = load("E3b")
    df = df[df.n >= 5]
    fig, ax = plt.subplots(figsize=(7, 4.5))
    points = []
    for arithmetic, part in df.groupby("arithmetic"):
        time = part.groupby(["n", "set"]).time_s.median().groupby("n").median()
        ax.plot(time.index, time.values, marker="o", ms=3, label=arithmetic)
        points += [(n, t) for n, t in time.items() if n >= 20]
    # Least squares on the relative error, so that the small n count too.
    n, t = np.array(points, dtype=float).T
    (a, b), *_ = np.linalg.lstsq(np.column_stack([1 / t, n / t]), np.ones_like(t), rcond=None)
    xs = np.array(sorted(v for v in df.n.unique() if v >= 20), dtype=float)
    ax.plot(xs, a + b * xs, "k--", lw=1,
            label=f"a + b · n for n ≥ 20, a = {a * 1e3:.0f} ms, b = {b * 1e3:.2f} ms")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("n")
    ax.set_ylabel("time of one call, s")
    ax.set_title("E3b: dynamic programming, T ≈ 10^7")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    save(fig, "E3b")


def faster_map():
    """E5: which exact algorithm is faster at each (n, T).

    Two lines: the rule of SOLVE, and the measured line of equal times
    T / c = 2^(n/2). On the whole grid the ratio of the two times is
    proportional to T / 2^(n/2); c is the geometric mean of the factor.
    """
    df = load("E5")
    time = df.groupby(["n", "T_file", "algorithm"]).time_s.median().unstack().reset_index()
    target = df.groupby(["n", "T_file"])["T"].median().values  # the real T of the sets
    c = np.exp(np.mean(np.log(target / 2 ** (time.n / 2) * time.mitm / time.dp)))
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for dp_wins, part in time.groupby(time.dp < time.mitm):
        ax.scatter(part.n, part.T_file, s=80, marker="s" if dp_wins else "o",
                   label="dynamic programming faster" if dp_wins else "meet in the middle faster")
    n = sorted(time.n.unique())
    ax.plot(n, [32 * 2 ** (k / 2) for k in n], "k--", label="rule of SOLVE: T / 32 = 2^(n/2)")
    ax.plot(n, [c * 2 ** (k / 2) for k in n], "k-", lw=1,
            label=f"equal times, measured: T / {c:.0f} = 2^(n/2)")
    ax.set_yscale("log")
    ax.set_xticks(n)
    ax.set_xlabel("n")
    ax.set_ylabel("T")
    ax.set_title("E5: the faster exact algorithm (boost)")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2)  # below: it hid points
    save(fig, "E5")


def quality():
    """E6: the discrepancy d of Karmarkar-Karp, and the balanced sets it misses."""
    df = load("E6")
    df["d"] = df.d.astype(float)
    fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4.5))
    for (family, digits), part in df.groupby(["family", "D"]):
        # The mean: for large n, d is 0 or 1 by the parity of the sum, and the
        # median of such a quantity jumps between the two.
        mean = part.groupby("n").d.mean()
        left.plot(mean.index, mean.values, marker="o", ms=3, label=f"{family}, D = {digits:.0f}")
    left.set_xscale("log")
    left.set_yscale("symlog")  # d is often 0
    left.set_ylim(bottom=-0.5)
    left.set_xlabel("n")
    left.set_ylabel("mean d")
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
    right.set_title("E6: balanced sets that Karmarkar-Karp misses (D = 3)")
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
        # The column digits, not D of the file name: a number of trap has D + 1 digits.
        for digits, series in own.groupby("digits"):
            time = typical(series, "base")
            ax.plot(time.index, time.values, marker="o", ms=3, label=f"own, {digits:.0f} digits")
        others = part[part.arithmetic != "own"].groupby(["arithmetic", "digits"])
        for i, ((arithmetic, digits), series) in enumerate(others):
            ax.axhline(typical(series, "file").max(), ls="--", color=f"C{i + 2}",
                       label=f"{arithmetic}, {digits:.0f} digits")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("base of own")
        ax.set_ylabel("time of one call, s")
        ax.set_title(f"A4: {title}")
        ax.grid(True, which="both", alpha=0.3)
        ax.legend()
    save(fig, "A4")


if __name__ == "__main__":
    time_plot("E1", "n", ["arithmetic"], "n", "E1: brute force", logx=False,
              reference=("c · 2^n", lambda n: 2.0 ** n))
    time_plot("E2", "n", ["arithmetic"], "n", "E2: meet in the middle", logx=False,
              reference=("c · n · 2^(n/2)", lambda n: n * 2.0 ** (n / 2)))
    time_plot("E3a", "T_file", ["arithmetic"], "T", "E3a: dynamic programming, n = 100",
              reference=("c · T", lambda T: T))
    dp_against_n()
    time_plot("E4", "n", ["arithmetic"], "n", "E4: Karmarkar-Karp",
              reference=("c · n log n", lambda n: n * math.log(n)))
    faster_map()
    quality()
    time_plot("E7", "n", ["family"], "n", "E7: SOLVE (boost)", mark=("N_MITM = 44", 44),
              point=slowest)
    # The column digits, not D of the file name: a number of trap has D + 1 digits.
    time_plot("A1", "digits", ["arithmetic"], "digits of a number", "A1: Karmarkar-Karp, n = 10000")
    time_plot("A2", "digits", ["arithmetic"], "digits of a number", "A2: meet in the middle, n = 30")
    time_plot("A3", "digits", ["arithmetic"], "digits of a number", "A3: brute force, n = 20")
    bases()
    print(f"graphs written to {HERE}")
