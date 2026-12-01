# BUILD - `main.pdf`

This is the paper's build record, with repository-relative names for the TeX engine and the
supplement records under `records/` (the Version 2 record is `records/einstein-opt2/`).
`main.tex` abbreviates `paper/main.tex` throughout, and the version log is `CLAIMS.md`.

## Toolchain

- TeX engine: `tectonic` (Tectonic 0.17.0, XeTeX class), no other
  tool required; the bibliography is run by Tectonic itself.
- Reproducible build timestamp: `SOURCE_DATE_EPOCH=1795132800`.
- Files: `main.tex` (source), `refs.bib` (bibliography), `main.pdf` (28 pages), the vector
  figures in `paper/figures/`, and `CLAIMS.md` (Version 2 evidence and candidate navigation). The two figure
  PDFs are bundled under `paper/figures/`; no external data files are read at build time.
- The released Version 1 manuscript has sha256
  `3e18408a59fc3f8c2c42ed257d3638fb874ec67f6eea03c7aedba287ea8f8d9e`; it is the archived
  preprint artifact of Version 1, not a file of this tree and not an input to the build.

## Unpublished readable-revision candidate

This candidate has no DOI. The public Version 2 paper and replay supplement remain
`10.5281/zenodo.24416391` and `10.5281/zenodo.24416392`, respectively. Build the candidate
from the repository root with Tectonic 0.17.0:

    out=$(mktemp -d)
    SOURCE_DATE_EPOCH=1795132800 tectonic -X compile paper/main.tex --keep-logs --outdir "$out"

| File | Bytes | SHA-256 |
|---|---:|---|
| `paper/main.tex` | 110240 | `e0be25faff9dc497d86a1145ea1723a6a7d8695043f3d1f446da0b3ec854ade0` |
| `paper/refs.bib` | 3893 | `a4ce2395b780a265d4f61cf58857ad2fe6f7cb54e366142e287f30d030a10ac9` |
| `paper/main.pdf` | 317898 | `051d161da2763beb3d61ec3fc25240717e0b63430ed12ae94e0e87a35ae7430f` |

The public Version 2 PDF had 26 pages; this candidate has 28. Tectonic exited 0;
the LaTeX log contains no overfull boxes, underfull boxes, undefined references,
undefined citations or LaTeX warnings. The local engine printed a Fontconfig notice.


## Public Version 2 bytes (unchanged)

| File | sha256 |
|---|---|
| `main.tex` | `0eb17fe0de77bb723bcec2233baf3edd752e77fb0c1d6a238d6cd93d56588894` |
| `refs.bib` | `9d56e7292d499f044b6eaf12df61ea7aec5cf216b2f2995b873a1667f4264cd2` |
| `main.pdf` | `9d3bd9975260cc255a6f1b30dd56d018ae6e5afbaaa6b4cee5c24f5387a3bb55` |

The bytes above differ from the delta-reviewed pair (`main.tex`
`a3e0c7e30f66cb72f4fc28a55f3ac843a17496435ca19256c221a545885720f8`, `main.pdf`
`0768b0e6191e25f6b4ad0c8f7851f9881b7184f2efd218052fb1e3d4fd23afb3`) by exactly one added
source line, the `\bottomrule` closing Table 6 (`tab:realizable`, inserted between source
lines 1181 and 1182), which the delta re-review P2-R1 found missing after the reduction of
`49863/250`. The rebuild used the same deterministic command and produced 26 pages with the
same text checks.

Recompute the candidate hashes with `sha256sum paper/main.tex paper/refs.bib paper/main.pdf`.
Rebuild at the pinned timestamp after changing any manuscript source or figure.

## Build

The CI build runs from `paper/`:

    SOURCE_DATE_EPOCH=1795132800 tectonic --keep-logs main.tex

Candidate build results:

| Check | Result |
|---|---|
| Engine exit code | `0` |
| Overfull boxes | `0` |
| Underfull boxes | `0` |
| Undefined references or citations | `0` |
| LaTeX warnings | `0`; the engine's local Fontconfig notice is not a LaTeX warning |
| Page count | `28` |
| Tables | eight, numbered 1 to 8 in order: results at a glance, counterexamples, Einstein brackets, direct cross-check, four sub-one-half counterexamples, sub-one-half anchors, realizability audit (`tab:realizable`), phase data (`tab:phase`) |
| Figures | two, both in the Overview: Einstein and two-line spectra, and certified lower bounds on onset gains |

## Text checks on the produced PDF

Text is extracted from `main.pdf` and matched case sensitively:

| Check | Result |
|---|---|
| Em dash `U+2014` occurrences | `0` |
| En dash `U+2013` occurrences | `0` |
| Literal `This preprint has not been peer reviewed.` | present, once (disclosure block) |
| AI disclosure | present: "AI agents generated the proofs, code and drafts under D. Rens' direction, and separate AI agents carried out the independent reviews." |
| Byline | `Davis Rens`, `davisrens@gmail.com`, `SuperMatics Inc.`, ORCID `0000-0001-5839-5197` |
| `PROVISIONAL` in the PDF | `0` |
| Process language in the PDF | `0`: no `provisional`, `under repair`, `pending`, `being finished`, `currently sound`, `upgrade or replace`, `expected to be replaced` |
| Internal lane, agent, machine and path names | none; the figure captions name the public `paper/main.tex` source |
| Evidence labels | `proved`, `certified`, `numerical`, `open`; defined in the Overview table caption |

## Structure of the source

1. Abstract and notation. Section 1: Overview, Organisation, results table, headline statements, and both figures.
2. Appendix A: background and question. Appendix B: model and common cutoff.
3. Appendix C: structural reduction at fixed coupling and moment.
4. Appendix D: Einstein dominance, the Coulomb-robust bound, and the mechanism remark. The headline corollary appears in the Overview.
5. Appendix E: certified counterexamples above one half (Table 2), proof, verifier independence and mutants. The headline theorem appears in the Overview.
6. Appendix F: certified brackets and zero-repulsion calibration (Table 3). Appendix G: numerical direct-discretization cross-check (Table 4).
7. Appendix H: certified counterexamples below one half (Table 5), certified anchors (Table 6), analytic regimes, the seven-coupling fixed-mask audit (Table 7), the small-repulsion and second-variation results, and the numerical phase scan (Table 8). The headline below-half theorem appears in the Overview.
8. Appendices I and J: scope and open problems. Acknowledgments and disclosures, data availability, and references.

The candidate defines its evidence labels in the caption of `tab:overview`. Labels are
set as small capitals directly after the statements they qualify. [`CLAIMS.md`](CLAIMS.md)
pins the line references to the public Version 2 source, preserves the evidence and review
provenance, and gives stable labels for the corresponding candidate sections and statements.

## Regenerating after a source change

1. Edit `main.tex` (and `refs.bib` only by copying DOI and title pairs from a released
   bibliography under the same project; nothing is invented).
2. If a candidate location changes, update the stable-label pointers in `CLAIMS.md` without renumbering the public Version 2 locators.
3. Rebuild from the repository root using the pinned command above and re-run the text checks.
4. If a labelled section changes (a repair landing, or a re-review upgrading it), update
   that section and `CLAIMS.md` together and record the change in the repair log; a label
   may only be raised on a re-review of the current bytes, never on the strength of a fix
   report alone.

## Notes

- The Fontconfig line printed by the engine is a notice about the local Tectonic
  installation, not a build failure; the exit code is `0` and the PDF is written.
- Running the build twice is unnecessary; Tectonic resolves references and the
  bibliography in one invocation.
- The public Version 2 phase scan (`tab:phase`, now Table 8) was verified cell for cell
  against the source, with the two active-mask attribution corrections at `lambda=10`
  (`1 -> 2`) and `lambda=20` (`1 -> 5`) recorded in `CLAIMS.md`.
- All findings of the Version 2 adversarial pre-release review (P1-1 through P1-6, P2-1
  through P2-3, and P3-1 through P3-3) are logged in Section 15 of `CLAIMS.md`. P1-1
  through P1-5, P2-1 through P2-3 and P3-1 through P3-3 are resolved in the current paper
  bytes. P1-6 (a self-contained supplement) is resolved by this release tree, which
  carries `C-LAMBDA/`, `records/common-cutoff/` and `records/mustar-half/` verbatim from
  Version 1 next to the Version 2 record `records/einstein-opt2/`; it is not resolved by
  the paper source alone.
- For the public Version 2 release, the `\bottomrule` restoration (P2-R1) and the `lambda`
  crossing and inverse-ratio corrections in Section 15 of `CLAIMS.md` (P3-R1) were the
  only changes to the delta-reviewed bytes.
