# Shared Validation for Sparse Linear Bandits with Multiple Hints

A research preprint on **exact sparse stochastic linear bandits**, **multiple initial action hints**, and **matching robustness tradeoffs**.

## Paper and source

The manuscript and its source are on the [`arxiv-draft` branch](https://github.com/elorian-ai/sparse-bandits-with-hints/tree/arxiv-draft).

- [Read the 24-page paper (PDF)](https://github.com/elorian-ai/sparse-bandits-with-hints/blob/arxiv-draft/main.pdf)
- [Download the PDF](https://raw.githubusercontent.com/elorian-ai/sparse-bandits-with-hints/arxiv-draft/main.pdf)
- [Download the clean arXiv source ZIP](https://raw.githubusercontent.com/elorian-ai/sparse-bandits-with-hints/arxiv-draft/dist/sparse-bandits-hints-arxiv-source.zip)
- [Submission metadata](https://github.com/elorian-ai/sparse-bandits-with-hints/blob/arxiv-draft/arxiv-metadata.txt)
- [Source and build instructions](https://github.com/elorian-ai/sparse-bandits-with-hints/tree/arxiv-draft#build)

## Motivation and main result

The motivating application is hyperparameter optimization from several promising configurations when only a few coordinates influence performance. The paper models this with an unknown sparse reward-sensitivity vector; the supplied configurations themselves may be dense.

For the Euclidean unit action ball, scalar additive sub-Gaussian noise, and an unknown parameter norm bounded between positive constants, choose one robustness multiplier **rho**, with 1 <= rho <= sqrt(d/s). Up to logarithmic factors, the guarantees are:

- **Worst-case regret:** rho * sqrt(sdT).
- **Regret to the best of M hints:** sqrt(MT) + sqrt(dT/s) / rho.

At rho = 1 the standard sparse robustness guarantee is retained. Increasing rho permits a larger worst-case bound and reduces validation cost. The same UCB selector and sparse fallback are used throughout. The technical budget symbol F appears only in Appendix A.

Two lower bounds, using only two-sparse parameters, match the polynomial dependence for 2 <= s <= d and 1 <= M <= d in the stated nonsaturated regime. The theoretical model is an exact sparse linear idealization of hyperparameter tuning.

## Organization

Each main section and appendix has its own TeX file; see the [source map](https://github.com/elorian-ai/sparse-bandits-with-hints/tree/arxiv-draft#manuscript-organization). Appendix A contains the exact algorithm and upper-bound proofs. Appendix B contains the lower-bound proofs.

## Status

Working author line: **Richard Zhang**. November 30, 2026. **24 pages, 1 figure, 2 appendices, full proofs and bibliography.**

Prepared for author review and an eventual arXiv submission. **Not submitted to arXiv.** No arXiv identifier has been assigned. Final authorship, affiliations, acknowledgments, category, and submission license remain for the author to confirm before submission.

To work on the draft locally:

```sh
git clone --branch arxiv-draft https://github.com/elorian-ai/sparse-bandits-with-hints.git
cd sparse-bandits-with-hints
make
make arxiv
```
