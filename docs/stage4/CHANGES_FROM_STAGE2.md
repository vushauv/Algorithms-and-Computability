# Changes of the combined report compared with the Stage 2 report

This file is a review aid. It is not part of the report and the `Makefile` does not build it. It lists every difference between `docs/stage2/` (frozen, unchanged) and `docs/stage4/`, and the reason for each, so that a reviewer needs to check only these places. Verify with `diff docs/stage2/<file> docs/stage4/<file>`.

## 1. Files that are identical to Stage 2

`01_2_definitions.md`, `01_3_hardness.md`, `02_brute_force.md`, `05_karmarkar_karp.md`. Nothing to review.

## 2. Files that differ

### `00_title.md` (new title and abstract)

- **What:** the title is now "The Partition Problem: Algorithms, Program and Experiments"; the abstract names the four algorithms with their bounds and the final algorithm, in fewer words than in Stage 2, and adds the implementation and the two main experimental findings.
- **Why:** the document now covers Stages 2 and 4 (the instructor asked for one document where possible).
- **Final algorithm in the abstract.** The sentence on the final algorithm now says that every input is answered by the most efficient algorithm that can decide it, and the second paragraph that the rule $T < 64 \cdot 2^{n/2}$ chose the faster exact algorithm in all 23 measured cells. *Why:* this is the main result of the experiments on the final algorithm (Sections 9.5, 9.7 and 10).
- **Check:** the numbers in the last sentences of the abstract against Sections 9 and 10 (equal times at $\kappa$ between $70$ and $200$, depending on $T$, against $64$; $76\%$ at $n \approx 15$; none for $n \ge 50$). Changed on Dec 4, 2026 with the new measurements (before, the abstract said "below about $100 \cdot 2^{n/2}$, which is 1.6 times the limit") and then shortened to about half: the sentence on the two parameters of the cost, the memory of meet in the middle, the sizes of the measured sets and the list of the confirmed growth rates were removed.

### `01_1_introduction.md` (6 changed lines)

- **Assumptions table.** The bounds $0 \le a_i < 10^{38}$ and $\Sigma(M) < 2^{128}$ are no longer assumptions of the report. They hold only for the native 128-bit type. *Why:* the program was changed to accept numbers of any size (two more arithmetics, Section 1.4), and no limit on $n$ or on the number of sets remains.
- **Roadmap.** One sentence added after the list of the algorithms that names Sections 7 to 11. *Why:* the reader should know where the implementation and the experiments are.

### `01_4_model.md` (12 changed lines)

- **Representation.** Replaced "all numbers are unsigned 128-bit integers" by three types: native, library (Boost.Multiprecision), own (digits in a base $B$, $2 \le B \le 2^{32}$). The algorithms use only addition, subtraction, comparison, parity and halving. *Why:* this is what the program does since the arithmetics were added.
- **No overflow.** Now says that the argument applies to the native type and that the other two cannot overflow. *Why:* follows from the previous change.
- **Cost model.** For the native type the unit-cost model is exact; for the others an operation on $L$ words costs $O(L)$, so the bounds that count operations on numbers get a factor of at most $L$. Memory is counted in numbers of $16$ bytes (native) and $32$ bytes (library). *Why:* Section 9.6 measures this factor, and the analysis of Section 3 needs the size of a number.
- **Ranges.** "Not fixed in this document, determined after implementation" became "determined experimentally (Section 10)". *Why:* they are now determined.

### `03_meet_in_the_middle.md` (4 changed lines)

- **Section 3.6, memory.** "$16$ bytes" became "$16$ bytes in the native type and $32$ bytes in the library type". In the same paragraph (same line), "from tens of megabytes to about a gigabyte" became "to one or two gigabytes". *Why:* the default arithmetic has $32$-byte numbers, which doubles the memory of the lists; with them the lists take $2.1$ GB at $n = 50$ (Section 9.2).
- **Sweep, no overflow.** "at most $S < 2^{128}$" became "at most $S$". *Why:* the bound $2^{128}$ no longer holds for every type.

### `04_dynamic_programming.md` (4 changed lines)

- **Section 4.7, memory estimate.** Added the $64 \cdot 2^{n/2}$ bytes for the library type next to $32 \cdot 2^{n/2}$ for the native type. *Why:* same as above.
- **After Proposition 4.4.** One sentence says that these are estimates and points to Sections 9.5 and 10. *Why:* the measurements show that the factor of equal times is not exactly $64$: it lies between about $70$ and $200$, depending on $T$ (Section 9.5). The proposition itself is unchanged and still true for its estimates.

### `06_final_algorithm.md` (11 changed lines)

- **Section 6.1, step 3.** The sentence "the rule is fixed after measuring" is replaced by the rule itself: dynamic programming if $T < \kappa \cdot 2^{n/2}$, otherwise meet in the middle, with $\kappa = 64$ from Proposition 4.4 and the measured value in Section 10. *Why:* the rule is now defined.
- **Section 6.2, parameters, pseudocode and the closing paragraph.** `SOLVE` takes the constant $\kappa$ as a fifth parameter, and the line "whichever is cheaper" became the test `T < κ · 2^(n/2)`. *Why:* the pseudocode must show the rule. The correctness proof (Theorem 6.1) is unchanged: it holds for any choice between the two exact algorithms.

### `07_references.md` to `12_references.md`

- **What:** only the heading changed, from "7. References" to "12. References". The six entries are unchanged.
- **Why:** the new Sections 7 to 11 come before the references.

## 3. New files

- `07_program.md`: the program (modules, build, options). Written from `README.md` and `deliverable/readme.txt`; **to be checked by someone who knows the code.**
- `08_method.md`: what is common to all experiments, once: the input families (why the exact algorithms get `trap` and `target` sets), the table of the experiments, the measurement (warm-up, runs, the 30-second limit, what a point of a graph is), the machine, and four things to keep in mind (warm calls, small sizes, few sets, one system).
- `09_results.md`: for each experiment the graph of `bench/plots/` and the observations with what follows from them. Every number is computed from `bench/results/*.tsv` (the measurements of Dec 4, 2026 on one machine). Explanations that are not measured are marked as such ("inferred, not verified", "probably", "we did not examine").
- `10_parameters.md`: the values of $N_{MITM}$, $T_{DP}$, $W_{DP}$ and $\kappa$ in the program and the measurements that support them; Section 10.3 states, with a table of the cases, that the final algorithm runs the most efficient algorithm for each input.
- `11_conclusions.md`: conclusions and the limits of the experiments.

Sections 8 to 11 were shortened on Dec 4, 2026 (editing only, no number changed): sentences that restated a table, repeated examples and repeated caveats were removed; the figures are unchanged. Later on the same day the tables of key numbers under the figures of Section 9 were removed, and E4 and A1 to A4 were measured again; E7 was measured again with the new rule of the program ($\kappa = 64$).
- `Makefile`, `.gitignore`, `tex/figures.tex`: build of `partition_report.pdf` with the preamble and filter of Stage 2; `tex/figures.tex` sets every figure where it stands in the text (a floating figure next to a long table ran into the bottom margin).

## 4. Where the report and the program disagreed

Until Dec 4, 2026 the program used $\kappa = 32$ and $W_{DP} = 10^{12}$ and Section 10 proposed $100$ and $10^{11}$. Now both have $\kappa = 64$ and $W_{DP} = 10^{11}$, and Section 10 has one column of values. *Why:* $64$ is the value of Proposition 4.4 and lies in the interval $59$ to $87$ for which the rule chooses the faster algorithm in all 23 cells of E5; $32$ was below it (two cells $2.3$ and $2.6$ times slower) and $100$ misses one cell by $5\%$. $W_{DP} = 10^{11}$ was measured ($1.7$ s); $10^{12}$ was an extrapolation (about $17$ to $46$ s).

## 5. Not done

- The memory of the algorithms was not measured.
- A point of a graph is the median over the sets of a file, not the mean (Section 8.3); E7 shows the slowest set.
- E7 did not run dynamic programming; the step of dynamic programming at $T = 2^{23}$ is explained but the explanation is not verified (Sections 9 and 9.7).
- The Stage 2 PDF in `docs/stage2/` was not regenerated and does not match the combined report.
