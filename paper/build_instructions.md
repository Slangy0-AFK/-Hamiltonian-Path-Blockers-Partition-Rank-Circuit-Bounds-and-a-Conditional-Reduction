# Building the paper

From the repository root, with a standard LaTeX distribution providing
`pdflatex`, BibTeX, and the `amsmath`, `amssymb`, `amsthm`, `geometry` and
`hyperref` packages:

```sh
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The result is `paper/main.pdf`. The bibliography is `references.bib`.
Alternatively, run `latexmk -pdf -halt-on-error main.tex` from `paper/`.
The finite experiments discussed in the paper have independent instructions
in the repository's experiment directory; their results are not a proof of an
asymptotic lower bound.
