# Shared Validation for Sparse Linear Bandits with Multiple Hints

Research manuscript by **Richard Zhang**. This is a working preprint prepared for author review and an eventual arXiv submission. It has **not** been submitted to arXiv, and there is no arXiv identifier yet.

## Read the paper

- [Compiled manuscript](main.pdf)
- [Clean arXiv source ZIP](dist/sparse-bandits-hints-arxiv-source.zip)
- [Submission metadata](arxiv-metadata.txt)
- [Main LaTeX source](main.tex)

The manuscript is on the [`arxiv-draft` branch](https://github.com/elorian-ai/sparse-bandits-with-hints/tree/arxiv-draft).

## Scope and result

The paper studies the Euclidean unit action ball, scalar additive sub-Gaussian noise, an unknown parameter with **at most s nonzero coordinates**, and **M initial action hints**. The support and actual parameter norm are unknown; the norm lies between fixed positive constants.

Given a valid fallback regret budget F >= sqrt(dT), shared validation provides total regret of order F up to logarithms and regret against the best hint of order

    sqrt(MT) + dT/F

up to logarithms. A sparse fallback yields robustness sqrt(sdT) and hinted overhead

    sqrt(MT) + sqrt(dT/s).

The paper supplies full proofs of the paired-measurement identities, common-sketch confidence, adaptive hint selection, safe switching, and two lower bounds. Both lower constructions use only two-sparse parameters and allow the learner to query the entire action ball.

The matching polynomial dependence is established at the prescribed robustness budget for 2 <= s <= d and 1 <= M <= d in the nonsaturated regime. The paper does not claim a sharp frontier for M > d, the one-sparse fixed-signal class, or known exact parameter norm. It does not treat approximate sparsity. The figure illustrates analytical rate scalings, not experimental performance.

## Build

Use a standard TeX Live installation with pdfLaTeX, BibTeX, latexmk, and common LaTeX packages:

```sh
make
make arxiv
```

The figure PDF is included. To regenerate it, install NumPy and Matplotlib and run:

```sh
python3 scripts/plot_rates.py
```

Alternatively, compile manually:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
python3 scripts/package_arxiv.py
```

The source ZIP includes the matching `main.bbl`, the bibliography, required section files, and the figure. It excludes build logs, auxiliary files, and the compiled manuscript PDF.

## Before submitting

Confirm the final author list and preferred author spelling, any affiliations and acknowledgments, the arXiv category, and the submission license. The draft author line uses the account name Richard Zhang; no affiliation or coauthor has been invented. The paper gives derived results and a checked literature comparison, not a claim that a complete priority search or external peer review has occurred.

Official preparation instructions: [TeX submission](https://info.arxiv.org/help/submit_tex.html) and [TeX Live versions](https://info.arxiv.org/help/faq/texlive.html).
