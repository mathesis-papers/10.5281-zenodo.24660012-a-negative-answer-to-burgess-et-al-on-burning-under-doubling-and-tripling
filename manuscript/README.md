# Ordinary burning under doubling and tripling

`note.tex` contains the statement, proof, and bibliography. Build with Tectonic 0.17.0 (`tectonic note.tex`), or run `pdflatex note.tex` twice. No external bibliography or figure files are needed.

Run `python3 verify.py` (Python 3.8 or later, without `-O`) and compare its output with `verification.txt`. The checker verifies unique pair coverage and each ordinary schedule from the blocks, and gives the exact round increments and lazy closure sizes. The text proves the lower bounds, nondegeneracy, and the exclusion of the geometric families. The pinned Lean declaration linked in the note proves the Bose refutation. The doubling, direct-product and order-25 schedules and the order-39 lazy closures are finite checks.

Licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).
