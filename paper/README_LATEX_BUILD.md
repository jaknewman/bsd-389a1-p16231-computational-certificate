# LaTeX build instructions

The manuscript is built from:

- `bsd389_2026_12_12_exact_correspondences.tex` — LaTeX master;
- `bsd389_2026_12_12_EXACT_CORRESPONDENCES_AND_OPEN_BSD_COMPARISON.md` — frozen main-text source, parsed by the LaTeX `markdown` package;
- `bsd389_2026_12_12_certificate_appendices.tex` — native LaTeX appendices, including the two distinct (p=16231) tracks and the earlier prime-specific certificate register.

The Markdown body is intentionally kept byte-identical to the reviewed working manuscript; the certificate appendices are native LaTeX. This is a reproducible LaTeX build entry point, rather than a destructive rewrite of the archived Markdown source.

## Compile

From the repository's `paper/` directory, with a TeX Live installation containing `fontspec`, `markdown`, `amsmath`, `hyperref`, and `tabularx`:

```sh
lualatex -interaction=nonstopmode -halt-on-error bsd389_2026_12_12_exact_correspondences.tex
lualatex -interaction=nonstopmode -halt-on-error bsd389_2026_12_12_exact_correspondences.tex
```

The second pass resolves the table of contents and cross-references. XeLaTeX may also be used.
