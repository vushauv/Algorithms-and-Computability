## 9. Results

The axes are logarithmic unless a graph says otherwise, so a curve parallel to its dashed line $c \cdot f$ (Section 8.3) has the growth $f$ of the analysis. Times are those of the library arithmetic unless another one is named.

### 9.1 Brute force (E1)

![E1: brute force, time against $n$ (`trap`, $D = 25$)](../../bench/plots/E1.png){width=65%}

| | native | library | own |
| --- | --- | --- | --- |
| $n = 20$ | $0.53$ ms | $5.4$ ms | $6.1$ ms |
| $n = 28$ | $0.137$ s | $1.28$ s | $1.53$ s |
| last $n$ within the limit | $32$ ($2.13$ s) | $28$ | $28$ |
| time$/2^n$ for $n \ge 10$ | $0.49$ to $0.51$ ns | $4.7$ to $5.3$ ns | $5.7$ to $6.0$ ns |

The time doubles with every element (on average by a factor of $1.98$ to $2.00$ per element from $n = 20$ on, in the three arithmetics), as Theorem 2.5 states. The two long arithmetics are $9$ to $12$ times slower than the native one, because the loop is one addition or subtraction and one comparison of numbers for each mask. At $n = 28$ brute force takes about a second and is $340$ times slower than meet in the middle ($1.28$ s against $3.7$ ms), so it serves only as the baseline.

### 9.2 Meet in the middle (E2)

![E2: meet in the middle, time against $n$ (`trap`, $D = 25$)](../../bench/plots/E2.png){width=65%}

| | native | library | own |
| --- | --- | --- | --- |
| $n = 30$ | $3.9$ ms | $7.9$ ms | $13.4$ ms |
| $n = 40$ | $0.165$ s | $0.340$ s | $0.756$ s |
| $n = 44$ | $0.72$ s | $1.47$ s | skipped (over the limit at $n = 43$) |
| last $n$ within the limit | $47$ ($2.31$ s) | $45$ ($2.26$ s) | $42$ ($1.86$ s) |
| time$/(n \cdot 2^{n/2})$ for $25 \le n \le 36$ | $3.9$ to $4.2$ ns | $7.7$ to $9.1$ ns | $13.6$ to $15.4$ ns |

The time follows $n \cdot 2^{n/2}$ (Theorem 3.5): from $n = 30$ to $n = 44$ it grows by a factor of $1.45$ per element, which is $\sqrt{2}$ times the growth of the factor $n$. For $n \ge 25$ the library arithmetic is $2.0$ to $2.2$ times slower than the native one. The own arithmetic is $1.7$ to $1.9$ times slower than the library one up to $n = 36$ and $2.7$ times at $n = 42$; we did not examine this rise. By the analysis the memory is $64 \cdot 2^{n/2}$ bytes with $32$-byte numbers: $0.27$ GB for $n = 44$ and $2.1$ GB for $n = 50$.

**An artefact of the measurement.** The native curve jumps by a factor of $3.7$ between $n = 20$ and $n = 21$, where the bound grows by $1.48$. This is the warm call of Section 8.5: up to $n = 20$ the lists of sums have at most $1024$ numbers, and the processor learns the comparisons of a sort repeated on the same short list (in a separate test, sorting the same $1024$ native numbers again and again is $4.4$ times faster than sorting new numbers every time). The native points below $n \approx 25$ are thus up to about $3.5$ times too low, and the ratios between the arithmetics are quoted for $n \ge 25$.

### 9.3 Dynamic programming (E3)

![E3a: dynamic programming, time against $T$ (`target`, $n = 100$)](../../bench/plots/E3a.png){width=65%}

![E3b: dynamic programming, time against $n$ (`target`, $T \approx 10^7$)](../../bench/plots/E3b.png){width=65%}

| $T$ | $10^5$ | $10^6$ | $3.2 \cdot 10^6$ | $10^7$ | $10^8$ | $3.2 \cdot 10^8$ |
| --- | --- | --- | --- | --- | --- | --- |
| time | $0.21$ ms | $2.4$ ms | $7.9$ ms | $40$ ms | $0.46$ s | $1.39$ s |
| time$/T$ | $2.1$ ns | $2.4$ ns | $2.7$ ns | $4.0$ ns | $4.6$ ns | $4.6$ ns |

The columns are the nominal targets; time$/T$ uses the median real target of the sets, which is $3.0 \cdot 10^8$ in the last column.

- *Linear in $T$, with two constants.* In E3a time$/T$ is $1.9$ to $2.7$ ns for $10^4 \le T \le 3.2 \cdot 10^6$ and $4.0$ to $4.6$ ns for $T \ge 10^7$. The time is thus linear in $T$ on each side, as Theorem 4.3 states, with a constant about twice as large on the right.
- *A step at $T = 2^{23} \approx 8.4 \cdot 10^6$.* Sets with the same $n$ and a target just above $2^{23}$ take $10$ to $18$ ms longer than sets just below it, far more than the difference of the targets explains (at $n = 50$ in E3b, $17.7$ ms for $T = 8.38 \cdot 10^6$ and $35.9$ ms for $T = 10.7 \cdot 10^6$). At $T = 2^{23}$ the table `first` of $4(T + 1)$ bytes reaches $32$ MiB.
- *Linear in $n$.* In E3b the points with $n \ge 20$ lie within $9\%$ of $a + b \cdot n$ with $a = 19$ ms, the allocation and the clearing of the tables, and $b = 0.17$ ms; $n = 10^4$ takes $1.70$ s. The points at $n = 5$ and $n = 10$ lie below the line by a factor of more than $2$, because each is the median of two sets, one on each side of the step.
- *The arithmetic does not matter.* The three curves coincide within $11\%$ from $T = 10^5$ on, because the numbers are converted to machine words once and the loop works on the bitset.

**Explanation of the step (inferred, not verified).** The memory allocator of the system keeps a freed block of up to $32$ MiB for the next request, and obtains a larger block from the operating system at every call, as new pages that are cleared when first written. The repeated calls thus reuse the tables below $2^{23}$ and pay for new pages above it, in proportion to $T$; hence the larger constant in E3a. The slow rise of time$/T$ below the step occurs where the tables outgrow the caches.

**Implication.** The time of dynamic programming is $a(T) + b \cdot n \cdot T$ with a term $a(T)$ that is proportional to $T$ and is not small: at $T \approx 10^7$ it equals about $110$ steps of the algorithm. The estimated memory, $4(T + 1)$ bytes for `first` and $T/8$ bytes for the bitset (Section 4.7), is $1.2$ GB at $T = 3 \cdot 10^8$.

### 9.4 Karmarkar-Karp: time and quality (E4, E6)

![E4: Karmarkar-Karp, time against $n$ (`random`, $D = 25$; on battery)](../../bench/plots/E4.png){width=65%}

| $n$ | $100$ | $1000$ | $10^4$ | $10^5$ | $3 \cdot 10^5$ |
| --- | --- | --- | --- | --- | --- |
| native | $15$ µs | $0.33$ ms | $4.3$ ms | $62$ ms | $0.29$ s |
| library | $39$ µs | $0.63$ ms | $8.1$ ms | $0.112$ s | over the limit |
| own | $38$ µs | $0.52$ ms | $7.7$ ms | $0.151$ s | over the limit |

The time follows $n \log n$ (Theorem 5.4): in the library arithmetic time$/(n \ln n)$ stays between $85$ and $93$ ns from $n = 50$ to $n = 3 \cdot 10^4$. It rises at the largest sizes (to $97$ ns at $n = 10^5$; in the native arithmetic from $48$ ns at $3 \cdot 10^4$ to $77$ ns at $3 \cdot 10^5$), probably because the heap no longer fits in the caches; we did not measure this. The native arithmetic is $1.8$ to $1.9$ times faster than the library one from $n = 1000$ on, and the own arithmetic is within about $20\%$ of the library one up to $n = 3 \cdot 10^4$. The approximation is cheap enough to be run on every input, as the final algorithm does.

![E6: mean discrepancy of Karmarkar-Karp, and the share of balanced sets that it misses](../../bench/plots/E6.png){width=100%}

The table gives the mean of $d$ over the `random` sets, and the share of the `yes` sets with $d > 0$.

| $n$ | $4$ | $10$ | $30$ | $100$ | $1000$ | $10^4$ | $10^5$ |
| ------ | --- | --- | --- | --- | --- | --- | --- |
| $d$, $D = 25$ | $1.4 \cdot 10^{24}$ | $2.6 \cdot 10^{23}$ | $2.3 \cdot 10^{21}$ | $2.6 \cdot 10^{18}$ | $8.2 \cdot 10^{10}$ | $1.8$ | $0.46$ |
| $d$, $D = 10$ | $1.6 \cdot 10^{9}$ | $2.2 \cdot 10^{8}$ | $1.8 \cdot 10^{6}$ | $2.6 \cdot 10^{3}$ | $0.46$ | $0.48$ | $0.46$ |
| $d$, $D = 3$ | $138$ | $24$ | $0.56$ | $0.42$ | $0.48$ | $0.54$ | $0.52$ |
| missed, $D = 3$ | $0$ | $0.66$ | $0.12$ | $0$ | $0$ | $0$ | $0$ |

The discrepancy falls faster than any power of $n$: for $D = 25$ the mean is $10^{25} \cdot n^{-\alpha \ln n}$ with $\alpha$ between $0.64$ and $0.78$ for $6 \le n \le 1000$, the form $n^{-\Theta(\log n)}$ of Section 5.5. It falls to its floor, where $d$ is $0$ for an even sum and $1$ for an odd one and the mean is about $0.5$ (between $0.36$ and $0.54$); the floor is reached at $n = 50$ for $D = 3$, at $n = 1000$ for $D = 10$ and at $n = 10^5$ for $D = 25$. On the `yes` sets the method misses the balanced partition in $16\%$ of the sets at $n = 6$, in $76\%$ at $n = 15$ (the maximum), and in none of the $50$ sets at $n = 4$ and from $n = 50$ on.

**Implication.** With numbers of three digits the exact algorithms add something to the approximation only for about $6 \le n \le 30$. The misses were measured for $D = 3$ only; for longer numbers the floor is reached later, so the exact algorithms presumably matter up to a larger $n$.

### 9.5 Dynamic programming against meet in the middle (E5)

![E5: the faster exact algorithm for each $n$ and $T$ (`target`, library arithmetic)](../../bench/plots/E5.png){width=65%}

A square is a cell of the grid where dynamic programming is faster, a circle one where meet in the middle is; the cell $n = 44$, $T = 10^8$ went over the limit. Since the two costs grow like $T$ and like $2^{n/2}$, the cells are separated by a line $T = \kappa \cdot 2^{n/2}$ (Section 6.1). For each cell let $\kappa^* = (T / 2^{n/2}) \cdot t_{MITM} / t_{DP}$ be the value of $\kappa$ that would make the two times $t_{DP}$ and $t_{MITM}$ equal there. $T$ is here the median real target of the sets of the cell, which differs from the nominal one by up to $12\%$ (Section 8.1). The table gives the ranges over $n = 24, \dots, 44$.

| $T$ | $10^5$ | $10^6$ | $10^7$ | $10^8$ |
| --- | --- | --- | --- | --- |
| $t_{DP}/T$ | $1.1$ to $1.3$ ns | $1.4$ to $1.7$ ns | $2.5$ to $3.3$ ns | $2.3$ to $3.7$ ns |
| $\kappa^*$ | $168$ to $203$ | $139$ to $180$ | $77$ to $99$ | $71$ to $84$ |

- *The factor is not one constant.* $\kappa^*$ falls as $T$ grows, because the cost of dynamic programming per unit of $T$ grows two to three times over this range (it is lower than in Section 9.3, where $n = 100$), while the time of meet in the middle depends on $n$ almost alone. The solid line of the graph, $\kappa = 121$, is the geometric mean of $\kappa^*$ over the $23$ cells. In the five cells where the two times differ by less than a factor of $3$, $\kappa^*$ is $139$ and $149$ ($T = 10^6$) and $80$, $86$ and $83$ ($T \ge 10^7$), with the geometric mean $103$.
- *What the grid decides.* Every $\kappa$ from $59$ to $87$ chooses the faster algorithm in all $23$ cells, and every $\kappa$ up to $153$ in all but the cell $n = 40$, $T = 10^8$, where the two times are equal within $5\%$ ($0.34$ s and $0.32$ s). The grid is too coarse to narrow the interval further.
- *The dashed line, $\kappa = 32$,* is the value the program uses (Section 10). It sends two cells to meet in the middle where dynamic programming is faster: $n = 28$, $T = 10^6$ ($3.5$ ms against $1.4$ ms, a factor of $2.6$) and $n = 36$, $T = 10^7$ ($70$ ms against $31$ ms, a factor of $2.3$).

**Implication.** The estimate $\kappa = 64$ of Proposition 4.4 lies in the interval that the measurements support, and $\kappa = 32$ lies below it. The estimated memory points the other way: at $T = 100 \cdot 2^{n/2}$ dynamic programming needs $4T = 400 \cdot 2^{n/2}$ bytes and meet in the middle $64 \cdot 2^{n/2}$ bytes (Sections 3.6 and 4.7).

### 9.6 The three arithmetics (A1 to A4)

A1 to A3 vary the length of the numbers for sets of a fixed size. All four experiments ran on battery (Section 8.5), so their times are not compared with those of Sections 9.1 and 9.2.

![A1: Karmarkar-Karp, $n = 10^4$, time against the number of digits (`random`; on battery)](../../bench/plots/A1.png){width=60%}

![A2: meet in the middle, $n = 30$, time against the number of digits (`trap`; on battery)](../../bench/plots/A2.png){width=60%}

![A3: brute force, $n = 20$, time against the number of digits (`trap`; on battery)](../../bench/plots/A3.png){width=60%}

The columns are the numbers of digits in A1; in A2 and A3 the numbers have one digit more. An empty cell is beyond the range of the native arithmetic.

| Digits | $25$ | $100$ | $1000$ | $3000$ | $10^4$ |
| --- | --- | --- | --- | --- | --- |
| A1, native | $4.4$ ms | | | | |
| A1, library | $8.1$ ms | $8.7$ ms | $11.5$ ms | $20.9$ ms | over the limit |
| A1, own | $7.7$ ms | $9.3$ ms | $19.2$ ms | $41.0$ ms | over the limit |
| A2, native | $7.0$ ms | | | | |
| A2, library | $14.7$ ms | $20.8$ ms | $42.3$ ms | $92.5$ ms | $0.243$ s |
| A2, own | $23.4$ ms | $33.1$ ms | $0.141$ s | $0.399$ s | $1.28$ s |
| A3, native | $0.90$ ms | | | | |
| A3, library | $8.7$ ms | $8.7$ ms | $23.1$ ms | $56.9$ ms | $0.188$ s |
| A3, own | $10.4$ ms | $38.4$ ms | $0.394$ s | $1.18$ s | over the limit |

- *Length of the numbers.* The time of the library arithmetic is nearly flat up to about $100$ digits and then grows, the faster the more of the work is arithmetic: from $300$ to $3000$ digits by a factor of $2.2$ for Karmarkar-Karp, $3.8$ for meet in the middle and $5.1$ for brute force. This is the factor of at most $L$ of Section 1.4.
- *Steps of the library arithmetic.* The time rises where a number no longer fits in one machine word (in A3 from $5.8$ ms for numbers of up to $11$ digits to $8.9$ ms at $20$ digits) and in $128$ bits (in A2 from $14.6$ ms at $37$ digits to $23.3$ ms at $39$ digits). We did not examine the cause.
- *Native.* It is faster than the library arithmetic by a factor of $1.8$ to $2.0$ for Karmarkar-Karp, $2.0$ to $2.5$ for meet in the middle, and $6.5$ to $10$ for brute force. Its curve ends at $30$ digits in A1, since the sum of $10^4$ numbers of $36$ digits exceeds $2^{128}$, and at $37$ digits in A2 and A3.
- *Own, base $2^{32}$.* It is within $10\%$ of the library arithmetic for Karmarkar-Karp between $10$ and $100$ digits and falls behind as the numbers grow: at $3000$ digits by a factor of $2.0$ for Karmarkar-Karp, $4.3$ for meet in the middle and $21$ for brute force.
- *Very short numbers.* With numbers of two digits meet in the middle is $1.3$ to $1.9$ times faster than with six digits, since the lists then hold few distinct sums.
- *Missing points.* The files with $D = 10^4$ went over the limit in A1 (library and own) and in A3 (own); in A1 because of the checks of the measuring program, which the limit also covers, and not of the algorithm, which needs $21$ and $41$ ms at $3000$ digits.

![A4: time against the base of the own arithmetic (on battery)](../../bench/plots/A4.png){width=100%}

Times in milliseconds; an empty cell was not measured.

| Base of own | Karmarkar-Karp, $25$ digits | Karmarkar-Karp, $1000$ digits | meet in the middle, $26$ digits | meet in the middle, $1001$ digits |
| --- | --- | --- | --- | --- |
| $2$ | $17.3$ | | $118$ | |
| $10$ | $12.3$ | | $61$ | |
| $16$ | $12.5$ | $92$ | $58$ | $948$ |
| $256$ | $9.8$ | $52$ | $36$ | $488$ |
| $65536$ | $8.3$ | $29$ | $28$ | $250$ |
| $2^{32}$ | $7.7$ | $19$ | $23$ | $141$ |
| library | $8.0$ | $11$ | $14$ | $42$ |
| native | $4.3$ | | $6.7$ | |

The time falls as the base grows, since a number has fewer digits in a larger base: from the base $16$ to $2^{32}$ by a factor of $4.8$ for Karmarkar-Karp and $6.7$ for meet in the middle on numbers of about $1000$ digits, while the number of digits falls by a factor of $8$. With the base $2^{32}$ the own arithmetic equals the library one for Karmarkar-Karp on numbers of $25$ digits and is $1.7$ and $3.4$ times slower for meet in the middle at $26$ and $1001$ digits. The numbers of about $1000$ digits have no points at the bases $2$, $3$ and $10$, whose files went over the limit or were then skipped.

**Implication.** The native arithmetic is the fastest where its range suffices, by a factor that grows with the share of arithmetic in the algorithm; beyond its range the library arithmetic is the choice at every length, and the own arithmetic is competitive only with the largest base and short numbers.

### 9.7 The final algorithm (E7)

![E7: `SOLVE`, time of the slowest set against $n$ (library arithmetic)](../../bench/plots/E7.png){width=65%}

`SOLVE` ran with the parameters of the program (Section 10). On `random` sets of $25$-digit numbers the time is that of meet in the middle, which decides every set with an even sum up to $N_{MITM} = 44$ ($1.52$ s for the slowest set at $n = 44$). From $n = 45$ on no exact algorithm is in range, and the time is that of Karmarkar-Karp ($11$ µs at $n = 45$, $0.38$ ms at $n = 1000$); of the $30$ sets with $n \ge 45$, the $11$ with an even sum get the answer UNKNOWN and the others NO by the parity. On the `small` sets (numbers up to $1000$) the time is at most $0.39$ ms: for $n \ge 20$ every set is decided by Karmarkar-Karp with $d = 0$ or by the odd sum, and for $n \le 10$ the rule chooses meet in the middle. Dynamic programming was not run on any of the $130$ sets of this experiment; the branch of `SOLVE` that uses it is measured in E3 and E5.
