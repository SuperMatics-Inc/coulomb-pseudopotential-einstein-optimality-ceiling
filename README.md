# The Coulomb pseudopotential and the optimality of the Einstein spectrum for the linear Eliashberg ceiling
Research record: [The Coulomb pseudopotential and the optimality of the Einstein spectrum for the linear Eliashberg ceiling](https://supermatics.io/research/coulomb-pseudopotential-einstein-optimality).

This paper studies a pairing-only Coulomb pseudopotential in the isotropic, flat-density-of-states, infinite-band linearized Eliashberg model with an even gap and a common strict frequency cutoff. The zero-repulsion ceiling remains an upper bound for any nonnegative pseudopotential, but its sharpness at fixed positive repulsion and a common cutoff is open in general. Seven rational two-line spectra have certified larger onsets than the Einstein line at the same coupling, second moment, pseudopotential and cutoff. The bars are lower bounds on model onset gains, not measured temperatures or material predictions.

Here $\lambda$ is the coupling, $M$ is the second spectral moment, $\mu^*$ is the pairing-only pseudopotential, $\omega_c$ is the common cutoff, $R=\omega_c/\sqrt{M/\lambda}$ is the normalized cutoff, and $k$ counts the folded modes strictly within it. Cases E1, E2 and E3 are the three above-half triples in the table, in order.

For a spectral frequency $\omega$, $u=\omega^2/(M/\lambda)$ is its normalized squared frequency. The dimensionless temperature is $q=(2\pi k_{\mathrm B}T/\sqrt{M/\lambda})^2$, with $k_{\mathrm B}$ the Boltzmann constant; $q_E$ is the Einstein onset in these units.

The figure compares the seven certified gain bounds. It shows that Einstein can lose while the upper bound still holds, not which spectrum maximizes the onset.

![Certified lower bounds on gain over the Einstein line for seven rational two-line spectra, not measured temperatures.](paper/figures/certified-gains.png)

| Finding | Scope | Status |
| :-- | :-- | :-- |
| The zero-repulsion ceiling remains an upper bound. | Fixed $(\lambda,M)$ for all $\mu^*\ge0$ in the stated model. | proved |
| Three rational two-line spectra beat Einstein at $\mu^*/\lambda>1/2$. | Same $(\lambda,M,\mu^*,\omega_c)$ in each comparison; $(\lambda,\mu^*,R^2)=(3,2,9/4),(2,3/2,4),(4,4,4)$ (E1, E2, E3, respectively). | certified |
| Four rational two-line spectra beat Einstein at $\mu^*/\lambda<1/2$. | Same $(\lambda,M,\mu^*,\omega_c)$ in each comparison; $(\lambda,\mu^*,R^2)=(25.6,12.2522,11.3),(26,12.48,10.6),(27,13.09,12.6),(28,13.692,12.4)$. The first ratio $\mu^*/\lambda$ is exactly $61261/128000$. | certified |
| Fixed-$k=1$ Einstein crossings are unrealizable for any common $R>0$. | $\mu^*/\lambda=1/2$; the certificate covers $\lambda\in\{10,20,25,35,50,65,152\}$ only. | certified |
| Einstein maximizes the onset over all spectra in the small-repulsion band. | Fixed $(\lambda,M)$, $\lambda\in[3/10,3]$, $0\le\mu^*/\lambda\le1/64$, any common $R\ge0$. Strict win if $4R^2\ne(2m+1)^2q_E$ at the Einstein onset $q_E$ for every integer $m\ge0$. At $(\lambda,\mu^*,R^2)=(2,1/32,404521/1250)$, equal masses at $u=1\pm1/1024$ tie Einstein at $q=962/625$. | certified |
| Estimates of the two-line threshold. | Floating-point phase scan on a grid of couplings and cutoff ratios; establishes no bound. | numerical |
| Sharpness of the zero-repulsion upper bound at fixed positive $\mu^*$ and common cutoff. | Not settled in general. | open |

Figure source: [`paper/figures/generate_figures.py`](paper/figures/generate_figures.py); values from Tables `tab:cex` and `tab:half` in `paper/main.tex`.

The DOIs and version below identify the public release (26 pages). The checked-in [candidate PDF](paper/main.pdf) has 28 pages and no DOI; [`BUILD.md`](BUILD.md) lists both hashes separately.

Davis Rens  
SuperMatics Inc.  
[ORCID 0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197)  
Version 2.0.0

Paper DOI: <https://doi.org/10.5281/zenodo.24416391>  
Replay supplement DOI: <https://doi.org/10.5281/zenodo.24416392>  
Source: <https://github.com/SuperMatics-Inc/coulomb-pseudopotential-einstein-optimality-ceiling>

Version 1 of the same records: paper <https://doi.org/10.5281/zenodo.24409773>, replay
supplement <https://doi.org/10.5281/zenodo.24409779>.

## What this repository contains

This working copy contains an unpublished readable-revision candidate in `paper/main.pdf` (28 pages, 317,898 bytes; SHA-256: `051d161da2763beb3d61ec3fc25240717e0b63430ed12ae94e0e87a35ae7430f`). The DOIs above identify the unchanged public Version 2 release.

The complete replay supplement for that public version includes the exact certificates behind every certified number in the paper, proof notes, the statement-to-source map, and the independent reviews of the reviewed text. [`CLAIMS.md`](CLAIMS.md) pins the public Version 2 line references and gives stable labels for finding the corresponding results in the candidate.

Version 2 certifies seven common-cutoff counterexamples: three above `mu*/lambda = 1/2`
and four below it. Table `tab:brackets` collects seven Einstein onset brackets: three
for the above-half comparisons and four additional reference cases at or below half.
Table `tab:anchors` gives four more Einstein onset brackets at or below half. A bracket
for Einstein alone does not establish that another spectrum beats it. The fixed-`k=1`
exclusion at `mu*/lambda = 1/2` is a separate seven-coupling result. The paper also
reports a direct-discretization cross-check and a numerical phase scan. The evidence
labels `PROVED`, `CERTIFIED`, `NUMERICAL` and `OPEN` are defined in public Version 2
Section 1 and in the candidate's “Results at a glance” table caption.

## What changed in Version 2

Version 2 adds Section 8.2 results and corrects the numerical phase table; it withdraws
nothing. No `PROVED` theorem and no `CERTIFIED` counterexample or bracket of Version 1
changed. The additions are Lemma `lem:realizable` (necessary conditions for a common
cutoff to realize an Einstein-optimality failure at a fixed-`k` crossing, and a sufficient
criterion for excluding that crossing), Corollary `cor:unrealizable` and
Table `tab:realizable` (the fixed-`k=1` Einstein crossing at `mu*/lambda = 1/2` is unrealizable under
a common cutoff at each of the seven certified couplings `lambda in {10, 20, 25, 35, 50, 65, 152}`;
the corollary makes no claim about other couplings), Lemma `lem:gb` (exact two-line difference kernel),
Theorem `thm:smallr` (the certified band `0 <= mu*/lambda <= 1/64` on `lambda in [3/10,3]` for all `R >= 0`
and the exact jump-cliff onset tie), Theorem `thm:d2` (the second-variation operator and the
local strict maximality criterion) and Corollary `cor:d2cert` (both operator inequalities
on the 33 slabs and across the 20 fixed-`k` onset brackets, without establishing global
common-cutoff optimality at the 20 benchmarks). For the reported rows at
`mu*/lambda = 1/2`, the numerical phase table updates `k_min` at `lambda = 10` (`1 -> 2`)
and `lambda = 20` (`1 -> 5`). The numerical equality `9 q_E^(1) = q_ph` occurs near
`lambda ≈ 9.85`, not the earlier `5.85`.
Version 2 is deposited as a new version of the Version 1 records, so both versions stay
citable.

**Errata for the public Version 2 text.** The fixed-$k=1$ unrealizability certificate covers the seven Einstein crossings listed above, not every $\lambda\ge10$. In the mechanism remark, the moment condition gives $u_1=(1-wu_2)/(1-w)$, not $u_1\approx1/(1-w)<1$. The low support is close to $1$ when $wu_2$ is small. In Lemma `lem:gb`, the two-line kernel weights are nonnegative on the closed parameter square and strictly positive except at $(t_1,t_2)=(0,0)$, where the operator is the positive bare diagonal. These corrections leave the stability conclusions and certificates unchanged.

The Version 2 introduction also reverses the exclusion inequality. In `cor:unrealizable`
and `tab:realizable`, the certified ordering is `9 q_E^(1) < q_ph`, with both sides in
dimensionless `q` units, not temperatures. This is the inequality used in the proof.

**Errata for the public Version 2 README and claims map.** The old README counted four
additional counterexamples at absolute `mu* = 1/2`; there are no such entries among the
seven certified common-cutoff counterexamples. The four below-half cases use
`mu*/lambda < 1/2` and have absolute `mu*` equal to `12.2522`, `12.48`, `13.09` and
`13.692`. The `records/mustar-half/` index referred to the ratio, not absolute `mu*`.
Lemma `lem:realizable` gives a pointwise iff for mask-window membership, not an iff for
onset realizability. Its competitor inequality applies when the higher onset is
witnessed on the same `k`-mask branch. [`CLAIMS.md`](CLAIMS.md) also corrects inherited
summaries: the Coulomb term has rank at most one and contributes to off-diagonal as well
as diagonal entries within the mask. Matching `R` is in addition to matching `lambda`,
`M` and `mu*`. The cone theorem orders eigenvalues at fixed `q`, not onsets in general.
The common-cutoff hot covers end at the exact upper zero-repulsion bracket endpoint,
not the onset or the displayed decimal. The ledger distinguishes exact inputs from rounded displays,
gives the exact fixture masses, and identifies the quoted direct onsets as Einstein's.
It restores the second-variation hypotheses and the fixed-mask certificate intervals,
separates the scan's estimates from exact witnesses and open threshold questions, and
corrects the affected source locators. Replay instructions now distinguish offline
verification from package installation, and specify driver-specific mutant diagnostics.
The released certificates are unchanged.

## Scope

Bounds are on the model quantity `T_lin`, the linear instability onset of the linearized
equations; never on a measured critical temperature, and no material or superconductor claim
is made. The Coulomb repulsion is pairing-only and does not enter the quasiparticle
renormalization. The folded identity and the analytic optimality regimes are proved; the
brackets, the fixed-mask exclusion audit, the small-repulsion band and the stated
second-variation positivity regimes are certified in exact arithmetic by independently
written verifiers and checked against guarded mutants. The phase table is finite-precision
data from tested configurations, not a threshold bound. `OPEN` marks what the paper
does not answer: Einstein optimality for `mu*/lambda <= 1/2` outside the settled regimes
is not known in general, and the exact threshold curve remains open.

## Peer review and disclosure

This preprint has not been peer reviewed. The paper states, and this record carries out,
its independence protocol: separate AI agents carried out the independent reviews, targeting
the certificate chain, the two independent verifiers in exact rational and exact integer
arithmetic, the proof notes and the manuscript text in separate passes; their reports are
deposited beside the text they reviewed (`records/common-cutoff-review/`,
`records/mustar-half/REVIEW.md`, `reviews/REVIEW.md`); the report on the Version 2 record and
manuscript is summarized by its verdict in `CLAIMS.md` Section 14. Every claim the
records make about a number in the paper is a claim about the bytes of the version released
here.

## Layout

| Path | Contents |
| :-- | :-- |
| `paper/` | Manuscript sources, figures and the unpublished candidate `main.pdf` |
| `CLAIMS.md` | statement-to-source map with evidence labels and version log |
| `BUILD.md` | the paper's build record, including the byte hashes of `paper/main.tex`, `paper/refs.bib` and `paper/main.pdf` |
| `CITATION.cff` | citation metadata for this version |
| `LICENSE` | licence statement for the deposit |
| `reviews/` | the independent reviews of the manuscript text and the repair log (`REVIEW.md`, `REVIEW-S8.md`, `FIX-S8b.md`); their diff bases are carried in the Version 1 deposit, not here |
| `C-LAMBDA/` | zero-repulsion bracket record, including the certified upper endpoints used for the common-cutoff hot covers (`brackets.json`, `RESULT.md`, `RIGOR.md`) |
| `records/common-cutoff/` | common-cutoff record: folded-form certificates, independent verifier, cross-check, adversarial probes, `CHECKS.txt` |
| `records/common-cutoff-review/` | the independent review of that record |
| `records/mustar-half/` | `mu*/lambda < 1/2` counterexamples and `mu*/lambda <= 1/2` Einstein anchors: hot/cold certificates, `phase_scan.py`, `CHECKS.txt`, and the record's own review and repair logs |
| `records/einstein-opt2/` | Version 2 record: `replay.py`, `independent.py`, `generate_bounds.py`, `bounds.json`, `SHA256SUMS`, `README.md` |
| `records/RESULT.md`, `records/RIGOR.md` | the joint result and rigor notes of the two Version 1 certificate records |
| `MANIFEST.sha256`, `ADMITTED.sha256` | SHA-256 for every tracked file except the two checksum lists |

## Replay

Python 3.12 with pinned dependencies: `numpy==2.5.5`, `scipy==1.18.1`, `mpmath==1.3.0`,
`sympy==1.14.0` (SymPy 1.14 requires mpmath below 1.4). Install the dependencies first,
then run the replay and cross-check commands from the checkout or unpacked archive root:

```
python -m pip install numpy==2.5.5 scipy==1.18.1 mpmath==1.3.0 sympy==1.14.0
```

```
(cd records/common-cutoff && python -B replay.py)
(cd records/common-cutoff && python -B independent.py)
(cd records/common-cutoff && python -B independent.py --selfcheck)
(cd records/common-cutoff && python -B independent.py --adversarial)
(cd records/common-cutoff && python -B structure.py --folded)
(cd records/common-cutoff && python -B crosscheck.py)

(cd records/mustar-half && python -B replay.py)
(cd records/mustar-half && python -B independent.py)
(cd records/mustar-half && python -B independent.py --selfcheck)
(cd records/mustar-half && python -B independent.py --adversarial)
(cd records/mustar-half && python -B structure.py)
(cd records/mustar-half && python -B phase_scan.py)

(cd records/einstein-opt2 && python -B replay.py)
(cd records/einstein-opt2 && python -B independent.py)
```

The replay and cross-check commands are expected to exit 0 on a correct tree. The
certificate verifiers check the stored `bounds.json` without rewriting it; the other
commands check identities, exercise the verifiers, or produce numerical cross-checks.
Version 1 guarded mutants use `replay.py --mutant NAME`, `independent.py --mutant NAME`,
`structure.py --mutant`, `structure.py --folded --mutant`, `crosscheck.py --mutant NAME`
and `phase_scan.py --mutant`. Each must exit 1 with its expected driver-specific refusal
diagnostic. `records/einstein-opt2/replay.py --mutants` and
`records/einstein-opt2/independent.py --mutants` run every mutant of that driver plus its
unmutated control and exit 0 only when each mutant is refused and the control passes;
`records/*/CHECKS.txt` lists every Version 1 mutant row with the exit code and the message
tail recorded when it was run, and `records/einstein-opt2/README.md` lists the fourteen
Version 2 mutants. Unlike the dependency installation, the replay and cross-check
commands run offline and do not write certificate files. An exit code 2 from a Version 1
mutant invalidates the test; the recorded runs returned no such code.

File integrity can be checked before replaying:

```
sha256sum -c MANIFEST.sha256
(cd records/einstein-opt2 && sha256sum -c SHA256SUMS)
```

## Continuous integration

`.github/workflows/ci.yml` runs on pushes, pull requests and manual dispatch:

- `tree`: verifies `MANIFEST.sha256` and `ADMITTED.sha256` on the committed tree, checks
  the release identifiers in `README.md`, `CITATION.cff`, `CLAIMS.md` and `BUILD.md`, and
  applies a forbidden-file policy: the repository root, `.github/` and `paper/` use
  allowlists, and no backup copy, release-process note, TeX build log, patch residue,
  archive or credential file may be tracked anywhere.
- `replay`: installs the pinned dependencies and runs `.github/replay.sh` on the checkout:
  every verifier, every self-test, every individual guarded mutant, the combined
  `--mutants` modes of the two Version 2 verifiers, and a certificate re-hash, exiting 0
  only when every expected message appeared and every mutant was refused.
- `archive`: unpacks `git archive HEAD` into a temporary directory, verifies
  `MANIFEST.sha256` on the unpacked bytes, and runs the same `.github/replay.sh` there, so
  the archive proves itself without the git checkout.
- `paper`: builds `paper/main.tex` with Tectonic at the pinned `SOURCE_DATE_EPOCH` and
  requires the rebuilt PDF to match the checked-in candidate byte for byte
  (`051d161da2763beb3d61ec3fc25240717e0b63430ed12ae94e0e87a35ae7430f`), with 28 pages,
  no overfull or underfull boxes, no undefined reference, the ORCID link, and the PDF
  prose and disclosure checks.

## Licence

The paper (`paper/`, `CLAIMS.md`, `BUILD.md`) is released under CC BY 4.0; the replay
supplement (the scripts under `records/` and `C-LAMBDA/`) is released under the Apache
License 2.0. See `LICENSE`.
