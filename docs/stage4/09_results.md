## 9. Results

The axes are logarithmic unless a graph says otherwise, so a curve parallel to its dashed line $c \cdot f$ (Section 8.3) has the growth $f$ of the analysis. Times are those of the library arithmetic unless another one is named.

Three effects come from the machine and not from the algorithms. Their causes are inferred from the data and were not verified.

1. *Warm calls.* A call repeated on the same small set is faster than a call on a new set (Section 8.5). In E2 the native points below $n \approx 25$ are up to about $3.5$ times too low, with a jump by a factor of $3.7$ between $n = 20$ and $n = 21$; the ratios between the arithmetics are therefore quoted for $n \ge 25$.
2. *The allocator.* Dynamic programming has a step at $T = 2^{23} \approx 8.4 \cdot 10^6$, where the table `first` reaches $32$ MiB: above it the tables are obtained from the operating system anew at every call, which costs $10$ to $18$ ms at the step and time in proportion to $T$ beyond it. A point whose sets lie on both sides of the step ($n = 5$ and $n = 10$ in E3b) falls below its curve.
3. *The caches.* The time per unit of the bound rises slowly where the data outgrow the caches: for dynamic programming below the step, and for Karmarkar-Karp at the largest $n$.

### 9.1 Brute force (E1)

![E1: brute force, time against $n$ (`trap`, $D = 25$)](../../bench/plots/E1.png){width=65%}

The time doubles with every element (on average by a factor of $1.98$ to $2.00$ per element from $n = 20$ on, in the three arithmetics), as Theorem 2.5 states. The two long arithmetics are $9$ to $12$ times slower than the native one, because the loop is one addition or subtraction and one comparison of numbers for each mask. At $n = 28$ brute force takes about a second and is $340$ times slower than meet in the middle ($1.28$ s against $3.7$ ms), so it serves only as the baseline.

### 9.2 Meet in the middle (E2)

![E2: meet in the middle, time against $n$ (`trap`, $D = 25$)](../../bench/plots/E2.png){width=65%}

The time follows $n \cdot 2^{n/2}$ (Theorem 3.5): from $n = 30$ to $n = 44$ it grows by a factor of $1.45$ per element, which is $\sqrt{2}$ times the growth of the factor $n$. For $n \ge 25$ the library arithmetic is $2.0$ to $2.2$ times slower than the native one. The own arithmetic is $1.7$ to $1.9$ times slower than the library one up to $n = 36$. By the analysis the memory is $64 \cdot 2^{n/2}$ bytes with $32$-byte numbers: $0.27$ GB for $n = 44$ and $2.1$ GB for $n = 50$.

### 9.3 Dynamic programming (E3)

![E3a: dynamic programming, time against $T$ (`target`, $n = 100$)](../../bench/plots/E3a.png){width=65%}

![E3b: dynamic programming, time against $n$ (`target`, $T \approx 10^7$)](../../bench/plots/E3b.png){width=65%}

- *Linear in $T$, with two constants.* In E3a time$/T$ is $1.9$ to $2.7$ ns for $10^4 \le T \le 3.2 \cdot 10^6$ and $4.0$ to $4.6$ ns for $T \ge 10^7$. The time is thus linear in $T$ on each side of the step at $T = 2^{23}$, as Theorem 4.3 states, with a constant about twice as large on the right.
- *Linear in $n$.* In E3b the points with $n \ge 20$ lie within $9\%$ of $a + b \cdot n$ with $a = 19$ ms, the allocation and the clearing of the tables, and $b = 0.17$ ms; $n = 10^4$ takes $1.70$ s.
- *The arithmetic does not matter.* The three curves coincide within $11\%$ from $T = 10^5$ on, because the numbers are converted to machine words once and the loop works on the bitset.

**Implication.** The time of dynamic programming is $a(T) + b \cdot n \cdot T$ with a term $a(T)$ that is proportional to $T$ and is not small: at $T \approx 10^7$ it equals about $110$ steps of the algorithm. The estimated memory, $4(T + 1)$ bytes for `first` and $T/8$ bytes for the bitset (Section 4.7), is $1.2$ GB at $T = 3 \cdot 10^8$.

### 9.4 Karmarkar-Karp: time and quality (E4, E6)

![E4: Karmarkar-Karp, time against $n$ (`random`, $D = 25$)](../../bench/plots/E4.png){width=65%}

The time follows $n \log n$ (Theorem 5.4): in the library arithmetic time$/(n \ln n)$ stays between $49$ and $54$ ns from $n = 50$ to $n = 10^5$. It rises at the largest size (to $69$ ns at $n = 3 \cdot 10^5$; in the native arithmetic from $29$ ns at $10^5$ to $42$ ns at $3 \cdot 10^5$). The native arithmetic is $1.7$ to $1.9$ times faster than the library one from $n = 1000$ on, and the own arithmetic is within about $20\%$ of the library one up to $n = 3 \cdot 10^4$. The approximation is cheap enough to be run on every input, as the final algorithm does.

![E6: mean discrepancy of Karmarkar-Karp, and the share of balanced sets that it misses](../../bench/plots/E6.png){width=100%}

The discrepancy falls faster than any power of $n$: for $D = 25$ the mean is $10^{25} \cdot n^{-\alpha \ln n}$ with $\alpha$ between $0.64$ and $0.78$ for $6 \le n \le 1000$, the form $n^{-\Theta(\log n)}$ of Section 5.5. It falls to its floor, where $d$ is $0$ for an even sum and $1$ for an odd one and the mean is about $0.5$ (between $0.36$ and $0.54$); the floor is reached at $n = 50$ for $D = 3$, at $n = 1000$ for $D = 10$ and at $n = 10^5$ for $D = 25$. On the `yes` sets the method misses the balanced partition in $16\%$ of the sets at $n = 6$, in $76\%$ at $n = 15$ (the maximum), and in none of the $50$ sets at $n = 4$ and from $n = 50$ on.

**Implication.** With numbers of three digits the exact algorithms add something to the approximation only for about $6 \le n \le 30$. The misses were measured for $D = 3$ only; for longer numbers the floor is reached later, so the exact algorithms presumably matter up to a larger $n$.

### 9.5 Dynamic programming against meet in the middle (E5)

![E5: the faster exact algorithm for each $n$ and $T$ (`target`, library arithmetic)](../../bench/plots/E5.png){width=65%}

A square is a cell of the grid where dynamic programming is faster, a circle one where meet in the middle is; the cell $n = 44$, $T = 10^8$ went over the limit. Since the two costs grow like $T$ and like $2^{n/2}$, the cells are separated by a line $T = \kappa \cdot 2^{n/2}$ (Section 6.1). For each cell let $\kappa^* = (T / 2^{n/2}) \cdot t_{MITM} / t_{DP}$ be the value of $\kappa$ that would make the two times $t_{DP}$ and $t_{MITM}$ equal there. $T$ is here the median real target of the sets of the cell, which differs from the nominal one by up to $12\%$ (Section 8.1). Over $n = 24, \dots, 44$ it is $168$ to $203$ at $T = 10^5$, $139$ to $180$ at $T = 10^6$, $77$ to $99$ at $T = 10^7$ and $71$ to $84$ at $T = 10^8$.

- *The factor is not one constant.* $\kappa^*$ falls as $T$ grows, because the cost of dynamic programming per unit of $T$ grows two to three times over this range (it is lower than in Section 9.3, where $n = 100$), while the time of meet in the middle depends on $n$ almost alone. The dashed line of the graph, $\kappa = 121$, is the geometric mean of $\kappa^*$ over the $23$ cells. In the five cells where the two times differ by less than a factor of $3$, $\kappa^*$ is $139$ and $149$ ($T = 10^6$) and $80$, $86$ and $83$ ($T \ge 10^7$), with the geometric mean $103$.
- *What the grid decides.* Every $\kappa$ from $59$ to $87$ chooses the faster algorithm in all $23$ cells, and every $\kappa$ up to $153$ in all but the cell $n = 40$, $T = 10^8$, where the two times are equal within $5\%$ ($0.34$ s and $0.32$ s). The grid is too coarse to narrow the interval further.
- *The solid line, $\kappa = 64$,* is the rule of the program (Section 10) and the value of Proposition 4.4. It separates the squares from the circles: in all $23$ cells `SOLVE` runs the faster algorithm. The algorithm that it does not run would take from $1.05$ to about $8000$ times longer, $28$ times in the median. Of the $115$ single sets the rule is right for $113$; the other two lie next to the line ($n = 28$, $T \approx 10^6$ and $n = 40$, $T \approx 10^8$), and there the algorithm chosen is $2.1$ and $1.2$ times slower.

**Implication.** The rule derived in the analysis, with $\kappa = 64$ of Proposition 4.4, is confirmed: it lies in the interval that the measurements support, and with it the final algorithm runs the faster exact algorithm in every measured cell. The estimated memory points the other way: at $T = 100 \cdot 2^{n/2}$ dynamic programming needs $4T = 400 \cdot 2^{n/2}$ bytes and meet in the middle $64 \cdot 2^{n/2}$ bytes (Sections 3.6 and 4.7).

### 9.6 The three arithmetics (A1 to A4)

A1 to A3 vary the length of the numbers for sets of a fixed size.

![A1: Karmarkar-Karp, $n = 10^4$, time against the number of digits (`random`)](../../bench/plots/A1.png){width=60%}

![A2: meet in the middle, $n = 30$, time against the number of digits (`trap`)](../../bench/plots/A2.png){width=60%}

![A3: brute force, $n = 20$, time against the number of digits (`trap`)](../../bench/plots/A3.png){width=60%}

- *Length of the numbers.* The time of the library arithmetic is nearly flat up to about $100$ digits and then grows, the faster the more of the work is arithmetic: from $300$ to $3000$ digits by a factor of $2.0$ for Karmarkar-Karp, $3.8$ for meet in the middle and $5.1$ for brute force. This is the factor of at most $L$ of Section 1.4.
- *Native.* It is faster than the library arithmetic by a factor of $1.6$ to $1.9$ for Karmarkar-Karp, $2.0$ to $2.5$ for meet in the middle, and $5.7$ to $9.6$ for brute force. Its curve ends at $30$ digits in A1, since the sum of $10^4$ numbers of $36$ digits exceeds $2^{128}$, and at $37$ digits in A2 and A3.
- *Own, base $2^{32}$.* It is within $13\%$ of the library arithmetic for Karmarkar-Karp between $10$ and $100$ digits, except for one point at $38$ digits, and falls behind as the numbers grow: at $3000$ digits by a factor of $2.1$ for Karmarkar-Karp, $4.6$ for meet in the middle and $21$ for brute force.
- *Very short numbers.* With numbers of two digits meet in the middle is $1.3$ to $1.9$ times faster than with six digits, since the lists then hold few distinct sums.
- *Missing points.* The files with $D = 10^4$ went over the limit in A1 (library and own) and in A3 (own); in A1 because of the checks of the measuring program, which the limit also covers, and not of the algorithm, which needs $11$ and $23$ ms at $3000$ digits.

![A4: time against the base of the own arithmetic](../../bench/plots/A4.png){width=100%}

The time falls as the base grows, since a number has fewer digits in a larger base: from the base $16$ to $2^{32}$ by a factor of $5.0$ for Karmarkar-Karp and $7.0$ for meet in the middle on numbers of about $1000$ digits, while the number of digits falls by a factor of $8$. With the base $2^{32}$ the own arithmetic equals the library one for Karmarkar-Karp on numbers of $25$ digits and is $1.7$ and $3.6$ times slower for meet in the middle at $26$ and $1001$ digits. The numbers of about $1000$ digits have no points at the bases $2$ and $3$, whose files went over the limit or were then skipped.

**Implication.** The native arithmetic is the fastest where its range suffices, by a factor that grows with the share of arithmetic in the algorithm; beyond its range the library arithmetic is the choice at every length, and the own arithmetic is competitive only with the largest base and short numbers.

### 9.7 The final algorithm (E7)

![E7: `SOLVE`, time of the slowest set against $n$ (library arithmetic)](../../bench/plots/E7.png){width=65%}

`SOLVE` answers every input with the most efficient of its three algorithms that can decide it:

1. Karmarkar-Karp runs first, in $O(n \log n)$. If it reaches $d = 0$, or if the sum is odd, the input is decided and no exact algorithm runs.
2. Otherwise an exact algorithm runs, and of the two in range the faster one for the given $n$ and $T$: dynamic programming if $T < 64 \cdot 2^{n/2}$ and meet in the middle otherwise, which was the faster one in every cell of E5 (Section 9.5).
3. If neither is in range, the answer is UNKNOWN, with the partition of Karmarkar-Karp.

E7 shows the first and the last case and meet in the middle on whole inputs; the choice between the two exact algorithms is measured in E5. On `random` sets of $25$-digit numbers the time is that of meet in the middle, which decides every set with an even sum up to $N_{MITM} = 44$ ($2.71$ s for the slowest set at $n = 44$). From $n = 45$ on no exact algorithm is in range, and the time is that of Karmarkar-Karp ($19$ µs at $n = 45$, $0.66$ ms at $n = 1000$); of the $30$ sets with $n \ge 45$, the $11$ with an even sum get the answer UNKNOWN and the others NO by the parity. On the `small` sets (numbers up to $1000$) the time is at most $0.82$ ms: for $n \ge 20$ every set is decided by Karmarkar-Karp with $d = 0$ or by the odd sum, and for $n \le 10$ the six sets left open are decided by an exact algorithm, five by meet in the middle and one by dynamic programming.
