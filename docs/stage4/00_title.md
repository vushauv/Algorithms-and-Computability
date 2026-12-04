# The Partition Problem: Algorithms, Program and Experiments

## Abstract

Given a multiset $M$ of non-negative integers, the partition problem asks to split it into two non-empty parts with equal sums or to establish that no such split exists. The problem is NP-complete, but only in the weak sense. We describe and analyse four algorithms. Three are exact: brute force, in time $\Theta(2^n)$; meet in the middle, in time $O(n \cdot 2^{n/2})$; and dynamic programming, in pseudo-polynomial time $O(n \cdot \Sigma(M))$. The fourth, the Karmarkar-Karp differencing method, is an approximation in time $O(n \log n)$. The final algorithm always runs the approximation and, when the input allows it, one exact algorithm chosen by the size and the magnitude of the input.

The algorithms are implemented in C++20 for numbers of any size, and the measured running times agree with the analysis. Dynamic programming and meet in the middle take equal times when the target sum $T$ is about $\kappa \cdot 2^{n/2}$ with $\kappa$ between $70$ and $200$, depending on $T$; the analysis gives $\kappa = 64$. On sets of three-digit numbers with a balanced partition, Karmarkar-Karp missed it in up to 76% of the sets for $n$ around 15 and in none of those sampled for $n \ge 50$.
