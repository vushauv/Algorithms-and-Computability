## 8. Method of the experiments

The experiments check the analysis of Sections 2 to 6 against measured times and give the data for the parameters of the final algorithm (Section 10). This section states what is common to all of them.

### 8.1 Input sets

All inputs are produced by one program from a fixed seed with its own generator of random numbers, so the files are the same on every system. A file holds several sets of one size.

A random set is a poor input for timing an exact algorithm. Half of the random sets have an odd sum and are answered by the test of parity of Section 1.2 in about a microsecond; in a set with a balanced partition, the search stops as soon as it finds one, early or late by chance.

The exact algorithms are therefore timed on sets built so that the answer is NO and is known only at the end of the search. In such a set, $n - 1$ numbers are multiples of $4$ and one number is a multiple of $4$ plus $2$. All the numbers are even, and their sum is $S \equiv 2 \pmod 4$. Hence:

1. $S$ is even, so the test of parity does not decide the input and the algorithm has to run;
2. the target $T = S/2$ is odd, while every subset sum is even, so no subset has the sum $T$ and the answer is NO.

The algorithm can reach this answer only after the whole search: brute force visits all $2^{n-1}$ masks, meet in the middle sweeps both lists to the end, and dynamic programming executes all $n$ steps.

Two families are built in this way. In a `trap` set the numbers have a given number $D$ of digits; it is used where the time depends on $n$. In a `target` set the numbers are small and chosen so that $S/2$ is close to a given $T$; it is used where the time depends on $T$, that is, for dynamic programming. Three more families serve the other experiments: `random` sets for Karmarkar-Karp, whose time does not depend on the answer, and for `SOLVE`; `yes` sets, which have a balanced partition by construction; and `small` sets of small numbers with duplicates and zeros. The table gives the definitions.

| Family | Definition | Answer |
| --- | --- | --- |
| `random` | $n$ numbers of exactly $D$ digits, uniform | NO if the sum is odd, otherwise open |
| `trap` | $n - 1$ numbers $4 r_i$ and one number $4 r + 2$, with random $r_i$, $r$ of $D$ digits | NO, with an even sum |
| `target` | like `trap`, with $r_i$, $r$ uniform in $[0, T/n]$, so that $S/2 \approx T$ | NO, with an even sum |
| `yes` | random numbers of $D$ digits; one number of the first half is replaced so that the two halves have equal sums; then shuffled | YES |
| `small` | $n$ numbers uniform in $[0, 1000]$, with duplicates and zeros | open |

A number of a `trap` set is four times a number of $D$ digits, so it has $D$ or $D + 1$ digits, and the largest of a set has $D + 1$. The target of a `target` set is random around the nominal $T$: between $0.7$ and $1.4$ times $T$ for the sets with $n \le 50$, and within $15\%$ for $n \ge 100$.

### 8.2 Experiments

$I$ is the number of sets in a file and $R$ the number of timed runs of each set. "All three" means the three arithmetics of Section 1.4: native, library (`boost` in the legends of the graphs) and own with the base $2^{32}$.

| | Algorithm | Sets | Varied | Arithmetics | $I \times R$ |
| --- | --- | --- | --- | --- | --- |
| E1 | brute force | `trap`, $D = 25$ | $n = 2$ to $34$, except $13^{*}$ | all three | $3 \times 3$ |
| E2 | meet in the middle | `trap`, $D = 25$ | $n = 2$ to $50$, except $13^{*}$ | all three | $3 \times 3$ |
| E3a | dynamic programming | `target`, $n = 100$ | $T = 10^3$ to $10^9$ in steps of $\sqrt{10}$ | all three | $5 \times 3$ |
| E3b | dynamic programming | `target`, $T = 10^7$ | $n = 2$ to $10^5$ | all three | $2 \times 3$ |
| E4 | Karmarkar-Karp | `random`, $D = 25$ | $n = 2$ to $10^6$ | all three | $20 \times 3$ |
| E5 | dynamic programming and meet in the middle on the same sets | `target` | $n = 24, 28, \dots, 44$ and $T = 10^5, \dots, 10^8$ | library | $5 \times 3$ |
| E6 | Karmarkar-Karp, $d$ only | `random`, $D = 3, 10, 25$; `yes`, $D = 3$ | $n = 4$ to $10^5$ | library | $50 \times 1$ |
| E7 | `SOLVE` | `random`, $D = 25$; `small` | $n = 2$ to $1000$ | library | $5 \times 3$ |
| A1 | Karmarkar-Karp | `random`, $n = 10^4$ | $D = 1$ to $10^4$ | all three | $5 \times 3$ |
| A2 | meet in the middle | `trap`, $n = 30$ | the same $D$ | all three | $5 \times 3$ |
| A3 | brute force | `trap`, $n = 20$ | the same $D$ | all three | $5 \times 3$ |
| A4 | Karmarkar-Karp, meet in the middle | as A1 and A2, $D = 25$ and $1000$ | the base of own, $2$ to $2^{32}$ | own; the other two as reference | $5 \times 3$ |

$^{*}$ 13 is an unlucky number.

E1 to E4 test the bounds of Theorems 2.5, 3.5, 4.3 and 5.4, E5 the comparison of Section 4.7, E6 the quality of the approximation (Section 5.5), E7 the final algorithm with the parameters of the program, and A1 to A4 the cost of the arithmetics. The ranges are those attempted; a curve ends where the time limit of Section 8.3 was reached.

### 8.3 Measurement

- **Timing.** Only the call of the algorithm is timed, with the monotonic clock of the standard library. For each set, one untimed call is followed by $R$ timed runs. The first run repeats a short call $1, 2, 4, \dots$ times, until the repetitions take at least $10$ ms; the other runs use the same number of repetitions. The time of a run is the total divided by that number.
- **Verification.** Every result is checked before its time is written: a YES comes with a valid balanced partition, the sums of the partition of Karmarkar-Karp differ by its $d$, the answer is NO for every `trap` set, and all arithmetics agree on the answer and on $d$.
- **Limit.** One file in one arithmetic may take $30$ seconds in all, with the untimed calls and the checks. A file over the limit is left out whole, and the larger files of the experiment are skipped for that arithmetic (not in E5 and E7, whose files are not ordered by difficulty). Since a file needs at least $I \cdot (R + 1)$ calls, the last point of a curve is a call of at most $30 / (I (R + 1))$ seconds: $3.75$ s for $I = 2$, $2.5$ s for $I = 3$, $1.5$ s for $I = 5$ and $0.375$ s for $I = 20$. This is why the curves of the three arithmetics end at different sizes.
- **Point of a graph.** The time of a set is the median of its $R$ runs, and a point is the median of these times over the sets of the file. In E7 a point is the slowest set, since its files hold `random` sets, and in E6 the mean of $d$ over the $50$ sets. A dashed line $c \cdot f(x)$ is the bound $f$ of the analysis, with $c$ the median of time$/f(x)$ over the points of the longest curve. In A1 to A4 the number of digits is that of the largest number of the set.
- **Repetition.** The generator, the measuring program, the data with one row for each run, and the script of the graphs are in `bench/` of the sources. Each file of results names the commit, the compiler, its flags and the seed, and lists the files that went over the limit.

### 8.4 Machine

All measurements were made on one laptop: Intel Core i7-1355U (two performance and eight efficient cores, a shared cache of $12$ MiB), $15$ GiB of memory, Ubuntu 24.04 with glibc 2.39, GCC 13.3.0 with `-std=c++20 -O2`. The program uses one thread.

### 8.5 What to keep in mind

1. **A repeated call is a warm call.** The earlier calls on the same set prepare the caches and the branch predictor of the processor, so a call of microseconds can be several times shorter than one call on a new set (Section 9).
2. **Small sizes.** For the smallest sets the fixed cost of a call (the preliminary checks, the allocation) dominates, and a curve lies above its bound $c \cdot f$. Constants and ratios are quoted for larger sizes.
3. **Few sets.** A point of a time graph is the median of $2$ to $5$ sets ($20$ in E4; the slowest of $5$ in E7). The `trap` sets of a file differ by a few percent (meet in the middle, $n = 44$, library: $1.45$, $1.47$ and $1.48$ s); where the sets of a file differ more, Section 9 says so.
4. **One system.** The shapes of the curves follow from the algorithms; the constants, and in particular the effect of the allocator in Section 9, may differ on another system such as Windows.
