### 1.4 Computational model and number representation

#### Representation

All numbers, that is the elements, their sums and their differences, are non-negative integers, so no sign is needed. The algorithms use them only through addition, subtraction, comparison, a test of parity and halving of an even number, and they are written once for any type that provides these operations. We use three types:

- **Native:** unsigned 128-bit integers. The largest is $2^{128} - 1 \approx 3.4 \cdot 10^{38}$, which has $39$ decimal digits. This type is the fastest, but it bounds the elements and their total (Section 1.1).
- **Library:** the arbitrary-precision integers of the Boost.Multiprecision library. There is no bound on the size of the numbers.
- **Own:** an arbitrary-precision integer of our own, stored as an array of digits in a chosen base $B$ with $2 \le B \le 2^{32}$.

#### No overflow

With the native type, every value computed by an algorithm below is a subset sum or the non-negative difference of two subset sums, hence it lies between $0$ and $\Sigma(M)$. Together with the assumption $\Sigma(M) < 2^{128}$ of Section 1.1 this means that no overflow occurs. Two algorithms need even less: Karmarkar-Karp (Section 5) computes only differences, each at most $\max_i a_i$, and dynamic programming (Section 4) computes only sums up to $\Sigma(M)$, since its target $\Sigma(M)/2$ is at most $T_{DP}$, where $T_{DP}$ is defined below. The other two types cannot overflow.

#### Cost model

We use the unit-cost RAM model: an arithmetic operation or a comparison on a number costs $O(1)$, and so does an operation on a machine word of $w = 64$ bits, which dynamic programming uses for its bitset (Section 4). Time bounds count such operations and are expressed in $n$ and, for dynamic programming, in $\Sigma(M)$. This is exact for the native type. For the other two types an operation on a number of $L$ words costs $O(L)$, so every bound that counts operations on numbers is multiplied by at most $L$; Section 9.6 measures this. Memory is counted in numbers, which take $16$ bytes in the native type and $32$ bytes in the library type, except for the tables of Section 4, which are counted in bits.

#### Ranges of the algorithms

Each exponential algorithm is applied only within a range of inputs, because outside it the algorithm may not finish or may not fit in memory (Section 1.1). The ranges are parameters:

| Algorithm | Range | Limiting resource |
| --- | --- | --- |
| Meet in the middle (Section 3) | $n \le N_{MITM}$ | memory $O(2^{n/2})$ |
| Dynamic programming (Section 4) | $\Sigma(M)/2 \le T_{DP}$ and $n \cdot \Sigma(M)/2 \le W_{DP}$ | memory $O(\Sigma(M) \log n)$ bits, bounded by $T_{DP}$, and time $O(n \cdot \Sigma(M))$, bounded by $W_{DP}$ |

Brute force (Section 2) is the baseline for the other two and is not used by the final algorithm, so it has no range. Dynamic programming has two parameters because its two resources grow differently: the memory depends on the target alone, whereas the time is proportional to $n$ times the target, so a target within $T_{DP}$ still costs too much time when $n$ is large. The values of $N_{MITM}$, $T_{DP}$ and $W_{DP}$ are not fixed by the analysis. They depend on the implementation and on the machine, so they are determined experimentally (Section 10). The analysis of each algorithm holds for any values of the parameters. The final algorithm (Section 6) takes them as input.

---
