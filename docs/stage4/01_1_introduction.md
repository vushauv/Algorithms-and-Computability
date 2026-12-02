## 1. Problem statement

### 1.1 Introduction

The terms used in this section are defined formally in Section 1.2.

Let $M = \{a_1, \dots, a_n\}$ be a finite multiset of non-negative integers, that is, a collection in which values may repeat. A *partition* of $M$ is a division of it into two non-empty parts $A$ and $B$. It is *balanced* if $\Sigma(A) = \Sigma(B)$, where $\Sigma$ denotes the sum of the elements of a part.

For example, $\{3, 1, 4, 2\}$ has the balanced partition $A = \{3, 2\}$, $B = \{1, 4\}$, with $\Sigma(A) = \Sigma(B) = 5$. The multiset $\{1, 1, 4\}$ has no balanced partition: it would require $\Sigma(A) = \Sigma(M)/2 = 3$, but no subset of $\{1, 1, 4\}$ has sum $3$.

#### The two problems

We consider two problems. Section 1.2 gives their formal definitions.

- **The decision problem.** Given $M$, decide whether a balanced partition exists. The answer is YES or NO. The exact algorithms below solve it in its search form: they return a balanced partition when one exists, and NO otherwise.
- **The optimisation problem.** Given $M$, find a partition minimising the *discrepancy* $d(A, B) = |\Sigma(A) - \Sigma(B)|$. A partition is balanced if and only if $d(A, B) = 0$.

The decision problem is NP-complete [Karp 1972]. Hence no polynomial-time algorithm for it is known, and none exists unless P = NP. It is NP-complete only in the weak sense: it admits an algorithm whose running time is polynomial in $n$ and $\Sigma(M)$, a *pseudo-polynomial* algorithm [Garey and Johnson 1979]. Two parameters therefore govern the cost: the number of elements $n$ and the magnitude of $\Sigma(M)$. The algorithms below differ in which of them their cost depends on.

#### The algorithms of this report

We present four algorithms.

- **Section 2, brute force.** It enumerates all $2^n$ subsets. Time $\Theta(2^n)$ with a Gray-code enumeration, memory $O(1)$ beyond the input. It serves as the baseline and is not part of the final algorithm.
- **Section 3, meet in the middle.** It splits $M$ into two halves and combines their subset sums [Horowitz and Sahni 1974]. Time $O(n \cdot 2^{n/2})$, memory $O(2^{n/2})$, independent of the magnitude of the elements.
- **Section 4, dynamic programming.** It computes the set of reachable subset sums and reads a subset with the target sum back from a table. Time $O(n \cdot \Sigma(M))$, which is pseudo-polynomial.
- **Section 5, Karmarkar-Karp differencing.** This is a polynomial-time approximation algorithm, with time $O(n \log n)$ [Karmarkar and Karp 1983]. It returns a partition for every input, balanced or not, and its discrepancy is bounded (Section 5.5). We also quote its expected behaviour on random inputs [Yakir 1996].

None of the four algorithms is efficient for every input. Section 6 defines a final algorithm that selects, for each input, the algorithm that best matches it. For each algorithm we give pseudocode, a description, a correctness proof and a complexity analysis. Sections 7 to 10 then turn to the implementation: Section 7 describes the program, Section 8 the method of the experiments, Section 9 their results, which check the analysis, and Section 10 the parameters of the final algorithm that they determine. Section 11 gives the conclusions.

The remainder of this section is organised as follows: the constraints and assumptions on the input (below), the formal definitions (Section 1.2), the hardness results (Section 1.3) and the computational model (Section 1.4).

#### Constraints on the input

The input is a multiset $M = \{a_1, \dots, a_n\}$ of non-negative integers. Equal values are different elements and are distinguished by their position $1, \dots, n$. Both parts of a partition must be non-empty, because we do not assign a sum to the empty part, in particular we do not set it to $0$. Consequently $n \ge 2$, and a multiset with one element has no partition.

#### Assumptions

The analysis also rests on the following assumptions. An input that violates one of them is rejected with an error message and is never truncated.

| Assumption | Reason |
| --- | --- |
| Each $a_i$ is a non-negative integer with any number of decimal digits, and $n$ is not bounded. | The numbers of interest have about $25$ digits, which exceed $64$ bits. Section 1.4 describes three representations of the numbers; the algorithms do not depend on the choice. |
| With the representation by unsigned 128-bit integers only: $0 \le a_i < 10^{38}$ and $\Sigma(M) < 2^{128}$. | This is the range of that type. It is the fastest representation (Section 9.6); the other two have no such bound. |
| Each exponential algorithm is applied only within a stated range of $n$ or of the target sum. | Outside its range it may not finish or fit in memory; Section 6 then uses the approximation. |

