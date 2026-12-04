# Building the four papers from this layout

The generated PDFs and vector assets are supplied. No checkpoint run or figure regeneration is needed to typeset the papers. Use Tectonic (the tested executable version/hash is in evidence/build/) and Python 3.11. On the author's host use Command Prompt with `conda activate torment`. From this package root:

```
python tools/build_papers.py --fetch-tex-dependencies
python tools/build_papers.py
```

The first command is explicit cache setup and permits Tectonic to fetch missing TeX resources; omit it with a complete compatible cache. The final build defaults to `--only-cached`, uses `build/tectonic-cache`, a pinned SOURCE_DATE_EPOCH, shared relative sources and supplied figures. Supply `--tectonic` or `--cache-dir` if needed. The script has no hard-coded host paths and never imports scientific experiments. On the tested host a separate cache was populated from the existing validated Tectonic workflow; final builds from a copy containing only public source files used that dependency cache offline.

Outputs are `output/pdf/Monster_Paper_I_v0.1.pdf` through IV. Logs, intermediate files and machine-readable build receipts go in `build/`. The public receipt records input and PDF hashes and actual tool identity; portability of the source does not imply byte-identical PDFs across different toolchains. The TeX/OS font environment must support the explicit fonts in shared/common.tex. The supplied final PDFs embed their fonts.

If intentionally regenerating vector figures, install reproduction/figure-requirements.txt in an isolated environment and run `python figures/make_figures.py` separately. It uses retained CP06 data and exact definitions. `python tools/make_tables.py` transcribes and checks the saved CP09 contradiction certificate. These are separate operations from the PDF build; preserve generated asset receipts if they change.
