# LaTeX build instructions

The manuscript is now a native LaTeX project with three source files:

- `bsd389_2026_12_12_exact_correspondences.tex` — master document and package preamble;
- `bsd389_2026_12_12_exact_correspondences_body.tex` — converted LaTeX body for the exact correspondences manuscript;
- `bsd389_2026_12_12_certificate_appendices.tex` — native LaTeX appendices, including both distinct (p=16231) tracks and the earlier prime-specific certificate register.

The original Markdown manuscript is preserved unchanged as the source record.

## Compile

From the repository's `paper/` directory, with a TeX Live installation containing `fontspec`, `amsmath`, `hyperref`, `tabularx`, and `enumitem`:

```sh
lualatex -interaction=nonstopmode -halt-on-error bsd389_2026_12_12_exact_correspondences.tex
lualatex -interaction=nonstopmode -halt-on-error bsd389_2026_12_12_exact_correspondences.tex
```

The second pass resolves the table of contents and cross-references. XeLaTeX may also be used.
