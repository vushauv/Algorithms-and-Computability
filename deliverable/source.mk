# Partition problem: build of the program from these sources.
#
#   make           the program, build/linux/partition
#   make windows   static Windows executable, build/windows/partition.exe
#   make clean     remove build/
#
# The benchmarks of the report (Section 8), when bench/ is next to src/
# (bench/README.md; a full run takes about half an hour and overwrites
# bench/results/):
#   make bench-build   build/linux/generate and build/linux/bench
#   make bench         build them, then generate the inputs in bench/inputs/
#                      and measure; EX=E6 runs one experiment only
#   make bench-windows static build/windows/generate.exe and bench.exe; run
#                      them in bench/ on Windows (generate.exe, then bench.exe)
#
# Without make (the same commands):
#   g++ -std=c++20 -O2 -Isrc -isystem third_party -DBOOST_MP_STANDALONE \
#       src/*.cpp src/algorithms/*.cpp -o partition
#   x86_64-w64-mingw32-g++ -std=c++20 -O2 -static -s -Isrc -isystem third_party \
#       -DBOOST_MP_STANDALONE src/*.cpp src/algorithms/*.cpp -o partition.exe

CXX      = g++
MINGW    = x86_64-w64-mingw32-g++
CXXFLAGS = -std=c++20 -O2 -Wall -Wextra -Wpedantic
# Boost.Multiprecision (header-only, third_party/README.md); -isystem keeps
# the warnings to our own code.
INCLUDES = -Isrc -isystem third_party -DBOOST_MP_STANDALONE

BUILD    = build/linux
PROGRAM  = $(BUILD)/partition
WINDOWS  = build/windows/partition.exe

SRC      = $(wildcard src/*.cpp src/algorithms/*.cpp)
OBJ      = $(SRC:%.cpp=$(BUILD)/%.o)
LIB_SRC  = $(filter-out src/main.cpp,$(SRC))
# The flags as bench writes them into its results: commas for the spaces.
empty :=
space := $(empty) $(empty)
comma := ,
BENCH_FLAGS = $(subst $(space),$(comma),$(CXXFLAGS))

.PHONY: all windows bench-build bench bench-windows clean

all: $(PROGRAM)

$(PROGRAM): $(OBJ)
	$(CXX) $(CXXFLAGS) $^ -o $@

# One compiler call from the sources; -static so that no DLL beyond the
# system ones (KERNEL32, msvcrt) is needed, -s drops the symbols.
windows:
	mkdir -p build/windows
	$(MINGW) $(CXXFLAGS) -static -s $(INCLUDES) $(SRC) -o $(WINDOWS)

# The benchmarks: the library sources without main.cpp, plus bench/.
bench-build:
	mkdir -p $(BUILD)
	$(CXX) $(CXXFLAGS) $(INCLUDES) bench/generate.cpp -o $(BUILD)/generate
	$(CXX) $(CXXFLAGS) $(INCLUDES) -DBENCH_FLAGS=\"$(BENCH_FLAGS)\" \
	    bench/bench.cpp $(LIB_SRC) -o $(BUILD)/bench

bench: bench-build
	cd bench && ../$(BUILD)/generate $(EX) && ../$(BUILD)/bench $(EX)

bench-windows:
	mkdir -p build/windows
	$(MINGW) $(CXXFLAGS) -static -s $(INCLUDES) bench/generate.cpp -o build/windows/generate.exe
	$(MINGW) $(CXXFLAGS) -static -s $(INCLUDES) bench/bench.cpp $(LIB_SRC) -o build/windows/bench.exe

# -MMD -MP: dependency files, so that a changed header rebuilds its users.
$(BUILD)/%.o: %.cpp
	@mkdir -p $(dir $@)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -MMD -MP -c $< -o $@

clean:
	rm -rf build

-include $(OBJ:.o=.d)
