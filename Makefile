PDF = main.pdf

.PHONY: all clean arxiv
all: $(PDF)

$(PDF): main.tex preamble.tex references.bib $(wildcard sections/*.tex) $(wildcard appendices/*.tex) figures/rate_comparison.pdf
	latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

figures/rate_comparison.pdf: scripts/plot_rates.py
	python3 scripts/plot_rates.py

arxiv: $(PDF)
	python3 scripts/package_arxiv.py

clean:
	latexmk -c main.tex
