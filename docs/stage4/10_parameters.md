## 10. Parameters of the final algorithm

The final algorithm of Section 6 has four parameters: the ranges $N_{MITM}$, $T_{DP}$ and $W_{DP}$ of Section 1.4, and the constant $\kappa$ of the choice between the exact algorithms (Section 6.1). This section sets them from the measurements of Section 9. The values hold for the library arithmetic, which is the default, on machine A.

### 10.1 Ranges

| Parameter | Limits | Measured | Program | Proposed |
| --- | --- | --- | --- | --- |
| $N_{MITM}$ | memory $64 \cdot 2^{n/2}$ bytes (estimate), time of meet in the middle | $n = 44$: $3.99$ s; $n = 46$: $8.69$ s (E2) | $44$ | $44$ |
| $T_{DP}$ | memory $4T$ bytes (estimate) | $T = 3.2 \cdot 10^8$, $n = 100$: $3.77$ s (E3a) | $3 \cdot 10^8$ | $3 \cdot 10^8$ |
| $W_{DP}$ | time of dynamic programming | $n \cdot T = 10^{11}$: $12.4$ s (E3a); $3 \cdot 10^{11}$: $15.2$ s (E3b) | $10^{12}$ | $10^{11}$ |
| $\kappa$ | equal times of the two exact algorithms | $101$ to $105$ for $28 \le n \le 44$ (E5) | $32$ | $100$ |

- **$N_{MITM} = 44$.** The time of meet in the middle doubles with every two elements. At $n = 44$ one set takes about $4$ s and, by the estimate of Section 9.2, $0.27$ GB; $n = 46$ would take $8.7$ s and $0.54$ GB. We keep $44$, which gives a few seconds for one set; the user may raise it with `--n-mitm`.
- **$T_{DP} = 3 \cdot 10^8$.** The limit comes from the memory: the table `first` has $4T$ bytes, that is $1.2$ GB. The time of one call with $n = 100$ and $T = 3.2 \cdot 10^8$ is $3.8$ s. We keep the value.
- **$W_{DP}$.** The time of dynamic programming is proportional to $n \cdot T$ and does not depend on how the product is split. One unit of work takes about $1.2 \cdot 10^{-10}$ s in E3a ($n = 100$) and about $5 \cdot 10^{-11}$ s in E3b ($T \approx 10^7$), so the limit $W_{DP} = 10^{12}$ allows from about $50$ s to about $120$ s for one set. The limit $10^{11}$ allows about $5$ to $12$ s, which is of the order of the time that meet in the middle needs at its limit $N_{MITM}$, so we propose it.
- **$\kappa = 100$.** Section 9.5 explains the value. The program uses $\kappa = 32$, which sends the sets with $32 \cdot 2^{n/2} \le T < 100 \cdot 2^{n/2}$ to meet in the middle, although dynamic programming is faster there, by a factor of up to about $3$ (for $n = 36$ and $T = 10^7$: $0.20$ s against $0.076$ s). The value $\kappa$ depends on the arithmetic, because the time of meet in the middle does, and the time of dynamic programming does not (Section 9.3). Scaling $\kappa = 100$ by the ratio of the times of meet in the middle at $n = 40$ (E2: $0.426$ s native, $0.944$ s library, $3.34$ s own) gives the estimates $\kappa \approx 45$ for the native and $\kappa \approx 350$ for the own arithmetic. These two estimates come from separate experiments and were not measured on the same sets.

### 10.2 What the choice means for the answer

With these parameters the answer UNKNOWN occurs only for sets with an even sum, $d > 0$, $n > 44$, and either $T > 3 \cdot 10^8$ or $n \cdot T > 10^{11}$ (Theorem 6.1). For numbers of $25$ digits it occurs for every such set with $n \ge 45$, since $T$ is at least of order $10^{24}$ (Section 9.7). For numbers of three digits, Karmarkar-Karp itself finds a balanced partition in all our samples with $n \ge 50$ (Section 9.4), so the answer is YES without an exact algorithm.
