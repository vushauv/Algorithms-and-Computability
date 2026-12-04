## 8. Method of the experiments

The experiments check the analysis of Sections 2 to 6 against measurements, and determine the parameters of the final algorithm (Section 10). This section says what was measured, on which inputs and how, so that the measurements can be repeated.

### 8.1 Questions

| | Question | Analysis |
| --- | --- | --- |
| Q1 | Do the running times follow the bounds of the analysis? | Theorems 2.5, 3.5, 4.3, 5.4 |
| Q2 | Up to which $n$ and $T$ are the exact algorithms practical? | Section 1.4 |
| Q3 | When both exact algorithms are in range, which is faster, and is the rule $T < 64 \cdot 2^{n/2}$ of Proposition 4.4 right? | Section 4.7 |
| Q4 | How good is Karmarkar-Karp: how $d$ falls with $n$, and how often it misses a balanced partition? | Section 5.5 |
| Q5 | What does the type of the numbers cost, as a function of the length of the numbers and of the size of the set? | Section 1.4 |

The memory of the algorithms was not measured. Section 9 gives the estimates of the analysis for the memory, not measurements.

### 8.2 Input sets

All inputs are produced by one program with a fixed seed (20261204) and its own generator of random numbers, so that the files are the same on every system. A file holds several sets of one size, in the input format of Section 7.2. The families of sets are:

| Family | Definition | Answer |
| --- | --- | --- |
| `random` | $n$ numbers of exactly $D$ digits, uniform | usually NO |
| `trap` | $n - 1$ numbers $4 r_i$ and one number $4 r + 2$, with random $r_i$, $r$ of $D$ digits | NO, with an even sum |
| `yes` | random numbers of $D$ digits; one number of the first half is replaced so that the two halves have equal sums; then shuffled | YES |
| `target` | like `trap`, with $r_i \in [0, T/(2n)]$, so that $S/2 \approx T$ | NO |
| `small` | $n$ numbers uniform in $[0, M]$, with duplicates and zeros | open |

The family `trap` is the worst case of every exact algorithm. Its sum is $S \equiv 2 \pmod 4$: every $4 r_i$ is divisible by $4$, and $4r + 2$ leaves the remainder $2$. Hence $S$ is even, and the test of parity of Section 1.2 does not decide the input, but the target $T = S/2$ is odd, whereas every subset sum is even, since a subset either contains the number $4r + 2$ and its sum leaves the remainder $2$ modulo $4$, or does not and its sum is divisible by $4$. So no subset has the sum $T$ and the answer is NO, but only after the whole search: brute force visits all $2^{n-1}$ masks, meet in the middle sweeps both lists to the end and dynamic programming executes all $n$ steps. In `random` sets about half of the sets have an odd sum, which is answered at once, and the others may end earlier than in `trap`. Sets of the family `target` also have an even sum and an odd target. Section 9 labels each plot with the family.

### 8.3 Experiments

$I$ is the number of sets in a file and $R$ the number of runs of each set. "All three" means the three arithmetics of Section 1.4: native, library (`boost`) and own with the base $2^{32}$.

| | Algorithm | Sets | Varied | Arithmetics | $I \times R$ |
| --- | --- | --- | --- | --- | --- |
| E1 | brute force | `trap`, $D = 25$ | $n = 2, \dots, 12, 14, \dots, 34$ | all three | $3 \times 3$ |
| E2 | meet in the middle | `trap`, $D = 25$ | $n = 2, \dots, 12, 14, \dots, 50$ | all three | $3 \times 3$ |
| E3a | dynamic programming | `target`, $n = 100$ | $T = 10^3$ to $10^9$ in steps of $\sqrt{10}$ | all three | $5 \times 3$ |
| E3b | dynamic programming | `target`, $T \approx 10^7$ | $n = 2$ to $10^5$ | all three | $2 \times 3$ |
| E4 | Karmarkar-Karp | `random`, $D = 25$ | $n = 2$ to $10^6$ | all three | $20 \times 3$ |
| E5 | dynamic programming and meet in the middle on the same sets | `target` | $n = 24, 28, \dots, 44$ and $T = 10^5, \dots, 10^8$ | library | $5 \times 3$ |
| E6 | Karmarkar-Karp, $d$ only | `random`, $D = 3, 10, 25$; `yes`, $D = 3$ | $n = 4$ to $10^5$ | library | $50 \times 1$ |
| E7 | `SOLVE` | `random`, $D = 25$; `small`, $M = 1000$ | $n = 2$ to $1000$ | library | $5 \times 3$ |
| A1 | Karmarkar-Karp | `random`, $n = 10^4$ | $D = 1$ to $10^4$ | all three | $5 \times 3$ |
| A2 | meet in the middle | `trap`, $n = 30$ | the same $D$ | all three | $5 \times 3$ |
| A3 | brute force | `trap`, $n = 20$ | the same $D$ | all three | $5 \times 3$ |
| A4 | Karmarkar-Karp and meet in the middle | $D = 25$ and $D = 1000$ | the base of `own`, $2$ to $2^{32}$ | own, with the other two as reference | $5 \times 3$ |

E1 to E4 show time against the size of the set, as the analysis states it, E5 compares the two exact algorithms, E6 measures the quality of the approximation, E7 runs the final algorithm, and A1 to A4 compare the arithmetics.

### 8.4 Measurement

- **Timing.** Only the call of the algorithm is timed, with the monotonic clock of the standard library. Reading the input, checking the result and writing are outside. A call that is too short to measure is repeated, $1, 2, 4, \dots$ times, until the repetitions take at least $10$ ms, and the time of the call is the total divided by the number of repetitions. An untimed call precedes the timed ones.
- **Verification.** Before a time is written, the result is checked: a YES comes with two non-empty disjoint parts that cover the set and have equal sums; Karmarkar-Karp returns a partition whose sums differ by $d$; the answer equals the known one for `trap` and `yes`; and all arithmetics give the same answer and the same $d$ on the same set.
- **Limit.** If one file takes more than 30 seconds in one arithmetic (all its sets and runs together), the file is left out whole and the larger files of that experiment are skipped for that arithmetic, so every time in the results comes from a file measured to the end. In E5 and E7 the files are not ordered by difficulty, so there a file over the limit is left out and the next files are still measured. This is why some series end earlier than others.
- **What is plotted.** The time of a set is the median of its $R$ runs. In the plots of Section 9 a point is the time of the **slowest set** of the file, not an average over the sets, because in `random` sets a set with an odd sum is answered at once, in about a microsecond, and an average would mix the two kinds of sets. For the sets of `trap` the median over the sets of a file is at most a third below the slowest one in E1 for $n \ge 20$ (for example, brute force with $n = 28$ in the library arithmetic: the slowest set takes $4.84$ s, the median $4.30$ s). E3b is an exception: its points are the median over the sets, since their targets differ. The files with the complete data keep one row for each run, so any other statistic can be computed from them.
- **Seed and repetition.** The generator, the program of the measurements and the plots are in the repository (`bench/`), and a file of results begins with the commit, the compiler and its flags, and the seed.

### 8.5 Machines

The measurements come from two machines. Absolute times of experiments from different machines are not compared in Section 9.

| | Machine A | Machine B |
| --- | --- | --- |
| System | Windows 11 Home | Ubuntu 24.04.5 |
| Processor | Intel Core i7-1165G7, $2.8$ GHz, 4 cores | Intel Core i7-1355U, 10 cores |
| Memory | $11.7$ GiB | $15$ GiB |
| Compiler | GCC 13.2.0, static | GCC 13.3.0 |
| Flags | `-std=c++20 -O2` | `-std=c++20 -O2` |
| Experiments | E1 to E6, A1 (Nov 25, 2026, commit 6a08e45) | A2 to A4 (Nov 30; the sets of `trap` were changed in the working tree after commit 05ce0d7), E7 (Nov 30; the sizes of E7 were changed in the working tree of commit cfbe1fa) |

The program uses one thread. Two of the series on machine B were built from a working tree that was committed afterwards; their data files name the commit on which that tree was based.
