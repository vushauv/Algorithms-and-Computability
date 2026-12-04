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

- The time of a set is the median of its runs; a point is the **slowest set**
  of a file. Not the median over the sets: a random set with an odd sum is
  answered at once by the preliminary check, in about a microsecond.
- E3b is the exception: its point is the median over the sets, since their
  targets differ, and $n = 2$ is left out (no table is built for it).
- A file over the time limit has no rows in the data. In older data, where
  such a file was cut short (fewer rows than the other files of its
  experiment), it is left out.
