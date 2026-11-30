# Shared Validation for Sparse Linear Bandits with Multiple Hints

A research preprint on **exact sparse stochastic linear bandits**, **multiple initial action hints**, and **matching robustness tradeoffs**.

## Paper and source

The manuscript and its source are on the [`arxiv-draft` branch](https://github.com/elorian-ai/sparse-bandits-with-hints/tree/arxiv-draft).

- [Read the 20-page paper (PDF)](https://github.com/elorian-ai/sparse-bandits-with-hints/blob/arxiv-draft/main.pdf)
- [Download the PDF](https://raw.githubusercontent.com/elorian-ai/sparse-bandits-with-hints/arxiv-draft/main.pdf)
- [Download the clean arXiv source ZIP](https://raw.githubusercontent.com/elorian-ai/sparse-bandits-with-hints/arxiv-draft/dist/sparse-bandits-hints-arxiv-source.zip)
- [Submission metadata](https://github.com/elorian-ai/sparse-bandits-with-hints/blob/arxiv-draft/arxiv-metadata.txt)
- [Source and build instructions](https://github.com/elorian-ai/sparse-bandits-with-hints/tree/arxiv-draft#build)

## Main result

For the Euclidean unit action ball, scalar additive sub-Gaussian noise, an unknown support of size at most s, and an unknown parameter norm bounded between positive constants, the paper gives a shared-validation reduction with:

- total regret of order F, up to logarithms, for a valid fallback budget F >= sqrt(dT);
- regret against the best of M initial hints of order sqrt(MT) + dT/F, up to logarithms.

A sparse fallback gives total regret sqrt(sdT) and best-hint regret sqrt(MT) + sqrt(dT/s), up to logarithms. Two lower bounds, both using only two-sparse parameters, establish a robustness obstruction of order dT and a perfect-hint search cost of order sqrt(MT) for 2 <= M <= d.

The matching statements concern the prescribed robustness budget, 2 <= s <= d, and the nonsaturated horizon regime. The manuscript states its limitations explicitly; it does not cover approximate sparsity or claim a sharp frontier for M > d.

## Status

Working author line: **Richard Zhang**. November 30, 2026. **20 pages, 1 figure, full proofs and bibliography.**

Prepared for author review and an eventual arXiv submission. **Not submitted to arXiv.** No arXiv identifier has been assigned. Final authorship, affiliations, acknowledgments, category, and submission license remain for the author to confirm before submission.

To work on the draft locally:

```sh
git clone --branch arxiv-draft https://github.com/elorian-ai/sparse-bandits-with-hints.git
cd sparse-bandits-with-hints
make
make arxiv
```
