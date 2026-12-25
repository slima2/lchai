# Springer Thesis Book — LCHAI (Fuzzy Management Methods series)

Book-format edition of the PhD thesis, typeset with Springer's `svmono` class.

- Root file: `book.tex` (preamble in `preamble_book.tex`)
- Chapters: `chapters/ch01_introduction.tex` … `chapters/ch08_conclusions.tex`
  (chapter openers in `chapters/_intros/`, figures in `chapters/figures/`)
- Front matter: `frontmatter/` (preface, dedication, acknowledgements, about the author)
- Appendices: `appendix/`
- Bibliography: `references.bib` with `spbasic.bst`; index style `svind.ist`
- `_removed_from_thesis/`: thesis-only material (abstract/résumé/Kurzfassung,
  declaration, imprimatur, removed sections) kept for provenance; not compiled.
- `_tools/`: helper scripts used to derive the book sources from the thesis and
  to build the PDF.

Build (from this directory):

```
latexmk -pdf book.tex
```

This directory is independent of `../thesis_edits/`, which holds the original
PhD thesis (`main.tex`) as accepted; the two are never merged or overwritten.

Revision of 2026-12-25: cohort derivation (687/668/505), FuzzyArcLoss V1 with tau, Springer logo, regime terminology; see `CHANGELOG_2026-12-25_observaciones_libro.md`. Mirrors `BOOK_Springer/` of https://github.com/slima2/lchai2 (same content).
