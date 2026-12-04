## 7. The program

Sections 2 to 6 specify the algorithms; this section describes the program that implements them. It is written in C++20, builds with `make` on Linux, and as a static executable for Windows that needs no installation.

### 7.1 Structure

The algorithms are separate modules that take the multiset as a read-only array of numbers and never print, so that the tests and the experiments can run any of them on the same input.

| Module | Content | Section |
| --- | --- | --- |
| numbers | the three types of numbers (Section 1.4), decimal reading and printing, addition with overflow check, parity, halving | 1.4 |
| input | reads a file of sets, checks its syntax with line numbers in the error messages | 1.1 |
| shared checks | $S$, parity, $S = 0$, the target $T = S/2$, a balanced partition from an index set | 1.2 |
| brute force, meet in the middle, dynamic programming | the exact algorithms; each returns a balanced partition or NO | 2, 3, 4 |
| Karmarkar-Karp | returns a partition and its discrepancy $d$ | 5 |
| `SOLVE` | the final algorithm | 6 |
| output, results file | coloured or plain console text; the results file in the format of the course | |

Every module that handles numbers is a template over the type of the numbers, so each algorithm is written once and instantiated for the three types of Section 1.4. Brute force is used only as the reference of the tests and as the baseline of the experiments; `SOLVE` never calls it.

### 7.2 Building and running

```
make                 # Linux program: build/linux/partition
make windows         # static Windows executable (MinGW-w64), needs no DLLs
make test            # unit and command-line tests
```

Without `make`, from the root of the sources:

```
g++ -std=c++20 -O2 -Isrc -isystem third_party -DBOOST_MP_STANDALONE \
    src/*.cpp src/algorithms/*.cpp -o partition
```

The program is run as

```
partition [options] FILE [K]
```

where $K$ is the number of subsets and can only be 2. The options are:

| Option | Meaning |
| --- | --- |
| `--algorithm A`, with `A` one of `solve`, `bf`, `mitm`, `dp`, `kk` | run the final algorithm (the default) or one algorithm alone |
| `--arithmetic X`, with `X` one of `boost`, `own`, `native`; `--base B` | the type of the numbers (Section 1.4); the base of `own`, $2 \le B \le 2^{32}$ |
| `--n-mitm N`, `--t-dp T`, `--w-dp W` | the parameters $N_{MITM}$, $T_{DP}$ and $W_{DP}$ of Section 1.4 |
| `--no-color`, `--quiet` | plain text; nothing on the console except errors |

The defaults are those of the column Program in Section 10.1; $\kappa$ is fixed in the program and has no option. Hard limits: brute force accepts at most $64$ numbers, `--n-mitm` is at most $64$ and `--t-dp` at most $2^{63} - 1$.

The exit codes are 0 for success, 1 for an invalid input file, 2 for an invalid command line, 3 if an algorithm could not run on some set (brute force on more than $64$ numbers, or a table that does not fit in the memory), and 4 if the results file could not be written. Meet in the middle and dynamic programming refuse a table that does not fit in the physical memory (on Linux). With `--algorithm mitm` or `dp`, a set outside the ranges is skipped with a warning; its line in the results file then holds the partition of Karmarkar-Karp.
