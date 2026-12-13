# A two-sided bound for site percolation on the honeycomb lattice

Ronak Patel (Avon Labs) · December 13, 2026

[Read the paper (PDF)](paper/honeycomb-site-percolation-enclosure.pdf) · [LaTeX source](paper/honeycomb-site-percolation-enclosure.tex)

**Theorem.** For independent Bernoulli site percolation on the infinite honeycomb lattice,

$$0.677795 < p_c^{\mathrm{site}}(\mathbb{H}) < 0.717330.$$

The interval has width 0.039535, **52.62% narrower** than [Wierman’s 2022 interval](https://doi.org/10.1088/1751-8121/ac6916) [0.656246, 0.739695]. This comparison makes no claim of priority.

We compare a root-to-boundary event under successive replacements of sites by independent three-spoke stars. Weighted deletion controls the case in which two neighbors already reach the same endpoint. The all-star model reduces to independent triangle partitions governed by [Bollobás and Riordan’s self-duality theorem](https://arxiv.org/abs/1001.4674).

## Reproduce the finite checks

From the repository root with Python 3.10 or later and its standard library, run

```sh
python3 -B verify_primary.py
python3 -B verify_independent.py
```

Each program checks exact arithmetic and all 4,140 exterior wirings against [the certificate](certificates/bounds.json), rejects 12 altered inputs and prints PASS. One uses restricted growth strings and rational arithmetic, the other bit sets and integer arithmetic. The geometric identification, application of the reference theorem, product-space counting argument and infinite-volume limit require mathematical review.

See [the run receipt](RUN_RECEIPT.md). Use `sha256sum -c SHA256SUMS.txt` before regenerating the receipt with `python3 -B record.py`, which replaces the recorded timings and date.

AI tools assisted development and a separate AI reviewer examined the argument and computations. This does not establish human peer review or formal verification. The PDF was typeset with Chromium and KaTeX from the same text as the LaTeX source.

[MIT for code and certificate, CC BY 4.0 for the manuscript](LICENSE).
