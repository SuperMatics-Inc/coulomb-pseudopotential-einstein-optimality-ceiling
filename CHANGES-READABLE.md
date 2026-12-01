# Readable revision

This is an unpublished working-copy candidate. The public Version 2 DOIs and release bytes remain unchanged.

## Manuscript changes

- The Overview opens with Organisation, defines the notation before the results, and brings the results table, three headline statements, and two figures into the main text. The original technical sections are now Appendices A through J.
- The results table gives discrete certified cases under a common cutoff and fixed coupling and moment; it distinguishes the upper bound from its still-open sharpness at fixed positive repulsion. In particular, the first below-half ratio is exactly `61261/128000`, not the rounded value `0.478602`.
- The overview cites each new float. Both figures and the affected appendix tables are anchored at paragraph boundaries. All 28 candidate pages were rendered at 2x with PyMuPDF and visually reviewed.
- Removed revision commentary and dash typography from the manuscript. The acknowledgments, disclosures, and data-availability block are byte-identical to the public source, including the four legacy `Section` reference phrases required by that block.

## Figures

- `paper/figures/spectrum-comparison.pdf` is a schematic of the Einstein line and the E1 two-line witness. Its exact masses and parameters come from Table `tab:cex` in `paper/main.tex`; it is a model spectrum, not measured data.
- `paper/figures/certified-gains.pdf` plots the tabulated lower bounds on onset-temperature gains from Tables `tab:cex` and `tab:half` in `paper/main.tex`; it is not a measurement. The caption lists the parameter sets.
- `paper/figures/generate_figures.py` generates both vector figures and the README PNG `paper/figures/certified-gains.png` from those manuscript values.

## Build facts

From the repository root:

    out=$(mktemp -d)
    SOURCE_DATE_EPOCH=1795132800 tectonic -X compile paper/main.tex --keep-logs --outdir "$out"

Tectonic 0.17.0 exited 0. The LaTeX log contains no overfull or underfull boxes, undefined references or citations, or LaTeX warnings. The engine printed a local Fontconfig notice.

| Artifact | Pages | Bytes | SHA-256 |
| :-- | :-- | :-- | :-- |
| Unpublished candidate `paper/main.pdf` | 28 | 319913 | `733ecc7d12d7ab3b3f7963af3c03e172e9c2761774abde2c3d5cb4cd727cf927` |
| Public Version 2 (unchanged) | 26 | 269848 | `9d3bd9975260cc255a6f1b30dd56d018ae6e5afbaaa6b4cee5c24f5387a3bb55` |

CI pins the candidate hash without changing the public release identifiers. Both checksum lists cover the corrected candidate tree; neither changes the public release record.

## Verbatim check

Compared `origin/main:paper/main.tex` at `1d94d40f2b6ccddad9534cd6f4d7ff30e7eef62f` with `paper/main.tex`. The comparison extracted the body and optional title of each theorem, lemma, proposition, corollary, conjecture, definition, and remark with `\\begin\{(theorem|lemma|proposition|corollary|conjecture|definition|remark)\}(.*?)\\end\{\1\}` in dot-all mode. It compared multisets by environment and text after normalizing whitespace, removing label declarations, and normalizing `Section`, `Appendix`, or `Subsection` directly before `~\ref{...}` to the same navigation prefix. All reference commands and targets were retained.

Result: 20 blocks in each source, 18 unchanged under those rules, and the other two match exactly after applying the replacements below. The manuscript acknowledgments, disclosures and data availability, and the README disclosure text also match the public source byte for byte.

## Statement corrections

1. The corollary heading `Unrealizability of fixed-$k=1$ crossings at $\muS/\lambda=1/2$ for $\lambda\ge10$` becomes `Unrealizability of fixed-$k=1$ Einstein crossings at $\muS/\lambda=1/2$ at seven couplings`. Its unchanged body certifies only $\lambda\in\{10,20,25,35,50,65,152\}$, not the full half-line. The surrounding discussion now also states that scope.
2. In the two-line mechanism remark:
   - Old: `a large $u_2\gg q$: the moment condition then forces $u_1\approx1/(1-w)<1$, so the bulk of the weight sits just below the Einstein line and $a_1$ stays close to $\lambda/(1+q)$.`
   - New: `a large $u_2\gg\max\{1,q\}$: the moment condition gives $u_1=(1-wu_2)/(1-w)<1$. If $wu_2\ll1$, the bulk of the weight sits just below the Einstein line and $a_1$ stays close to $\lambda/(1+q)$.`
   - The exact moment identity gives the correct sign. Small $wu_2$, not merely large $u_2$, is what keeps $u_1$ close to 1.

The README records both errata. No certificate data or verifier was changed.
