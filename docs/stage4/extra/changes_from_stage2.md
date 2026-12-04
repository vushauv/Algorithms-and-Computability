# The Partition Problem: Changes between Stage 2 and the Final Version

The final report contains the Stage 2 document as its Sections 1 to 6. Two things changed in them.

## 1. The values that were not known at Stage 2

Stage 2 left open the values that say which algorithm can be used on a given input on a particular machine. They are now set from our measurements (Section 10 of the report).

| Parameter | Value | Meaning |
|------|------|------------------------------------------------|
| $N_{MITM}$ | $44$ | meet in the middle runs for at most $44$ numbers |
| $T_{DP}$ | $3 \cdot 10^8$ | dynamic programming runs for a target sum $T$ up to this value |
| $W_{DP}$ | $10^{11}$ | dynamic programming runs only when $n \cdot T$ is at most this value |
| $\kappa$ | $64$ | when both are in range, dynamic programming is chosen if $T < \kappa \cdot 2^{n/2}$, otherwise meet in the middle |

The document uses these values wherever it gave none before.

## 2. The algorithms return the subsets, not only YES or NO

As agreed during the laboratories, the program returns the two subsets and not only the answer YES or NO. Every exact algorithm (brute force, meet in the middle and dynamic programming) and the final algorithm now return a partition into two subsets with equal sums whenever one exists. The descriptions, the pseudocode, the proofs of correctness and the complexity analysis were updated to match in all sections of the document (Sections 1 to 6).
