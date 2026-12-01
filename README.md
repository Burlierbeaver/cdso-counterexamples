# Counterexamples to two extremal claims for the CDSO index

This repository contains the paper **"Counterexamples to Two Extremal Claims for the Complementary Diminished Sombor Index"** (Jack Laclair, November 2026) together with all code and output needed to check it.

## What the paper shows

In the concluding remarks of A. M. Albalahi, S. Das, A. Ali, J. Barman and A. E. Hamza, *On the hyperbolic Sombor index and its counterpart* ([arXiv:2510.24809](https://arxiv.org/abs/2510.24809)), two statements are made about connected graphs of order $n$ and cyclomatic number $\ell$:

- **Statement A.** A graph minimising $\mathrm{CDSO}$ has a vertex adjacent to all other vertices.
- **Statement B.** For $\ell \ge 2$, the minimum and maximum degrees of a graph maximising $\mathrm{CDSO}$ lie in $\lbrace 2,3\rbrace $.

Here $\mathrm{CDSO}(G)=\sum_{uv\in E(G)}\sqrt{d(u)^2+d(v)^2}/\max\lbrace d(u),d(v)\rbrace $.

The paper proves that both statements are false for infinitely many orders:

| Result | Statement refuted | Range | Margin |
|---|---|---|---|
| Theorem 3.2 | A, unicyclic graphs ($\ell=1$) | every $n \ge 7$ (sharp) | tends to $1+\sqrt2-(\sqrt{13}+\sqrt{10})/3 \approx 0.1583$ |
| Theorem 4.2 | B, bicyclic graphs ($\ell=2$) | every $n \ge 5$ | exactly $\sqrt2+\sqrt{10}/3-2\sqrt{13}/3 \approx 0.0646$ |

An exhaustive census of every connected graph with at most 8 vertices, extended to larger orders for $\ell \le 3$, locates every failure in that range. The HSO halves of both statements hold throughout the census.

## Repository layout

```
paper/
  paper.pdf    typeset paper (12 pages)
  paper.md     source (Markdown with LaTeX math; build with pandoc)
  paper.docx   Word version with native equations
code/
  verify_cdso_counterexamples.py   catalogue enumeration, Tables 1-2, families checked to n = 20,000
  independent_check.py             separately written check: spanning-tree enumeration,
                                   symbolic closed forms, interval arithmetic, Table 3
results/
  verify_cdso_counterexamples.txt  output of the first script
  independent_exact.txt            output of `independent_check.py exact`
  independent_census.txt           output of the census runs listed below
```

## Reproducing the results

Requires Python 3.9 or later.

```bash
pip install -r requirements.txt
cd code

# about 5 seconds: Tables 1 and 2, closed forms, Theorem 3.2 for 7 <= n <= 20,000
python3 verify_cdso_counterexamples.py

# exact and interval-arithmetic checks of every constant used in the proofs
python3 independent_check.py exact

# independent census (a few minutes in total)
python3 independent_check.py census 5 8 3,4   # Table 2 rows with l = 3, 4
python3 independent_check.py census 8 8 5     # class (8, 5)
python3 independent_check.py census 9 9 3     # class (9, 3)
python3 independent_check.py census 5 10 2    # bicyclic graphs, n <= 10
python3 independent_check.py census 4 13 1    # unicyclic graphs, n <= 13 (Table 3)
```

The two scripts enumerate graphs in different ways (a graph catalogue extended by one vertex, and spanning trees plus extra edges) and agree on every value reported in the paper.

To rebuild the paper:

```bash
cd paper
pandoc paper.md -o paper.pdf --pdf-engine=xelatex -V geometry:margin=1in -V fontsize=11pt \
  -V mainfont="DejaVu Serif" -V mathfont="DejaVu Math TeX Gyre"
pandoc paper.md -o paper.docx
```

## AI disclosure

The graph enumerations, the two verification scripts and a first draft of the manuscript were prepared with Claude (Anthropic). The author reviewed and edited the content and takes full responsibility for it. See the declaration at the end of the paper.

## License

The code in `code/` is released under the MIT License (see `LICENSE`). The paper in `paper/` is © 2026 Jack Laclair.
