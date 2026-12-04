# Plots

`plot.py` draws the Stage 4 graphs from the committed measurements in
`bench/results/*.tsv`. It only draws: it runs no benchmark and changes no data.

## Set up

Python 3.12 (tested with 3.12.3), from the repository root:

```sh
python3 -m venv .venv
. .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r bench/plots/requirements.txt
```

## Run

```sh
python3 bench/plots/plot.py
```

It writes one graph per experiment, `bench/plots/<experiment>.png` (`E1.png`,
..., `A4.png`), overwriting the old ones.

## How a point is computed

- The time of a set is the median of its runs; a point is the **median over
  the sets** of a file.
- E7 is the exception: its point is the slowest set, since a random set with
  an odd sum is answered at once by the preliminary check, in about a
  microsecond, and the median would mix the two kinds of sets.
- In E3b $n = 2$ is left out (no table is built for it).
- The dashed line of a complexity bound is $c \cdot f(x)$ with $c$ the median
  of time$/f(x)$ over the points of the longest curve.
- E6 shows the mean of $d$ over the sets, not the median: for large $n$, $d$
  is 0 or 1 by the parity of the sum, and the median jumps between the two.
- The x axis of A1 to A3 and the legend of A4 use the digits of the largest
  number of a set (a number of `trap` has $D + 1$ digits).
- A file over the time limit has no rows in the data. In older data, where
  such a file was cut short (fewer rows than the other files of its
  experiment), it is left out.
