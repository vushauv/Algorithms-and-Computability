PARTITION PROBLEM
Splits a set of numbers into two subsets with equal sums.
Oleh Shuptar, Rafsan Rubayet, Vasili Vushau, Zuzanna Wszolek

CONTENTS

    Doc\        partition_report.pdf: the report (Stages 2 and 4: the
                algorithms, the program, the experiments and their
                results); readme.txt: this file; changes_from_stage2.pdf:
                what changed since Stage 2; contributions.pdf: who did
                what; References\: the six
                papers and books of Section 12 of the report (PDF)
    Exe\        partition.exe: the program for Windows, statically linked
                (no DLLs, no installation needed); readme.txt: this file
    Examples\   sample inputs, readme.txt (what each file shows) and
                run_examples.bat (runs Exe\partition.exe on all of them)
    Source\     the C++20 sources of the program (src\), Boost.Multiprecision
                (third_party\, header-only) and the Makefile; bench\: the
                experiments of the report: the benchmark sources, the
                measurements (bench\results\*.tsv, the machine in
                bench\results\machine.txt) and the graphs (bench\plots\*.png,
                drawn by bench\plots\plot.py)

RUN (from the console, in the folder Exe\)

    partition.exe INPUT_FILE [K] [options]

    INPUT_FILE  line 1: the number of sets; each next line: one set of
                non-negative integers of any size, separated by spaces
    K           the number of subsets: 2 (the default and the only value)

    Example:    .\partition.exe ..\Examples\10_course_example.txt 2

    All sample inputs at once: ..\Examples\run_examples.bat
    (Examples\readme.txt says what each file shows).

RESULTS

    Printed in the console and saved next to the input file, with
    _output.txt in place of .txt:
    Examples\10_course_example.txt -> Examples\10_course_example_output.txt

    For every set: its sum and numbers, the two subsets with their sums, and
    the difference of the two sums (0 for an equal split). If no equal split
    exists, the subsets are the closest split found (Karmarkar-Karp).

OPTIONS

    --algorithm A   solve (default: Karmarkar-Karp plus an exact algorithm
                    when the set allows it), bf (brute force, up to 64
                    numbers), mitm (meet in the middle), dp (dynamic
                    programming), kk (Karmarkar-Karp)
    --arithmetic X  how the program stores and adds the numbers:
                      boost   (default) library for numbers of any size
                      own     our own code for numbers of any size
                              (--base B: base of its digits, 2 to 4294967296)
                      native  the processor's 128-bit integers: fastest,
                              but numbers must be below 10^38 and the sum
                              of a set below 2^128 (else an error)
                    The results are the same; only the speed differs.
    --no-color      plain text, no colours
    --quiet, -q     print nothing besides errors and warnings (the results
                    file is still saved)
    --help          all options

EXIT CODES

    0 success, 1 invalid input file, 2 invalid command line,
    3 an algorithm could not run on some set, 4 results file not written

COMPILE (in the folder Source\)

    Needs GNU make and g++ 13 or newer (C++20); for Windows, MinGW-w64
    (x86_64-w64-mingw32-g++, the cross compiler on Linux or the native one
    on Windows, run as mingw32-make).

      make           Linux program, build/linux/partition
      make windows   static Windows executable, build/windows/partition.exe
      make clean     remove build/

    Without make (the same commands, in Source\):

      g++ -std=c++20 -O2 -Isrc -isystem third_party -DBOOST_MP_STANDALONE
          src/*.cpp src/algorithms/*.cpp -o partition
      x86_64-w64-mingw32-g++ -std=c++20 -O2 -static -s -Isrc
          -isystem third_party -DBOOST_MP_STANDALONE
          src/*.cpp src/algorithms/*.cpp -o partition.exe

EXPERIMENTS (in the folder Source\; Section 8 of the report)

      make bench           build bench/generate and bench/bench, write the
                           inputs to bench/inputs/ (fixed seed 20261204,
                           about 1.7 GB) and measure all experiments into
                           bench/results/ (about half an hour; overwrites
                           the measurements in the package)
      make bench EX=E6     one experiment only (E1, E2, E3a, E3b, E4, E5,
                           E6, E7, A1, A2, A3, A4)
      make bench-windows   static generate.exe and bench.exe; on Windows
                           run them in bench\ (generate.exe, then bench.exe)

    The graphs are drawn from bench/results/*.tsv with Python 3 (pandas,
    matplotlib; bench/plots/README.md):

      pip install -r bench/plots/requirements.txt
      python3 bench/plots/plot.py

    bench/README.md describes the benchmark rules and the committed run.
