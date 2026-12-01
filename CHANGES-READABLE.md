# Readable revision

This is an unpublished working-copy candidate. The public Version 2 DOIs and release bytes remain unchanged.

## Manuscript changes

- The Overview opens with Organisation, defines the notation before the results, and brings the results table, three headline statements, and two figures into the main text. The original technical sections are now Appendices A through J.
- The results table lists all seven discrete parameter triples for the rational two-line witnesses, with coupling, second moment, pseudopotential and cutoff fixed within each comparison. The first below-half ratio is exactly `61261/128000`, not the rounded value `0.478602`.
- The overview cites each new float. Both figures and the affected appendix tables are anchored at paragraph boundaries. All 28 candidate pages were rendered at 2x with PyMuPDF and visually reviewed.
- Removed revision commentary and dash typography from the manuscript. The acknowledgments, disclosures, and data-availability block are byte-identical to the public source, including the four legacy `Section` reference phrases required by that block.
- Defined E1, E2 and E3 before the figures and put the README notation key before the plot and table. The float64 eigenvalue example is a numerical calculation, not a measurement.

## Round 3 review fixes

1. Both results tables give the strictness test at the Einstein onset $q_E$ and state the exact two-line tie, including the parameter triple, equal masses, supports and shared onset. The fixed moments, common cutoff and small-repulsion interval are unchanged.
2. The Version 2 summary now states unrealizability at each of the seven certified couplings without inferring realizability or unrealizability elsewhere. `cor:unrealizable` already gave exactly that scope and was left unchanged.
3. `CLAIMS.md` pins the historical locators to the public Version 2 source by DOI, commit and SHA-256. A stable-label crosswalk and `BUILD.md` point to the candidate's sections, statements and evidence key in the `tab:overview` caption. The original evidence and review provenance are retained.

Round 3 changes no theorem-like statement, certificate or verifier. The three corrections below predate this round and remain the only differences from `origin/main` after normalization.

## Round 4 review fix

The README now gives the public Version 2 location, Section 8.2. Appendix H is the location in the unpublished candidate, as mapped in `CLAIMS.md` and `BUILD.md`. The optional certificate-sketch paragraph break was not taken; the manuscript, figures and PDF are unchanged from round 3. The pinned `SOURCE_DATE_EPOCH=1795132800`, build facts and public citation metadata still apply. Both manifests and the CI README digest check pin the corrected README. No statement corrections were added in round 4.

## Round 5 review fix

- The certificate sketch now points to Appendix E for the three above-half examples, H.1 for the four below-half examples, and I for scope. The ceiling proof points to D. The results table points to H.1 for the four certificates, H.2 for the separate seven-coupling fixed-mask audit, and H.3 for the numerical phase scan. The reviewed paragraph layout is unchanged.
- Checked section and appendix references against their destinations in the manuscript, README and statement map. The map distinguishes public Version 2 section numbers, candidate appendix labels and its own numbered sections. The four legacy `Section` phrases in data availability point to the corresponding appendices and are kept byte-identical with the public disclosures.
- At 2x, only pages 2 and 3 differ from the round 4 PDF; both changed pages were inspected. The other 26 page rasters match. The results-table and certificate-sketch links land on pages with their named headings. The email and ORCID links and the disclosure text are present.
- Compared all 20 theorem-like environments against `origin/main`: 17 match after the documented normalization, and the other three match after the recorded corrections. No new statement correction. Manuscript and README disclosures match byte for byte. No figures, certificate data, or verifiers changed.

## Round 6 review fixes

- The README separates the seven common-cutoff counterexamples (three above and four below `mu*/lambda = 1/2`) from the Einstein-only reference brackets and the seven-coupling fixed-mask exclusion. Both the README and claims map distinguish `lem:realizable`'s necessary conditions from its sufficient exclusion test and retain the same-branch hypothesis on the competitor inequality.
- Audited the README and claims map against the manuscript and supporting records. The README errata identify inherited count, normalization, formula, certificate-scope and evidence-label mismatches. The claims map distinguishes exact inputs from outward displays, restores the analytic hypotheses, and gives the public source locations separately from the candidate labels.
- This round changes no theorem-like statement, manuscript or figure byte, PDF, verifier, certificate or historical release record. The three statement corrections below still apply. The epoch and public citation metadata are unchanged; the workflow README pin and the two checksum lists are refreshed for the documentation changes.

## Figures

- `paper/figures/spectrum-comparison.pdf` shows how the Einstein line and the E1 two-line witness share the first moment in normalized squared frequency $u$. The exact masses and parameters come from Table `tab:cex` in `paper/main.tex`; the spectra are model inputs, not measured data.
- `paper/figures/certified-gains.pdf` plots the tabulated lower bounds on onset-temperature gains from Tables `tab:cex` and `tab:half` in `paper/main.tex`. The bounds show that Einstein can lose while the zero-repulsion upper bound remains valid; they do not identify the maximizing spectrum. The caption lists all seven parameter sets.
- `paper/figures/generate_figures.py` generates both vector figures and the README PNG `paper/figures/certified-gains.png` from those manuscript values.

## Build facts

From the repository root:

    out=$(mktemp -d)
    SOURCE_DATE_EPOCH=1795132800 tectonic -X compile paper/main.tex --keep-logs --outdir "$out"

Tectonic 0.17.0 exited 0. The LaTeX log contains no overfull or underfull boxes, undefined references or citations, or LaTeX warnings. The engine printed a local Fontconfig notice.

Round 3 keeps the candidate at 28 pages. A 2x render comparison against the reviewed candidate found that only pages 2 and 3 changed; the other 26 page rasters are identical.

| Artifact | Pages | Bytes | SHA-256 |
| :-- | :-- | :-- | :-- |
| Unpublished candidate `paper/main.pdf` | 28 | 317898 | `051d161da2763beb3d61ec3fc25240717e0b63430ed12ae94e0e87a35ae7430f` |
| Public Version 2 (unchanged) | 26 | 269848 | `9d3bd9975260cc255a6f1b30dd56d018ae6e5afbaaa6b4cee5c24f5387a3bb55` |

CI pins the candidate hash without changing the public release identifiers. Both checksum lists cover the corrected candidate tree; neither changes the public release record.

## Verbatim check

Run from the repository root. The baseline is `origin/main` (`1d94d40f2b6ccddad9534cd6f4d7ff30e7eef62f`). The comparison keeps optional titles, evidence labels, reference commands and all their targets. It normalizes whitespace and navigation prefixes and removes only label declarations. It applies the three exact replacements below, each within its named statement.

```sh
python - <<'PY'
from collections import Counter
from pathlib import Path
import re
import subprocess

def baseline(path):
    return subprocess.check_output(['git', '-C', '.', 'show', f'origin/main:{path}'])

env = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|conjecture|definition|remark)\}(.*?)\\end\{\1\}', re.S)
label = re.compile(r'\\label\{([^{}]*)\}')
nav = re.compile(r'\b(?:Appendix|Section|Subsection)(?=~\\ref\{)')

def normalize(text):
    return ' '.join(nav.sub('Location', label.sub('', text)).split())

def extract(source):
    return [(kind, label.findall(text), normalize(text))
            for kind, text in env.findall(source.decode('utf-8'))]

old = extract(baseline('paper/main.tex'))
new = extract(Path('paper/main.tex').read_bytes())
corrections = {
    'cor:unrealizable': (
        r'Unrealizability of fixed-$k=1$ crossings at $\muS/\lambda=1/2$ for $\lambda\ge10$',
        r'Unrealizability of fixed-$k=1$ Einstein crossings at $\muS/\lambda=1/2$ at seven couplings',
    ),
    'rem:mech': (
        r'''a large $u_2\gg q$: the moment condition then forces $u_1\approx1/(1-w)<1$, so the bulk of
        the weight sits just below the Einstein line and $a_1$ stays close to $\lambda/(1+q)$.''',
        r'''a large $u_2\gg\max\{1,q\}$: the moment condition gives $u_1=(1-wu_2)/(1-w)<1$.
        If $wu_2\ll1$, the bulk of the weight sits just below the Einstein line and $a_1$ stays
        close to $\lambda/(1+q)$.''',
    ),
    'lem:gb': (
        r'''\item $0<b_{{\rm GB},j}(q;t_1,t_2)\le\lambda/(1+x)<\lambda/(qj^2)$ (since
        $(t_1+x)(1+t_2x)>x$ for $t_1,t_2\ge0$ and $x>0$), so Theorem~\ref{thm:asym} applies
        verbatim to $G_B^{(0)}$ for $q\ge4\lambda$.''',
        r'''\item $0\le b_{{\rm GB},j}(q;t_1,t_2)\le\lambda/(1+x)<\lambda/(qj^2)$, with
        $b_{{\rm GB},j}>0$ except at $(t_1,t_2)=(0,0)$, where it is zero. The proof of
        Theorem~\ref{thm:asym} applies to $G_B^{(0)}$ for $q\ge4\lambda$.''',
    ),
}

def bag(blocks):
    return Counter((kind, text) for kind, _, text in blocks)

fixed = old.copy()
for key, (before, after) in corrections.items():
    i, = (i for i, (_, labels, _) in enumerate(old) if key in labels)
    kind, labels, text = old[i]
    before, after = normalize(before), normalize(after)
    assert text.count(before) == 1, key
    fixed[i] = kind, labels, text.replace(before, after, 1)

assert len(old) == len(new) == 20
same = sum((bag(old) & bag(new)).values())
assert same == 17
assert bag(fixed) == bag(new), (bag(fixed) - bag(new), bag(new) - bag(fixed))
print(f'origin/main environments: {len(old)}; candidate environments: {len(new)}')
print(f'Unchanged after normalization: {same}; exact recorded corrections: {len(corrections)}')
print('Normalized diff after the recorded corrections: EMPTY')

for path, start, stop in [
    ('paper/main.tex', rb'\section*{Acknowledgments and disclosures}', rb'\bibliographystyle{plain}'),
    ('README.md', b'## Peer review and disclosure', b'## Layout'),
]:
    def block(source):
        first = source.index(start)
        return source[first:source.index(stop, first)]
    assert block(baseline(path)) == block(Path(path).read_bytes()), path
print('Manuscript disclosures and data availability; README disclosures: BYTE IDENTICAL')
PY
```

Output:

```text
origin/main environments: 20; candidate environments: 20
Unchanged after normalization: 17; exact recorded corrections: 3
Normalized diff after the recorded corrections: EMPTY
Manuscript disclosures and data availability; README disclosures: BYTE IDENTICAL
```

## Statement corrections

1. The corollary heading `Unrealizability of fixed-$k=1$ crossings at $\muS/\lambda=1/2$ for $\lambda\ge10$` becomes `Unrealizability of fixed-$k=1$ Einstein crossings at $\muS/\lambda=1/2$ at seven couplings`. Its unchanged body certifies only $\lambda\in\{10,20,25,35,50,65,152\}$, not the full half-line. The surrounding discussion now also states that scope.
2. In the two-line mechanism remark:
   - Old: `a large $u_2\gg q$: the moment condition then forces $u_1\approx1/(1-w)<1$, so the bulk of the weight sits just below the Einstein line and $a_1$ stays close to $\lambda/(1+q)$.`
   - New: `a large $u_2\gg\max\{1,q\}$: the moment condition gives $u_1=(1-wu_2)/(1-w)<1$. If $wu_2\ll1$, the bulk of the weight sits just below the Einstein line and $a_1$ stays close to $\lambda/(1+q)$.`
   - The exact moment identity gives the correct sign. Small $wu_2$, not merely large $u_2$, is what keeps $u_1$ close to 1.
3. In Lemma `lem:gb`, item (i):
   - Old: `\item $0<b_{{\rm GB},j}(q;t_1,t_2)\le\lambda/(1+x)<\lambda/(qj^2)$ (since $(t_1+x)(1+t_2x)>x$ for $t_1,t_2\ge0$ and $x>0$), so Theorem~\ref{thm:asym} applies verbatim to $G_B^{(0)}$ for $q\ge4\lambda$.`
   - New: `\item $0\le b_{{\rm GB},j}(q;t_1,t_2)\le\lambda/(1+x)<\lambda/(qj^2)$, with $b_{{\rm GB},j}>0$ except at $(t_1,t_2)=(0,0)$, where it is zero. The proof of Theorem~\ref{thm:asym} applies to $G_B^{(0)}$ for $q\ge4\lambda$.`
   - The proof now allows equality in $(t_1+x)(1+t_2x)\ge x$ only at the origin. There the transfer weights vanish and the operator is the positive bare diagonal; the stability conclusion is unchanged. Actual two-line spectra have $t_1,t_2>0$.

The README records all three errata. No certificate data or verifier was changed.
