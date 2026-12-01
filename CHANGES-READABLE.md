# Readable revision

This is an unpublished working-copy candidate. The public Version 2 DOIs and release bytes remain unchanged.

## Manuscript changes

- Added an opening Overview, a Results at a glance table, short headline statements, and two figures before the appendix material.
- Retained the original technical sections after the new front matter as Appendices A–J. No theorem-like statement was changed or removed in the revision.
- The page-2 table now follows its heading. Pages 1–4 were rendered at 80 dpi and reviewed; the overview, table, and figures have readable spacing and captions.

## Figures

- `paper/figures/spectrum-comparison.pdf` is a schematic of the Einstein line and the E1 two-line witness. Its exact masses and parameters come from Table `tab:cex` in `paper/main.tex`; it is a model spectrum, not measured data.
- `paper/figures/certified-gains.pdf` plots the tabulated lower bounds on onset-temperature gains from Tables `tab:cex` and `tab:half` in `paper/main.tex`; it is not a measurement. The caption lists the parameter sets.
- `paper/figures/generate_figures.py` generates both vector figures and the README PNG `paper/figures/certified-gains.png` from those manuscript values.

## Build facts

Command:

    SOURCE_DATE_EPOCH=1795132800 D:/dev/tools/tectonic/tectonic.exe -X compile paper/main.tex --keep-logs --outdir D:/dev/scratch/coulomb-readable-build

Output: exit code 0; 28 pages. The original public Version 2 PDF was 26 pages. Tectonic's LaTeX log had zero overfull boxes, underfull boxes, undefined references/citations, and LaTeX warnings. Its console also reported repeated PDF object names for table and figure destinations; those messages were not present in `main.log`.

Candidate PDF: `paper/main.pdf`, 321,495 bytes, SHA-256 `78de42fa0a61adb4afb7de265ea3de9d4bff01a42bc9a2a57b10bf7b686fbb41`.

## Verbatim check

The theorem-like environments were extracted from `origin/main:paper/main.tex` and the revised `paper/main.tex`. The check normalized whitespace and removed `\\label`, `\\ref`, `\\eqref`, and `\\autoref` commands before comparing the multisets of theorem, lemma, proposition, corollary, and conjecture statements.

Command:

    python - <<'PY'
    from pathlib import Path
    import re, subprocess, collections
    old = subprocess.check_output(['git', 'show', 'origin/main:paper/main.tex'], text=True, encoding='utf-8')
    new = Path('paper/main.tex').read_text(encoding='utf-8')
    envs = ('theorem', 'lemma', 'proposition', 'corollary', 'conjecture')
    pat = re.compile(r'\\begin\{(' + '|'.join(envs) + r')\}(.*?)\\end\{\1\}', re.S)
    def norm(s):
        s = re.sub(r'\\label\s*\{[^}]*\}', '', s)
        s = re.sub(r'\\(?:ref|eqref|autoref)\s*\{[^}]*\}', '', s)
        return ' '.join(s.split())
    before = collections.Counter((m.group(1), norm(m.group(2))) for m in pat.finditer(old))
    after = collections.Counter((m.group(1), norm(m.group(2))) for m in pat.finditer(new))
    print('origin theorem-like blocks:', sum(before.values()))
    print('current theorem-like blocks:', sum(after.values()))
    print('normalized multiset diff:', before - after, after - before)
    print('PASS' if before == after else 'FAIL')
    PY

Output (base `origin/main`: `1d94d40f2b6ccddad9534cd6f4d7ff30e7eef62f`):

    origin theorem-like blocks: 19
    current theorem-like blocks: 19
    normalized multiset diff: Counter() Counter()
    PASS
