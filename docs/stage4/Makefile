# Builds the combined report. Run from this directory: make, make clean.
# Requires pandoc and XeLaTeX (see ../stage2/Makefile). Uses the preamble and
# the filter of the Stage 2 report, and tex/figures.tex, which sets a figure
# where it stands in the text. The figures are read from ../../bench/plots/.

SECTIONS := 00_title.md 01_1_introduction.md 01_2_definitions.md 01_3_hardness.md \
	01_4_model.md 02_brute_force.md 03_meet_in_the_middle.md \
	04_dynamic_programming.md 05_karmarkar_karp.md 06_final_algorithm.md \
	07_program.md 08_method.md 09_results.md 10_parameters.md \
	11_conclusions.md 12_references.md
TEX := ../stage2/tex
PANDOC_FLAGS := --from markdown-yaml_metadata_block-simple_tables-multiline_tables --shift-heading-level-by=-1 \
	--toc --toc-depth=2 \
	--lua-filter=$(TEX)/filters.lua --include-in-header=$(TEX)/preamble.tex \
	--include-in-header=tex/figures.tex \
	--pdf-engine=xelatex --metadata=date:"December 4, 2026" \
	--metadata=author:"Oleh Shuptar" --metadata=author:"Rafsan Rubayet" \
	--metadata=author:"Vasili Vushau" --metadata=author:"Zuzanna Wszołek"

EXTRA := extra/changes_from_stage2.pdf extra/contributions.pdf

all: partition_report.pdf $(EXTRA)

# One Markdown file with the whole report, in reading order.
partition_report.md: $(SECTIONS)
	for f in $(SECTIONS); do cat $$f; echo; done > $@

partition_report.tex: partition_report.md $(TEX)/preamble.tex $(TEX)/filters.lua tex/figures.tex
	pandoc $(PANDOC_FLAGS) --standalone -o $@ $<

partition_report.pdf: partition_report.md $(TEX)/preamble.tex $(TEX)/filters.lua tex/figures.tex
	pandoc $(PANDOC_FLAGS) -o $@ $<

# The two short documents that go with the report in the folder Doc of the
# final package, in the same style, without a table of contents.
extra/%.pdf: extra/%.md $(TEX)/preamble.tex $(TEX)/filters.lua
	pandoc $(filter-out --toc --toc-depth=2,$(PANDOC_FLAGS)) -o $@ $<

clean:
	rm -f partition_report.md partition_report.tex partition_report.pdf $(EXTRA)

.PHONY: all clean
