# Changes of the combined report compared with the Stage 2 report

This file is a review aid. It is not part of the report and the `Makefile` does not build it. It lists every difference between `docs/stage2/` (frozen, unchanged) and `docs/stage4/`, and the reason for each, so that a reviewer needs to check only these places. Verify with `diff docs/stage2/<file> docs/stage4/<file>`.

## 1. Files that are identical to Stage 2

`01_2_definitions.md`, `01_3_hardness.md`, `02_brute_force.md`, `05_karmarkar_karp.md`. Nothing to review.

## 2. Files that differ

### `00_title.md` (new title and abstract)

- **What:** the title is now "The Partition Problem: Algorithms, Program and Experiments"; the abstract keeps the description of the four algorithms and adds the implementation and the main experimental findings.
- **Why:** the document now covers Stages 2 and 4 (the instructor asked for one document where possible).
- **Check:** the numbers in the last sentences of the abstract against Sections 9 and 10 ($\kappa \approx 100$ against $64$; $76\%$ at $n \approx 15$; none for $n \ge 50$).

### `01_1_introduction.md` (6 changed lines)

- **Assumptions table.** The bounds $0 \le a_i < 10^{38}$ and $\Sigma(M) < 2^{128}$ are no longer assumptions of the report. They hold only for the native 128-bit type. *Why:* the program was changed to accept numbers of any size (two more arithmetics, Section 1.4), and no limit on $n$ or on the number of sets remains.
- **Roadmap.** One sentence added after the list of the algorithms that names Sections 7 to 11. *Why:* the reader should know where the implementation and the experiments are.

### `01_4_model.md` (12 changed lines)

- **Representation.** Replaced "all numbers are unsigned 128-bit integers" by three types: native, library (Boost.Multiprecision), own (digits in a base $B$, $2 \le B \le 2^{32}$). The algorithms use only addition, subtraction, comparison, parity and halving. *Why:* this is what the program does since the arithmetics were added.
- **No overflow.** Now says that the argument applies to the native type and that the other two cannot overflow. *Why:* follows from the previous change.
- **Cost model.** For the native type the unit-cost model is exact; for the others an operation on $L$ words costs $O(L)$, so the bounds that count operations on numbers get a factor of at most $L$. Memory is counted in numbers of $16$ bytes (native) and $32$ bytes (library). *Why:* Section 9.6 measures this factor, and the analysis of Section 3 needs the size of a number.
- **Ranges.** "Not fixed in this document, determined after implementation" became "determined experimentally (Section 10)". *Why:* they are now determined.

### `03_meet_in_the_middle.md` (4 changed lines)

- **Section 3.6, memory.** "$16$ bytes" became "$16$ bytes in the native type and $32$ bytes in the library type". *Why:* the default arithmetic has $32$-byte numbers, which doubles the memory of the lists.
- **Sweep, no overflow.** "at most $S < 2^{128}$" became "at most $S$". *Why:* the bound $2^{128}$ no longer holds for every type.

### `04_dynamic_programming.md` (4 changed lines)

- **Section 4.7, memory estimate.** Added the $64 \cdot 2^{n/2}$ bytes for the library type next to $32 \cdot 2^{n/2}$ for the native type. *Why:* same as above.
- **After Proposition 4.4.** One sentence says that these are estimates and points to Sections 9.5 and 10. *Why:* the measurements show that the true limit is $T < 100 \cdot 2^{n/2}$, not $64 \cdot 2^{n/2}$. The proposition itself is unchanged and still true for its estimates.

### `06_final_algorithm.md` (11 changed lines)

- **Section 6.1, step 3.** The sentence "the rule is fixed after measuring" is replaced by the rule itself: dynamic programming if $T < \kappa \cdot 2^{n/2}$, otherwise meet in the middle, with $\kappa = 64$ from Proposition 4.4 and the measured value in Section 10. *Why:* the rule is now defined.
- **Section 6.2, parameters, pseudocode and the closing paragraph.** `SOLVE` takes the constant $\kappa$ as a fifth parameter, and the line "whichever is cheaper" became the test `T < κ · 2^(n/2)`. *Why:* the pseudocode must show the rule. The correctness proof (Theorem 6.1) is unchanged: it holds for any choice between the two exact algorithms.

### `07_references.md` to `12_references.md`

- **What:** only the heading changed, from "7. References" to "12. References". The six entries are unchanged.
- **Why:** the new Sections 7 to 11 come before the references.

## 3. New files

- `07_program.md`: the program (modules, input and output, build, options, tests). Written from `README.md` and `deliverable/readme.txt`; **to be checked by someone who knows the code.**
- `08_method.md`: questions, input families (including why `trap` is the worst case), the experiments, the measuring method, the two machines.
- `09_results.md`: results with the graphs of `bench/plots/`. Every number is taken from `bench/results/*.tsv`. The explanations marked "may", "possible cause" or "we did not check" are unverified hypotheses.
- `10_parameters.md`: measured and proposed values of $N_{MITM}$, $T_{DP}$, $W_{DP}$ and $\kappa$.
- `11_conclusions.md`: conclusions and the limits of the experiments.
- `Makefile`, `.gitignore`: build of `partition_report.pdf` with the preamble and filter of Stage 2.

## 4. Where the report and the program disagree

The program uses $\kappa = 32$ and $W_{DP} = 10^{12}$; Section 10 proposes $100$ and $10^{11}$. If the proposal is accepted, the program, the defaults in `--help` and `deliverable/` must change; if not, Section 10 must be changed to the values of the program.

## 5. Not done

- The memory of the algorithms was not measured (Section 8.1).
- The plots show the slowest set of each file, not the average over the sets (Section 8.4).
- The Stage 2 PDF in `docs/stage2/` was not regenerated and does not match the combined report.
