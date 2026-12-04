## 10. Parameters of the final algorithm

The final algorithm has four parameters: the ranges $N_{MITM}$, $T_{DP}$ and $W_{DP}$ of Section 1.4 and the constant $\kappa$ of Section 6.1. The table gives their values in the program with the measurements of Section 9 that support them, for the library arithmetic, which is the default, on the machine of Section 8.4.

### 10.1 Ranges

| Parameter | Bounds | Value | Measured |
| ----- | --------- | ----- | ------------ |
| $N_{MITM}$ | time and memory of meet in the middle | $44$ | $n = 44$: $1.47$ s; $n = 45$: $2.26$ s (E2) |
| $T_{DP}$ | memory of dynamic programming, $4T$ bytes | $3 \cdot 10^8$ | $T = 3 \cdot 10^8$, $n = 100$: $1.39$ s (E3a) |
| $W_{DP}$ | time of dynamic programming | $10^{11}$ | $n \cdot T = 10^{11}$: $1.70$ s (E3b) |
| $\kappa$ | equal times of the two exact algorithms | $64$ | $59$ to $87$ fit every cell of E5 |

- **$N_{MITM} = 44$.** One set takes $1.5$ s, and the lists take $0.27$ GB by the estimate of Section 9.2; every two further elements double both. The value is a choice of how long one set may take, and the measurements give no reason to change it.
- **$T_{DP} = 3 \cdot 10^8$.** The bound comes from the memory: the table `first` has $4T$ bytes, that is, $1.2$ GB. The time at this bound is small for moderate $n$ ($1.4$ s for $n = 100$), so the time is bounded by $W_{DP}$ and not by $T_{DP}$.
- **$W_{DP}$.** The largest work measured, $n \cdot T = 10^{11}$ with $n = 10^4$ and $T \approx 10^7$, takes $1.70$ s, that is, $1.7 \cdot 10^{-11}$ s per unit of work; with $n = 100$ and $T = 3 \cdot 10^8$ the rate is $4.6 \cdot 10^{-11}$ s, because the term $a(T)$ of Section 9.3 counts more for a small $n$. Hence $W_{DP} = 10^{11}$ bounds the time of one set by about $2$ to $5$ s, of the order of the $1.5$ s of meet in the middle at $N_{MITM}$.
- **$\kappa = 64$.** This is the value that Proposition 4.4 derives from the two cost estimates. On the grid of E5 every $\kappa$ from $59$ to $87$ chooses the faster algorithm in all cells (Section 9.5), so the value of the analysis is also the one that the measurements support. No single value is right for every set, since the factor of equal times depends on $T$ ($70$ to $200$); a set close to the line may get the algorithm that is slower by a small factor, at most $2.1$ among the $115$ sets measured.

The interval for $\kappa$ holds for the library arithmetic. The time of dynamic programming does not depend on the arithmetic (Section 9.3), whereas that of meet in the middle is half as long in the native arithmetic and $1.7$ to $2.7$ times longer in the own one (Section 9.2). The factor of equal times should change by the same ratios; this is an estimate, as E5 was measured in the library arithmetic only.

### 10.2 What the choice means for the answer

The answer UNKNOWN occurs only for sets with an even sum, $d > 0$, $n > N_{MITM}$, and either $T > T_{DP}$ or $n \cdot T > W_{DP}$ (Theorem 6.1). For numbers of $25$ digits this is every such set with $n \ge 45$, since $T$ is at least of order $10^{24}$ (Section 9.7). For numbers of three digits, Karmarkar-Karp itself reached $d = 0$ in every sampled set with an even sum and $n \ge 50$ (Section 9.4), so the answer there is YES without an exact algorithm.
