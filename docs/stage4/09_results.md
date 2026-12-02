## 9. Results

Each subsection answers one question of Section 8.1. The plots are on logarithmic axes unless said otherwise, and a point is the slowest set of its file (Section 8.4). A dashed line labelled $c \cdot f$ is the curve $f$ of the analysis multiplied by one constant $c$, chosen to fit the data. On logarithmic axes a curve $c \cdot f(x)$ keeps the same shape for every $c$ and only moves up or down. Hence if the measured curve is parallel to it, the measured time is a constant multiple of $f$, and that is what the bound $O(f)$ of the analysis claims.

### 9.1 Brute force (E1)

![E1: brute force, time against $n$ (machine A)](../../bench/plots/E1.png){width=85%}

The time of brute force doubles with every element, as Theorem 2.5 states. On the sets of `trap` in the library arithmetic it is $0.0225$ s for $n = 20$, $0.34$ s for $n = 24$, $4.84$ s for $n = 28$ and $8.51$ s for $n = 29$. In the native arithmetic it is $0.476$ s for $n = 28$ and $8.29$ s for $n = 32$, which is a factor $2.04$ per element. The native type is about ten times faster than the library type here, because brute force does a number of additions that is proportional to $2^n$.

### 9.2 Meet in the middle (E2)

![E2: meet in the middle, time against $n$ (machine A)](../../bench/plots/E2.png){width=85%}

The time of meet in the middle grows by a factor of about $\sqrt{2}$ with every element, which is the growth of $2^{n/2}$ (Theorem 3.5; the plot shows $c \cdot n \cdot 2^{n/2}$). In the library arithmetic on `trap` it is $0.0249$ s for $n = 30$, $0.944$ s for $n = 40$, $3.99$ s for $n = 44$ and $8.69$ s for $n = 46$; in the native arithmetic it is $0.426$ s for $n = 40$ and $8.35$ s for $n = 48$. For $n = 28$ it takes $0.0137$ s in the library arithmetic, which is $350$ times less than brute force ($4.84$ s). The sets `random` and `trap` give the same curves up to the noise of the single measurements. The own arithmetic is slower than the library arithmetic by a factor of about $3.5$ for $n = 40$ ($3.34$ s).

The memory of this algorithm was not measured. By the analysis it is $2 \cdot 2^{n/2}$ numbers, which is $64 \cdot 2^{n/2}$ bytes with $32$-byte numbers: about $0.27$ GB for $n = 44$, $0.54$ GB for $n = 46$ and $2.1$ GB for $n = 50$.

### 9.3 Dynamic programming (E3)

![E3a: dynamic programming, time against $T$, $n = 100$ (machine A)](../../bench/plots/E3a.png){width=85%}

![E3b: dynamic programming, time against $n$, $T \approx 10^7$ (machine A)](../../bench/plots/E3b.png){width=85%}

By Theorem 4.3 the time is $O(n + n \cdot T/64 + T)$, so it is linear in $T$ for a fixed $n$ and linear in $n$ for a fixed $T$. Figure E3a confirms the first: with $n = 100$ the time is $0.107$ s for $T = 10^7$, $1.17$ s for $T = 10^8$ and $12.4$ s for $T = 10^9$ in the library arithmetic, a factor of $10.6$ for a factor of $10$ in $T$. Figure E3b confirms the second. The points are fitted well by $a + b \cdot n$ with $a = 22$ ms and $b = 0.54$ ms. The constant $a$ is the cost that does not depend on $n$, which is the allocation and the clearing of the tables of size $T$; $b$ is the cost of one step of the algorithm, the shift and combination of the bitset of $T + 1$ bits. On logarithmic axes this function is flat for small $n$, where $a$ dominates, and has the slope $1$ for large $n$, where $b \cdot n$ dominates; the plot has both parts. The three arithmetics have the same time, since the loop of the algorithm works on the bitset, and the numbers appear only in the shift amounts.

The work $n \cdot T$ determines the time: $10^{11}$ ($n = 100$, $T = 10^9$) takes $12.4$ s, and $3 \cdot 10^{11}$ ($n = 3 \cdot 10^4$, $T = 10^7$) takes $15.2$ s.

The memory is $4(T + 1)$ bytes for the table `first` and $T/8$ bytes for the bitset (Section 4.7). It was not measured; for $T = 3 \cdot 10^8$ it is $1.2$ GB.

### 9.4 Karmarkar-Karp: time and quality (E4, E6)

![E4: Karmarkar-Karp, time against $n$ (machine A)](../../bench/plots/E4.png){width=85%}

The time of Karmarkar-Karp grows almost linearly with $n$ (Theorem 5.4): in the library arithmetic $1.25$ ms for $n = 1000$, $0.236$ s for $n = 10^5$ and $3.66$ s for $n = 10^6$ (native: $1.99$ s, own: $6.97$ s). From $10^5$ to $10^6$ the time grows by a factor of $15.5$, whereas $n \log n$ grows by $12$; the difference may come from the memory of the computer, which we have not checked.

![E6: discrepancy of Karmarkar-Karp, and the share of balanced sets that it misses (machine A)](../../bench/plots/E6.png){width=100%}

The left plot shows the median discrepancy $d$ of $50$ random sets for each $n$. It falls very fast with $n$ (Section 5.5): with numbers of $25$ digits from $9.4 \cdot 10^{23}$ for $n = 4$ to $1.1 \cdot 10^{18}$ for $n = 100$, to $4.7 \cdot 10^{10}$ for $n = 1000$ and to $1$ for $n = 10^4$. For numbers of $3$ digits the median is $1$ or $0$ for $n \ge 20$. The value $1$ is the smallest possible discrepancy of a set with an odd sum, which is about half of the random sets, so for random sets the share of sets with $d > 0$ (about $0.5$ for large $n$) comes from the parity of the sum and says nothing about the quality of the method.

The right plot uses the sets of `yes`, which have a balanced partition by construction, so $d > 0$ means that Karmarkar-Karp has missed it. It misses the partition in $0\%$ of the sets for $n = 4$, in $36\%$ for $n = 8$, $66\%$ for $n = 10$, $76\%$ for $n = 15$ (the maximum), $50\%$ for $n = 20$ and $12\%$ for $n = 30$, and in none of the $50$ sets for every $n \ge 50$ up to $10^5$. We tested only numbers of three digits; for longer numbers we did not measure how often the balanced partition is missed. In this test the exact algorithms of Section 6 add a balanced partition only for sets of about $6$ to $30$ numbers.

### 9.5 Dynamic programming against meet in the middle (E5)

![E5: the faster exact algorithm for each $n$ and $T$ (library arithmetic, machine A)](../../bench/plots/E5.png){width=85%}

Both algorithms were run on the same sets with $n = 24, 28, \dots, 44$ and $T = 10^5, \dots, 10^9$. The time of meet in the middle depends on $n$ only ($0.2$ s for $n = 36$ and every $T$), and the time of dynamic programming depends on $T$ (at $n = 36$: $6$ ms for $T = 10^6$, $0.076$ s for $10^7$, $0.71$ s for $10^8$). In the plot, a square marks a point where dynamic programming is faster, and a circle one where meet in the middle is. The two lines are $T = \kappa \cdot 2^{n/2}$ for two values of $\kappa$.

The costs are close to $T$ and to $2^{n/2}$, so the points are separated by a line of this form. We define $\kappa$ as the number such that the two times are equal on the line. We can estimate it in two ways.

- **At the crossover.** For each $n$ we found by interpolation the target $T^*$ at which the two times are equal. It is $T^* = 101 \cdot 2^{n/2}$ for $n = 28, 32, 36$ and $40$, $105 \cdot 2^{n/2}$ for $n = 44$, and $136 \cdot 2^{n/2}$ for $n = 24$.
- **On the whole grid.** At each of the $30$ points we computed the $\kappa$ that would make the times equal there if both were proportional to their costs, and took the geometric mean (the $30$-th root of the product). It is $121$. It is higher than the value at the crossover, because dynamic programming needs less time per unit of $T$ when $T$ is small: at $n = 44$ it needs $4$ ns per unit of $T$ for $T = 10^5$ and $8.7$ ns for $T = 10^9$. The small tables may fit in the cache of the processor; we did not check it.

For the rule of the final algorithm the crossover is what matters, so we take $\kappa \approx 100$ for the library arithmetic. This is $1.6$ times the value $64$ of Proposition 4.4, which counted only the $n \cdot T/64$ operations on words and dropped the constant factors. The value $\kappa = 32$ would send the points with $32 \cdot 2^{n/2} \le T < 100 \cdot 2^{n/2}$ to meet in the middle, where dynamic programming is faster: for $n = 36$ and $T = 10^7$ it would take $0.20$ s instead of $0.076$ s. The memory estimates of the analysis point the other way: at $T = 100 \cdot 2^{n/2}$ dynamic programming needs $4T = 400 \cdot 2^{n/2}$ bytes and meet in the middle $64 \cdot 2^{n/2}$ bytes (Sections 3.6 and 4.7), six times less.

### 9.6 The three arithmetics (A1 to A4, E1 to E4)

The experiments A1 to A3 take the same sets in the three arithmetics and change the number $D$ of digits of the numbers; A2 to A4 come from machine B, A1 from machine A, so the absolute times of A1 are not comparable to those of A2 and A3.

![A1: Karmarkar-Karp, $n = 10^4$, time against the number of digits (machine A)](../../bench/plots/A1.png){width=85%}

![A2: meet in the middle, $n = 30$, time against the number of digits (machine B)](../../bench/plots/A2.png){width=85%}

![A3: brute force, $n = 20$, time against the number of digits (machine B)](../../bench/plots/A3.png){width=85%}

- **Native.** It is the fastest where it is allowed: for $D = 10$ it is $1.8$ times faster than the library type for meet in the middle ($8.1$ ms against $14.5$ ms) and $6.7$ times faster for brute force ($0.89$ ms against $6.0$ ms). The native type stops at $D = 36$ in A1, because the sum of the $10^4$ numbers exceeds $2^{128}$, and at $D = 38$ in A2 and A3, as Section 1.1 states; the program reports these sets as unsupported.
- **Library.** Its time is flat up to about $100$ digits and then grows with $D$: in A2 it is $25$ ms for $D = 100$, $65$ ms for $D = 1000$ and $263$ ms for $D = 10^4$. This is the linear growth in the number of words that Section 1.4 predicts. In A2 the time jumps from $15.5$ ms for $D = 36$ to $25.7$ ms for $D = 38$. A possible cause is that the numbers no longer fit in the fixed storage of the type, but we did not examine it.
- **Own, base $2^{32}$.** It is slower than the library type, and the gap widens with $D$: at $D = 10^4$ the factor is $3.0$ for Karmarkar-Karp (A1: $0.168$ s against $0.0569$ s), $4.6$ for meet in the middle ($1.21$ s against $0.263$ s) and $20$ for brute force ($3.76$ s against $0.189$ s). The more additions the algorithm does for each number, the more the cost of one addition matters.

![A4: time against the base of the own arithmetic, $D = 1000$ (machine B)](../../bench/plots/A4.png){width=85%}

The base of the own arithmetic is the size of one digit. A number of $D$ decimal digits has about $D \ln 10/\ln B$ digits in the base $B$, so a larger base makes shorter numbers and faster additions. In A4, meet in the middle on $n = 30$ numbers of $1000$ digits takes $2.33$ s for $B = 2$, $1.04$ s for $B = 10$, $0.463$ s for $B = 256$, $0.236$ s for $B = 65536$ and $0.136$ s for $B = 2^{32}$, the largest base allowed. The library type needs $0.044$ s. Karmarkar-Karp on $10^4$ numbers of the same length takes $0.233$ s for $B = 2$ and $0.020$ s for $B = 2^{32}$ (library: $0.012$ s). With numbers of $25$ digits the base matters less ($0.121$ s against $0.024$ s for meet in the middle).

### 9.7 The final algorithm (E7)

![E7: `SOLVE`, time against $n$ (library arithmetic, machine B)](../../bench/plots/E7.png){width=85%}

`SOLVE` runs Karmarkar-Karp and, if it does not decide the set, one exact algorithm. On random sets of $25$-digit numbers (library arithmetic) the exact algorithm is meet in the middle for $n \le 44$ and takes at most $2.71$ s ($n = 44$, in the slowest set); from $n = 45$ on, every set with an even sum has the answer UNKNOWN, since dynamic programming is out of range for such numbers, and the time is that of Karmarkar-Karp: $20$ µs for $n = 45$ and $0.67$ ms for $n = 1000$. The sets with an odd sum are answered NO at once. For sets with numbers up to $1000$, Karmarkar-Karp itself finds the balanced partition in every set with an even sum and $n \ge 30$, so no exact algorithm is needed, and the time is below $0.8$ ms up to $n = 1000$. The exact algorithms decided only the small sets: for $n = 20$ dynamic programming was chosen in $15$ of $60$ runs and the others were decided by Karmarkar-Karp or by the parity.
