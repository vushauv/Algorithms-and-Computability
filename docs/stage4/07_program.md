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

### 7.2 Input and output

The input is a text file. Line 1 holds the number $N$ of sets; each of the next $N$ lines holds one set, that is, non-negative integers separated by spaces. The reader also accepts several spaces or tabs between the numbers and at the ends of a line. A set needs at least two numbers, and there is no limit on $N$, on $n$ or on the size of a number, except for the native type (Section 1.1). A malformed file gives an error message that names the line, and the exit code 1.

For every set the program prints its sum and numbers, the answer (YES, NO or UNKNOWN) with the reason, the partition of Karmarkar-Karp with the difference $d$ of its two sums, and a balanced partition if an exact algorithm found one. The result is also saved next to the input, as `FILE_output.txt`, in the format prescribed for the course: the line `N 2`, then for every set a line with its sum and numbers, the two subsets, each as a line with its sum and its numbers (numbers in non-increasing order, the lines in lexicographically non-increasing order of the numbers), and the difference of the sums; the subsets are the balanced partition if one was found and otherwise that of Karmarkar-Karp. Colours are used on a terminal and are switched off by `--no-color`, by the variable `NO_COLOR` and when the output is not a terminal; the text is the same in both modes.

### 7.3 Building and running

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

### 7.4 Testing

The tests compare each exact algorithm with brute force on random small sets with duplicates and zeros, check that Karmarkar-Karp returns a valid partition whose sums differ by $d$, run every algorithm in every arithmetic and compare the results, rebuild the example of the results file byte for byte, and check the exit codes and the equality of the coloured and plain output. Sample inputs for YES and NO instances, zeros, duplicates, large values and each kind of input error are in the folder `Examples` of the package.
