# LaTeX build instructions

The manuscript is a native LaTeX project with four source files:

- `bsd389_2026_12_12_exact_correspondences.tex` — master document and package preamble;
- `bsd389_2026_12_12_exact_correspondences_body.tex` — main exact-correspondences manuscript;
- `bsd389_2026_12_12_certificate_appendices.tex` — existing prime-specific certificate register and the two distinct (p=16231) records;
- `bsd389_2026_12_19_twist77_rankzero_bsd.tex` — rank-zero BSD certificate for the quadratic twist E^77, including the Manin-constant transfer and the Sha argument.

The Sage reproducibility harness for the E^77 rank-zero certificate is `verification/bsd389_twist77_rankzero_sage.py` (run from the repository root with `sage verification/bsd389_twist77_rankzero_sage.py`).

The original Markdown manuscript is preserved unchanged as the source record.

## Compile

From the repository's `paper/` directory, with a TeX Live installation containing `fontspec`, `amsmath`, `hyperref`, `tabularx`, and `enumitem`:

```sh
lualatex -interaction=nonstopmode -halt-on-error bsd389_2026_12_12_exact_correspondences.tex
lualatex -interaction=nonstopmode -halt-on-error bsd389_2026_12_12_exact_correspondences.tex
```

The second pass resolves the table of contents and cross-references. XeLaTeX may also be used.
