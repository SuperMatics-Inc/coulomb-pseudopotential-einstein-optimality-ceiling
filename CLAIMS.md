# CLAIMS - statement-to-source map for public Version 2

This map preserves the reviewed evidence and locators for the public Version 2 preprint
([DOI 10.5281/zenodo.24416391](https://doi.org/10.5281/zenodo.24416391)). Bare `main.tex`
line references in Sections 1 to 9 and the Version 2 log index `paper/main.tex` at commit
[`1d94d40f2b6ccddad9534cd6f4d7ff30e7eef62f`](https://github.com/SuperMatics-Inc/coulomb-pseudopotential-einstein-optimality-ceiling/blob/1d94d40f2b6ccddad9534cd6f4d7ff30e7eef62f/paper/main.tex)
(SHA-256 `0eb17fe0de77bb723bcec2233baf3edd752e77fb0c1d6a238d6cd93d56588894`),
not the [checked-in candidate](paper/main.tex). The delta-review table also gives public
Version 2 locations; the other earlier repair logs retain their historical locators.
Paths under `records/` and `C-LAMBDA/` are relative to the repository root.

### Finding the same material in the candidate

Search [`paper/main.tex`](paper/main.tex) for the stable `\label{...}` keys below and in
the statement rows. The candidate Overview (`sec:overview`) contains the evidence key
in the caption of `tab:overview` and the headline statements `cor:value`, `thm:cert`,
and `thm:half`. The corresponding arguments and datasets remain in the appendices.

| Section in the public Version 2 paper | Candidate location and detail labels |
| :-- | :-- |
| 1. The question and its position | Overview (`sec:overview`) and Appendix A (background) |
| 2. Model and common cutoff | Appendix B, `sec:model` |
| 3. Structural reduction | Appendix C, `sec:reduce` |
| 4. Dominance and positive repulsion | Appendix D, `sec:dom` |
| 5. Certified counterexamples above one half | Appendix E, `sec:cert`, `tab:cex` |
| 6. Certified brackets and calibration | Appendix F, `sec:brackets`, `tab:brackets` |
| 7. Direct cross-check | Appendix G, `sec:num`, `tab:direct` |
| 8.1. Certified counterexamples below one half | Appendix H.1, `sec:half:cert`, `tab:half`, `tab:anchors` |
| 8.2. Analytic regimes, realizability, small repulsion and second variation | Appendix H.2, `sec:half:proof`, `lem:realizable`, `cor:unrealizable`, `tab:realizable`, `lem:gb`, `thm:smallr` (tie: `eq:clifftie`), `thm:d2`, `cor:d2cert` |
| 8.3. Numerical phase data | Appendix H.3, `sec:half:num`, `tab:phase` |
| 9 and 10. Scope and open problems | Appendices I and J, `sec:not`, `sec:open` |

## 0. Label vocabulary used in the paper

The public Version 2 abstract names the four evidence labels, printed in small capitals.
Section 1 (`main.tex:128-131`) defines them:
`PROVED` (an argument is given in the paper), `CERTIFIED` (a finite exact computer
assisted certificate exists, verified by two independently written checkers), `NUMERICAL`
(float results that establish no bound), `OPEN` (no result). No statement in the paper is a
measurement, and no statement about any material is made.

**No row below is provisional.** Section 8 was written while its second exact verifier was
under repair and was flagged provisional in this file at that time; the repair landed
(`records/mustar-half/FIX.md`, `records/mustar-half/FIX-INDEP.md`) and an independent
re-review of the current bytes returned PASS (`records/mustar-half/REVIEW3.md:3`) with
`CERTIFIED` allowed for the four instances and the four anchors and `PROVED` for Lemma 1
and Theorems 1 to 5 (`records/mustar-half/REVIEW3.md:13-14`). In Version 2, Section 8.2
adds Lemma `lem:realizable` (`PROVED`), Corollary `cor:unrealizable` and Table
`tab:realizable` (`CERTIFIED`), Lemma `lem:gb` (`PROVED`), Theorem `thm:smallr`
(`CERTIFIED`), Theorem `thm:d2` (`PROVED`), and Corollary `cor:d2cert` (`CERTIFIED`),
following an independent review of the `records/einstein-opt2/` bytes (verdict PASS WITH
FIXES) and of the Version 2 manuscript, both of whose findings are applied. The PDF never
carried the provisional flag.

The reviewed label sets are `records/common-cutoff-review/REVIEW4.md:72-84` (§5, table
with the five rows and their labels, verdict PASS at `REVIEW4.md:4`),
`records/mustar-half/REVIEW3.md:11-15` (§1, table of final claim labels, verdict PASS
at `REVIEW3.md:3`), together with the independent review of the `records/einstein-opt2/`
bytes (verdict PASS WITH FIXES) and of the Version 2 manuscript, which use the same
`PROVED`, `CERTIFIED`, `NUMERICAL` labels as Section 8 below.

## 1. Model, conventions, and the common cutoff (§`sec:model`, `main.tex:154-226`)

| Paper statement | Source | Label | Provisional |
|---|---|---|---|
| Flat density of states, infinite band, isotropic even linear Migdal-Eliashberg pairing; pairing-only mask `mu* c_n c_m` on both indices; no Coulomb term in `Z`; strict cutoff; `omega_c` common to every spectrum compared | `records/common-cutoff/RIGOR.md:3-27` (§1) | model definition, as reviewed | no |
| `lambda`, `M`, `Omega_E=sqrt(M/lambda)`, `u=omega^2/Omega_E^2`, `dp=2 alpha^2F d omega/(lambda omega)` a probability measure with `int u dp = 1`; transfer weights `a_j`, `a_0=lambda` | `main.tex` (`eq:transfers`), `records/common-cutoff/RIGOR.md:3-16` | model definition | no |
| `mu* = mu/(1+mu ln(E_F/omega_c))` is the quantity a pairing-only subtraction stands for | classical strong-coupling normalization, as in `records/common-cutoff/RESULT.md:107-112` (Regime map) and the cited textbooks | interpretative, not used in any bound | no |
| Energies absolute, Matsubara frequencies `(2n+1) pi k_B T`; `k_B T_lin` is a model quantity | `records/common-cutoff/RIGOR.md:3-16` | definition | no |

## 2. Structural reduction (§`sec:reduce`, `main.tex:227-258`)

| Paper statement | Source | Label | Provisional |
|---|---|---|---|
| Theorem `thm:reduce`: rescaling gives `(lambda,R^2,mu*)` with `R=omega_c/Omega_E=omega_c sqrt(lambda/M)` and mask `(2i+1)^2 q < 4R^2`; spectra are compared at equal `lambda`, `M`, `mu*` and `R` | `main.tex:229-235`, `records/common-cutoff/RIGOR.md:28-38` (§2) | PROVED (`records/common-cutoff-review/REVIEW4.md:76`) | no |
| In the fixtures `sum_i lambda_i = lambda` and `sum_i lambda_i u_i = lambda`, so `M`, `Omega_E` and `R^2` coincide with Einstein's exactly | `records/common-cutoff/RIGOR.md:28-38`, `records/common-cutoff/RIGOR.md:325-330` (exact rationals, `structure.py`), `records/common-cutoff/fixtures.json` (`R2` fields) | PROVED | no |
| Exact rational confirmation over 400 random two-line spectra and six `r` values | `records/common-cutoff/RIGOR.md:40-62` (iii), `records/common-cutoff/CHECKS.txt` | PROVED + tool check | no |

## 3. Einstein dominance at zero repulsion (§`sec:dom`, `main.tex:259-310`)

| Paper statement | Source | Label | Provisional |
|---|---|---|---|
| Lemma `lem:jensen`: `a_r^E >= a_r` for every `q>0`, `r>=1`; equality for some `r>=1` iff the spectrum is the single line | `records/common-cutoff/RIGOR.md:40-62` (§3(ii), the Jensen step at line 52) | PROVED (`records/common-cutoff-review/REVIEW4.md:76`) | no |
| Lemma `lem:laplace` gives the zero-repulsion Laplacian identity on finitely supported vectors. From `eq:form`, with `chi_i=[i<k]`, the full form has diagonal `F_ii=d_i+2A_i-a_{2i+1}+2mu* chi_i` and off-diagonal `F_ij=-a_{\|i-j\|}-a_{i+j+1}+2mu* chi_i chi_j`. In the matrix split with diagonal `d_i+2A_i`, the Toeplitz part has zero diagonal (`a_0` cancels). The Rayleigh quotient identity is `eq:quotient`. | `main.tex` (`eq:form`, `eq:quotient`, `lem:laplace`, `prop:rank`); `records/common-cutoff/RIGOR.md:63-116`, `records/common-cutoff/CHECKS.txt` (120 exact trials) | PROVED (`records/common-cutoff-review/REVIEW4.md:76`) | no |
| `a_r = lambda int u/(u+qr^2) dp` for a two-line spectrum, with `u_1=(1-p u_2)/(1-p)` | `records/common-cutoff/RIGOR.md:56-62` (iii) | PROVED | no |
| The repulsion adds a positive semidefinite term of rank at most one, acting only along the masked indicator vector. It vanishes for `mu*=0` or an empty mask. | `main.tex` (`eq:form`, `prop:rank`), `records/common-cutoff/RIGOR.md:117-131` (§4, Coulomb block) | PROVED (`records/common-cutoff-review/REVIEW4.md:76`) | no |

## 4. Failure of entrywise dominance at positive `mu*` (§`sec:dom`, `main.tex:311-422`)

| Paper statement | Source | Label | Provisional |
|---|---|---|---|
| Proposition `prop:rank`: at fixed `q`, `mu*` and `R`, the repulsion adds the same positive semidefinite masked term to every zero-repulsion form. Entrywise dominance of the transfers alone does not imply ordering of the forms. | `records/common-cutoff/RIGOR.md:117-131` | PROVED (`records/common-cutoff-review/REVIEW4.md:76`) | no |
| Remark `rem:mech`: the zero-repulsion margin is spectrum dependent, so entrywise dominance of the phonon transfers alone does not settle optimality at `mu*>0` | `records/common-cutoff/RIGOR.md:336-358` (§7), `paper/main.tex` (`rem:mech`) | PROVED (mechanism) | no |
| Corollary `cor:value`: `k_B T_lin <= C(lambda) sqrt(M)` holds at every `mu*>=0`; the ceiling remains a bound, but Einstein is not universally optimal at positive repulsion | `records/common-cutoff/RIGOR.md:117-131` (rank-one term raises every form); the zero-repulsion ceiling is cited prior work, and the counterexamples are in §§5 and 8 of this map | PROVED (bound); CERTIFIED (failures of optimality) | no |
| Direct full-line values `lambda_max` `4.4033 -> 0.7556` (Einstein) against `3.2054 -> 1.0975` (mixture) at `q=1/200`, for `mu*=0` and `3/2` | `records/common-cutoff/RIGOR.md:132-134` | NUMERICAL (float, `crosscheck.py`) | no |
| Empty-mask observation: if `4R^2 < q_ph(lambda)`, then `F = F_0` on `(4R^2,q_ph(lambda))` and Einstein is indefinite arbitrarily close to `q_ph(lambda)` from below. Its onset stays at `q_ph(lambda)` for all `mu*>=0`, strictly above every non-Einstein onset. | `main.tex:386-394`; strict zero-repulsion optimality and ceiling from the cited prior work, the mask condition and positivity of the added Coulomb term | PROVED in the paper, not attributed to `records/common-cutoff-review/REVIEW4.md` | no |
| Large-`q` observation: `a_r <= lambda/(q r^2)`, hence `S_1 <= pi^2 lambda/(6q)`, and the difference part of `F` is bounded below by `-2 S_1 I`, giving `F >= (1-pi^2/12) I > 0` once `q >= 4 lambda` | derived in this paper; the same asymptotic stability statement appears as `records/mustar-half/RIGOR.md:77-131` (§3, asymptotic cutoff stability for `q >= 4 lambda`) | proved in the paper, elementary; the same statement is reviewed inside `records/mustar-half/RIGOR.md` §3 | no |

Note on the two observations: `records/common-cutoff-review/REVIEW4.md` does not list them, so they are **not**
presented as PROVED/CERTIFIED claims derived from that review. They are labelled
proved inside the paper. The separate statements `thm:nomask` and `thm:asym` give the
corresponding results used in Section 8.

## 5. Certified counterexamples (§`sec:cert`, `main.tex:423-558`)

| Paper statement | Source | Label | Provisional |
|---|---|---|---|
| Theorem `thm:cert` / Table `tab:cex`: three two-line spectra at `mu*/lambda = 2/3, 3/4, 1` that share `(lambda,M,mu*,omega_c)` with the Einstein line and have strictly larger `T_lin` | `records/common-cutoff/RESULT.md:26-28` (cases, `q_mix`, gains), `records/common-cutoff/RIGOR.md:309-335` (§6), `records/common-cutoff/bounds.json`, `records/common-cutoff/fixtures.json` | CERTIFIED (`records/common-cutoff-review/REVIEW4.md:78`, first half) | no |
| Einstein `q_E` brackets `[0.0083,0.0095]`, `[0.0009,0.003]`, `[129/500000,0.003]`; hot covers `[q_hi,q_ph^hi(lambda))`, where `q_ph^hi` is the exact certified upper endpoint of the zero-repulsion bracket, not the zero-repulsion onset `q_ph` | `records/common-cutoff/bounds.json`, `records/common-cutoff/RIGOR.md:309-335`, `records/common-cutoff/RESULT.md:26-28` | CERTIFIED (`records/common-cutoff-review/REVIEW4.md:78`) | no |
| `C_E` brackets `[0.00837140,0.00895615]`, `[0.00337618,0.00616405]`, `[0.00127820,0.00435864]`, rounded outward at eight decimals using `C_E=sqrt(q)/(2 pi sqrt(lambda))` at the exact rational endpoints of each `q_E` bracket | `main.tex:443-453`, `records/common-cutoff/bounds.json`, `records/common-cutoff/RESULT.md:26-28` | CERTIFIED (`records/common-cutoff-review/REVIEW4.md:78`) | no |
| Two-line spectra `590/599` at `u=1/10` with `9/599` at `60`; `4975/4998` at `2/25` with `23/4998` at `200`; `2475/2498` at `2/25` with `23/2498` at `100`; `sum p_i = 1`, `sum p_i u_i = 1` exactly | `records/common-cutoff/RIGOR.md:325-335`, `records/common-cutoff/fixtures.json` | CERTIFIED (`records/common-cutoff-review/REVIEW4.md:76-78`) | no |
| Temperature gain `sqrt(q_mix/q_hi)-1` is a lower bound on the gain, with the displayed values `>=2.59%`, `>=29.09%`, `>=82.57%` | computed here from the exact rationals `q_mix` and `q_hi` of `records/common-cutoff/bounds.json` and `records/common-cutoff/fixtures.json`; the rounded source figures are `2.6%, 29%, 83%` (`records/common-cutoff/RESULT.md:26-28`, `records/common-cutoff-review/REVIEW4.md:74`) | arithmetic consequence of the CERTIFIED brackets | no |
| Certification method: cold witness exact with no tail bound; hot cover by entrywise integer enclosure, diagonal radius penalty, Schur complement against a Gershgorin gap, exact residual with strict diagonal dominance; mask jump split points | `records/common-cutoff/RIGOR.md:139-215` (§5, enclosure at 201-215), `records/common-cutoff/CHECKS.txt:72-75` (573003 exact rational entry comparisons, radius slack up to 45239 integer units at scale 2**17), `records/common-cutoff/FIX2.md:290` | PROVED/CERTIFIED machinery, as reviewed | no |
| Two verifiers share no code and no formulation: different `pi` enclosures (Machin against `arctan 1/2 + arctan 1/3`), folded against unfolded | `records/common-cutoff/RIGOR.md:139-215`, `records/common-cutoff/CHECKS.txt` | CERTIFIED (`records/common-cutoff-review/REVIEW4.md:9-19`, `20-28`) | no |
| Nine mutants of the two exact verifiers (five in the first, four in the second), each with an unmutated control, each refused with an exit code and a message naming the statement | `records/common-cutoff/RIGOR.md:285-305` (mutant table), `records/common-cutoff/CHECKS.txt:19-30` (one row per mutant), `records/common-cutoff/FIX2.md:284-295` | CERTIFIED (`records/common-cutoff-review/REVIEW4.md:43-71`) | no |
| All 20 `CHECKS.txt` rows pass with their expected exit codes, no broken control | `records/common-cutoff/CHECKS.txt`, `records/common-cutoff-review/REVIEW4.md:43-71` | CERTIFIED | no |
| Receipt check: stored certificate fields recomputed and compared; a shaved `C_E` bracket is refused | `records/common-cutoff/RIGOR.md:165-215`, `records/common-cutoff/CHECKS.txt` | CERTIFIED | no |
| Box counts `19`, `36`, `37` and `10`, `12`, `14`, `11` for the seven hot covers (the second verifier's counts; `records/common-cutoff/bounds.json` stores the first verifier's own counts `18`, `36`, `37`, `10`, `18`, `14`, `11`, checked as a receipt) | `records/common-cutoff/CHECKS.txt` Note 2, `records/common-cutoff/RIGOR.md:309-335`, `records/common-cutoff/bounds.json` | CERTIFIED | no |

## 6. Certified brackets and the calibration (§`sec:brackets`, `main.tex:559-622`)

| Paper statement | Source | Label | Provisional |
|---|---|---|---|
| Table `tab:brackets`, seven Einstein `q_E` brackets and `C_E` brackets, four of them at `mu*/lambda <= 1/2` | `records/common-cutoff/RESULT.md:55-60`, `records/common-cutoff/bounds.json` | CERTIFIED (`records/common-cutoff-review/REVIEW4.md:78`) | no |
| `q_ph(lambda)` is the zero-repulsion Einstein onset of the fixed-`(lambda,M)` problem, and every spectrum is stable at `q >= q_ph` | definition in `main.tex:222-225`, Corollary `cor:value` and its proof | PROVED (from the reviewed zero-repulsion ceiling) | no |
| The hot covers in `tab:brackets` end at the exact `q_ph^hi(lambda) >= q_ph(lambda)`, where Corollary `cor:value` takes over without a gap. For `lambda=1,2,3,4,10` the table displays these endpoints outward as `0.518654`, `1.77000`, `3.07270`, `4.38414`, `12.2824`, respectively. The below-half record uses a separate hot-side handoff at `4 lambda`. | `main.tex:577-595`, `C-LAMBDA/brackets.json` (`q_numerators`, denominator `10^11`), `records/common-cutoff/RESULT.md:64-74,225-226`, `records/mustar-half/RIGOR.md:117-131` | CERTIFIED (covers); PROVED (handoffs) | no |
| At `lambda=1`, the zero-repulsion calibration uses exact endpoints `q in [0.51865242539,0.51865346269]`; the corresponding outward display is `C(1) in [0.11461945,0.11461957]`, distinct from the `mu*=1/10` anchor | `main.tex:612-616`, `records/common-cutoff/RESULT.md:64-70`, `C-LAMBDA/brackets.json` | CERTIFIED upstream (`records/common-cutoff-review/REVIEW4.md:80`) | no |
| At `lambda=1`, the `mu*=1/10` anchor A2 is strictly below the zero-repulsion value. The paper displays `C_E in [0.08832740,0.08868516]`; the record lists `[0.088327408,0.088685156]`. | `main.tex:581,603-605`, `records/common-cutoff/RESULT.md:64-70` | CERTIFIED | no |
| Lower ends of the certified `C(lambda)` displays are `0.1146194547`, `0.1610715064`, `0.1763847604` at `lambda=1,3,10` respectively; `C(lambda)` itself increases to the reported limit `C_inf=0.18272624777232952` (decimal display). | `main.tex:616-619`, `C-LAMBDA/RESULT.md:6,18,22,25`; limit constant from `univglue` (§`C_inf`) and `gamma` | PROVED (monotonicity); CERTIFIED upstream (brackets and limit constant) | no |

## 7. Direct-discretization cross-check (§`sec:num`, `main.tex:623-667`)

| Paper statement | Source | Label | Provisional |
|---|---|---|---|
| Table `tab:direct`: direct Einstein onsets `q=0.0083924335`, `0.00090451693`, `0.00025806035`, with `T_mix/T_E = 1.21, 2.92, 9.96` | `main.tex:646-650`, `records/common-cutoff/RESULT.md:130-134` | NUMERICAL (`records/common-cutoff-review/REVIEW4.md:82`) | no |
| Band doubling from `240` to `480` in the Matsubara index cutoff shifts `lambda_max` by at most `6.4e-5` and flips no sign | `records/common-cutoff/RIGOR.md:404-407` (§8 item 5) | NUMERICAL (`records/common-cutoff-review/REVIEW4.md:82`) | no |
| Small-`mu*` controls: Einstein `lambda_max` `1.0032` against mixture `0.1817` at `q=0.308`; `1.0058` against `0.4133` at `q=0.0112` | `records/common-cutoff/RESULT.md:135-136`, `records/common-cutoff/RIGOR.md:396-405` | NUMERICAL (`records/common-cutoff-review/REVIEW4.md:82`) | no |
| Direct even-sector eigenvalue agrees with the folded form to `4.4e-16` on all seven instances | `records/common-cutoff/RESULT.md:137-148` | NUMERICAL | no |

## 8. Below one half: certified instances, analytic regimes, numerical phase data (§`sec:half`, `main.tex:668-1543`)

Section 8 has three parts: the certified instances (`sec:half:cert`, `main.tex:696-840`), the
proved and certified analytic statements (`sec:half:proof`, `main.tex:841-1433`), and the numerical phase
data (`sec:half:num`, `main.tex:1434-1543`). Labels follow
`records/mustar-half/REVIEW3.md:13-14` (verdict PASS at `records/mustar-half/REVIEW3.md:3`) and
the independent review of the `records/einstein-opt2/` bytes (verdict PASS WITH FIXES, all
findings applied):
`CERTIFIED` for the four counterexamples, the four anchors, Corollary `cor:unrealizable` / Table `tab:realizable`,
Theorem `thm:smallr`, and Corollary `cor:d2cert`; `PROVED` for
Lemmas `lem:decomp`, `lem:realizable`, `lem:gb` and Theorems `thm:twodelta`, `thm:nomask`,
`thm:large`, `thm:cone`, `thm:asym`, `thm:d2`; `NUMERICAL` for the phase scans and
the direct values.

| Paper statement | Source | Label | Provisional |
|---|---|---|---|
| Theorem `thm:half` / Table `tab:half`: four rational two-line spectra at `mu*/lambda = 61261/128000`, `12/25`, `1309/2700`, `489/1000`, each sharing `(lambda,M,mu*,omega_c)` with the Einstein line, with certified margins `q_mix/q_hi >= 1.0476, 1.0379, 1.2171, 1.1893`, that is temperature gains `>= 2.353, 1.878, 10.326, 9.055` percent | `records/mustar-half/RESULT.md:23-30` (cases), `records/mustar-half/bounds.json`, `records/mustar-half/fixtures.json` | CERTIFIED (`records/mustar-half/REVIEW3.md:13`) | no |
| Outward displays of the `q_E` and `C_E` brackets: `[0.519,0.525]` / `[0.02266124,0.02279187]`; `[0.495,0.501]` / `[0.02196018,0.02209288]`; `[0.414,0.419]` / `[0.01970781,0.01982647]`; `[0.407,0.412]` / `[0.01918838,0.01930589]`. The `C_E` displays use eight decimals. | `records/mustar-half/bounds.json`, `records/mustar-half/RESULT.md:23-30`, `main.tex` (`tab:half`) | CERTIFIED (`records/mustar-half/REVIEW3.md:13`) | no |
| Exact low/high masses and supports, respectively: `(499975/499978,3/499978)` on `(22/25,20000)`; `(49995/49996,1/49996)` on `(4/5,10000)`; `(199900/199931,31/199931)` on `(69/100,2000)`; `(24975/24984,9/24984)` on `(16/25,1000)` | `records/mustar-half/fixtures.json`, `records/mustar-half/RESULT.md:23-30` (rounded masses) | CERTIFIED (`records/mustar-half/REVIEW3.md:13`) | no |
| Four Einstein anchors `anchor-l2-mu1-R3/2`, `anchor-l3-mu3/2-R2`, `anchor-l10-mu4-R3`, `anchor-l20-mu19/2-R5` at `mu*/lambda` `0.500`, `0.500`, `0.400`, `0.475`, with their `q_E` and `C_E` brackets | `records/mustar-half/RESULT.md:32-39`, `records/mustar-half/bounds.json` | CERTIFIED (`records/mustar-half/REVIEW3.md:13`) | no |
| Lemma `lem:decomp`: exact finite-support decomposition of the form into the free term, the masked rank-one term and the weight sum `sum_j a_j L_j` | `records/mustar-half/RIGOR.md:31` | PROVED (`records/mustar-half/REVIEW3.md:14`) | no |
| Theorem `thm:twodelta`: at fixed `(q,k,mu*)` the infimum of `lambda_min(F_p^(k)(q))` over `P_1` equals the infimum over two-line spectra, on the finitely supported form core | `records/mustar-half/RIGOR.md:53`, `records/mustar-half/RESULT.md:15` | PROVED (`records/mustar-half/REVIEW3.md:14`) | no |
| Theorem `thm:nomask`: whenever `4R^2 < q_E(lambda,0)`, the mask is empty on an open neighbourhood of `[q_E(lambda,0),inf)` and Einstein strictly maximizes `T_lin` for all `mu* >= 0`; strictness is needed, and the statement is conditional on the zero-repulsion ceiling theorem of `C-LAMBDA/RIGOR.md` | `records/mustar-half/RIGOR.md:60`, `records/mustar-half/RESULT.md:16` | PROVED (`records/mustar-half/REVIEW3.md:14`, conditional on the cited ceiling theorem) | no |
| Theorem `thm:large`: at fixed `R>0`, `lambda >= 4R^2+1` implies `q_ph(lambda) > lambda-1 >= 4R^2`, hence strict Einstein optimality for every `mu*>=0` by `thm:nomask`, with its zero-repulsion ceiling assumption | `records/mustar-half/RIGOR.md:66`, `main.tex` (`thm:large`) | PROVED (`records/mustar-half/REVIEW3.md:14`) | no |
| Theorem `thm:cone`: for `p != delta_1` on the single-mode window `4R^2/9 <= q < 4R^2`, `mu* <= 1+a_1(q;p)` gives a simple ground state with `h*_0 >= h*_1 > h*_2 > ... > 0` and `L_j(h*) < 0` for all `j>=1`. The first inequality is strict if `mu* < 1+a_1(q;p)`. The Einstein lowest eigenvalue is strictly smaller at that `q`; this is pointwise comparison, not an onset result. The hypothesis holds for `mu* <= 1` and for `lambda <= 2` throughout `mu*/lambda <= 1/2`. | `main.tex:976-992`, `records/mustar-half/RIGOR.md:81-115`, `records/mustar-half/RESULT.md:17` | PROVED (`records/mustar-half/REVIEW3.md:14`) | no |
| Numerical fixed-`k=1` example outside the cone guarantee: at `lambda=152`, `mu*=76`, `q=4.33295`, a two-line spectrum on `(1e-5,17.5)` has `lambda_min = -6.717e-5`. The Einstein ground state already fails `h*_0 >= h*_1` at `lambda=20`, `mu*=10`, `q_E^(1)=1.86444`. | `main.tex:1465`, `records/mustar-half/RESULT.md:18,66,70` | NUMERICAL (`records/mustar-half/REVIEW3.md:15`) | no |
| Theorem `thm:asym`: for every `lambda>0`, `mu*>=0`, `R>0` and `p`, `q >= 4 lambda` gives `F_p >= (1-pi^2/12) I`, the hot-side handoff `q_asym = 4 lambda` | `records/mustar-half/RIGOR.md:117-131` | PROVED (`records/mustar-half/REVIEW3.md:14`) | no |
| Structural checker: exact verification of the cone pairing difference, the modified diagonal ordering, Theorem `thm:large` and Lemma `lem:decomp` on the probes, with three guarded negative controls refused | `records/mustar-half/RIGOR.md:168-177`, `records/mustar-half/CHECKS.txt` | PROVED machinery, as reviewed (`records/mustar-half/REVIEW3.md:14`) | no |
| Two independent exact verifiers certify all eight instances (folded full-line cold form with a Schur-complement tail against unfolded with a Cauchy-Schwarz per-row tail, Machin against Hutton `pi`); thirteen mutants (five in `replay.py`, eight in `independent.py`) are refused with their controls passing; self-check and adversarial probes pass | `records/mustar-half/FIX-INDEP.md:3-4,63-66`, `records/mustar-half/REVIEW3.md:5,13,76`, `records/mustar-half/CHECKS.txt` | CERTIFIED (`records/mustar-half/REVIEW3.md:13`) | no |
| Unstable `q_mix` `0.55, 0.52, 0.51, 0.49`, gains `>=2.353%`, `>=1.878%`, `>=10.326%`, `>=9.055%` as the exact arithmetic of each certified bracket pair | `records/mustar-half/RESULT.md:23-30`, `records/mustar-half/bounds.json` | CERTIFIED bracket arithmetic (`records/mustar-half/REVIEW3.md:13`) | no |
| Direct `T_mix/T_E` `1.03295`, `1.02446`, `1.16047`, `1.18148` on a 600-point window | `records/mustar-half/RESULT.md:23-30` (column "True `T_mix/T_E`", `N=600`), `records/mustar-half/REVIEW3.md:15` | NUMERICAL (`records/mustar-half/REVIEW3.md:15`) | no |
| Lemma `lem:realizable`: necessary conditions for a common cutoff to realize failure of Einstein optimality at a fixed-`k` crossing (`k>=1`). The pointwise mask-window iff gives `(2k-1)^2 q_E^(k) < 4R^2 <= (2k+1)^2 q_E^(k)`, with strict upper inequality if the mask remains `k` immediately to the left. Einstein cannot be preempted at higher `q`, including on lower masks. If the competitor's higher onset is witnessed on the same `k`-mask branch, then `q_p^(k) < 4R^2/(2k-1)^2`. Necessarily `(2k+1)^2 q_E^(k) >= q_ph(lambda)`; the strict reverse inequality is sufficient to exclude the crossing for every common `R>0`. | `main.tex:1074-1124` | PROVED | no |
| Corollary `cor:unrealizable` / Table `tab:realizable`: certified strict separation `9 q_E^(1)(lambda,lambda/2) < 9 q_1^hot(lambda) < q_0^cold(lambda) < q_ph(lambda)` for all `lambda in {10,20,25,35,50,65,152}` (`171` rational boxes) and certification of the `lambda=152`, `mu*=76` fixed-`k=1` witness (`theta=33333/583333`, `q_test=8671/2000`, `66` boxes) as genuine at fixed `k=1` yet unrealizable under any common cutoff `R>0` | `main.tex:1147-1190`, `records/einstein-opt2/bounds.json` (`realizability_audit`) | CERTIFIED | no |
| Lemma `lem:gb`: exact two-line difference kernel `B_j(q;t_1,t_2)` and affine decomposition `F_{p_2}^(k)(q) = (1-eta) F_{delta_1}^(k)(q) + eta (G_B^(0)(lambda;q,t_1,t_2) + 2 mu* chi_k chi_k^T)` with `0 <= b_{GB,j} < lambda/(q j^2)` on `[0,1]^2`, zero only at `(0,0)` | `paper/main.tex` (`lem:gb`), [endpoint erratum](README.md#what-changed-in-version-2) | PROVED | no |
| Theorem `thm:smallr`: for `lambda in [3/10,3]`, `0<=mu*<=lambda/64`, any common `R>=0` and `p != delta_1` in `P_1`, Einstein has an onset at least as high as `p`, strictly higher off a mask jump; the competitor form is positive definite at and above Einstein's onset. The band uses `2,361` rational boxes across `33` slabs. At `(lambda,mu*,R^2)=(2,1/32,404521/1250)`, the two-line spectrum with equal masses at `u=1±1/1024` ties Einstein at `q=962/625`. The tie audit uses `36` hot boxes, `18` per spectrum across masks `14,...,6` on `[962/625,8]`, and cold vectors on mask `15` just below the jump. | `main.tex:1248-1275,1298-1306`, `records/einstein-opt2/README.md:77-98`, `records/einstein-opt2/bounds.json` (`target2_r0_1over64`, `jump_cliff_obstruction`) | CERTIFIED | no |
| Theorem `thm:d2`: exact second variation for spectra with finite variance and finite `int u^(-1) abs(u-1)^3 dp`, and derivative operator `D_1(lambda,q)`. The sufficient criterion for a strictly lower onset of every sufficiently narrowly supported non-Einstein spectrum requires (1) the Einstein onset `q_E` is off a mask jump, (2) for every `eta>0`, `inf_{q>=q_E+eta} lambda_min(F_E^(k(q,R))(q)) > 0`, and (3) both `F_E^(k)(q_E)+D_2(lambda,q_E)` and `F_E^(k)(q_E)+D_1(lambda,q_E)` are positive definite. | `main.tex:1309-1364` | PROVED | no |
| Corollary `cor:d2cert`: both `F_E^(k)(q)+D_2(lambda,q)` and `F_E^(k)(q)+D_1(lambda,q)` are positive definite on all `33` coupling slabs of `[3/10,3]` for `0<=mu*<=lambda/64`, `R>=0`, `k>=0` and `q>=q_*^(s)` (`383` boxes: `266` for `D_2`, `117` for `D_1`, then `thm:asym`). The two inequalities also hold over each whole certified interval `[q_lo,q_hi]` around `q_E^(k)` for the `20` pairs `(k,lambda) in {1,2,3,4} x {1/2,1,2,5,10}` at `mu*/lambda=1/2` (`20` boxes per operator). The `352` additional boxes certify the Einstein hot side of those brackets, not global upper non-degeneracy under a common cutoff. The pair `(1,10)` is only a fixed-mask result; the other `19` pass the necessary test `(2k+1)^2 q_E^(k) > q_ph(lambda)` without establishing realizability. | `main.tex:1390-1415`, `records/einstein-opt2/README.md:99-114`, `records/einstein-opt2/bounds.json` | CERTIFIED | no |
| Third pair of independent exact verifiers (`records/einstein-opt2/replay.py` and `records/einstein-opt2/independent.py`) with `14` guarded mutants (`8` in `replay.py` and `6` in `independent.py`) all exiting `1` | `records/einstein-opt2/replay.py`, `records/einstein-opt2/independent.py`, `records/einstein-opt2/README.md` | CERTIFIED | no |
| Phase data: no scanned entry falls below `mu*/lambda=1/2` for tested `lambda<25.55` or tested `k in {0,1,2,3,4}`. The estimated `k=5` window is `lambda in [25.55,34.0]`, `omega_c/Omega_E in [3.2,3.6]`, with `r_min ≈ 0.4785` near `lambda≈25.58`, `omega_c/Omega_E≈3.36`. The numerical crossing `9 q_E^(1)=q_ph` occurs near `lambda≈9.85`. For the rounded half-threshold rows, `k_min` reports the lowest nonempty mask at that ratio: the public table changes `1 -> 2` at `lambda=10` and `1 -> 5` at `lambda=20` relative to the record. The scan does not certify those minima or the window boundaries. | `records/mustar-half/RESULT.md:11,19-21,41-57`, `main.tex:1445-1465,1468-1522` | NUMERICAL | no |

## 9. What is not claimed (§`sec:not`, `main.tex:1544-1588`) and open problems (§`sec:open`, `main.tex:1589-1631`)

| Paper statement | Source | Label | Provisional |
|---|---|---|---|
| Outside the settled regimes, Einstein optimality for `mu*/lambda<=1/2` remains open, including uniform positive small-repulsion bands as `lambda` tends to zero or infinity. The exact threshold curve and the full extent of the sub-half failure region are open; `1/2` is not a universal threshold. | `main.tex:1592-1618`; four certified failures in `tab:half` | OPEN (remaining regimes and curve); CERTIFIED (four failures) | no |
| The critical coupling, location and minimum of the `k=5` window are numerically estimated. The float64 fixed-`k=1` example at `lambda=152`, `q=4.33295` is separate from the exact witness at `q_test=8671/2000`; the latter certifies fixed-mask failure, and `cor:unrealizable` excludes that Einstein crossing for every common `R>0`. | `records/mustar-half/RESULT.md:19-21,66,70,75`, `main.tex:1147-1164,1455-1465,1603-1611` | NUMERICAL / CERTIFIED | no |
| No measured `T_c`, material prediction, or priority claim. Other Coulomb kernels are outside the optimizer comparison; the ceiling argument only needs a positive semidefinite pairing-only addition to the folded stability form. | `main.tex:1544-1575,1619-1623` | scope | no |
| Rens arXiv:2611.20496 Thms 3, 4, 6 and Kondratev Prop. 1 are zero-Coulomb results and do not settle the positive-`mu*` question | `records/common-cutoff/RIGOR.md:408-410` (§8 item 6) | prior-work scope | no |

## 10. Deviations and repair log for Version 1

1. `records/common-cutoff-review/REVIEW4.md:88` P3 nit 1 (reversed enclosure direction) is written correctly here:
   `main.tex:460-462` states `C - R <= 2^17 F_ij <= C + R` for every off-diagonal entry,
   matching the code direction `(base-radius)[off] <= lower[off] <= upper[off] <=
   (base+radius)[off]`.
2. `records/common-cutoff-review/REVIEW4.md:89` P3 nit 2 (the factor 2.6/4.3/7 discrepancy attributed to a `(u,p)`
   unpack swap) is not repeated: the paper never attributes that discrepancy to a swap.
   The only swap mentioned (`main.tex:519-522`) is the mutant that must be refused.
3. Rounded source figures "at least 2.6, 29, 83 percent" (`records/common-cutoff/RESULT.md:26-28`,
   `records/common-cutoff-review/REVIEW4.md:74`) are printed as the exact floors `2.59`, `29.09`, `82.57` percent,
   because `sqrt(q_mix/q_hi)-1` evaluates to `2.597835%`, `29.099445%`, `82.574186%`;
   the same treatment is applied to the four sub-half gains.
4. The sharp scalar constant `C_inf = 0.18272624777232952` is cited to `univglue`
   (addendum `anisosharp` states the same value), not to `optimum`: the released
   bibliography of the coupled-branch papers gives `optimum` the coefficient
   `sqrt(377/250)/(2pi)` approximately `0.19544330695` and imports `C_inf` from the
   scalar ceiling (`refs.bib`, entries `finite`, `predecessor`). All DOI and title pairs
   are copied from those released bibliographies.
5. The two elementary observations of §`sec:dom` (empty mask, large `q`) are derived in
   the paper and are not part of the reviewed label set; see the note in §4 above.
6. The sub-half section was first written while the second exact verifier was under repair,
   with a provisional flag in this file and a REJECT verdict for `CERTIFIED`
   (`records/mustar-half/REVIEW.md:3`). `records/mustar-half/FIX.md` and
   `records/mustar-half/FIX-INDEP.md` then landed, `records/mustar-half/REVIEW3.md:3`
   returned PASS, and Section 8 was upgraded to the labels `REVIEW3.md:13-14` allows,
   with the phase data left NUMERICAL.

## 11. Preprint review fixes (independent review of the Version 1 manuscript, verdict PASS-WITH-FIXES)

The Version 1 pre-fix manuscript copy and its statement-map copy are not part of this
release tree; the released Version 1 bytes are the archived artifact of preprint Version 1.
Nothing in the independent review was edited.

| Finding | Severity | Change | Location |
|---|---|---|---|
| F1 | P0 | the onset was defined as a supremum over stable temperatures; it is now `k_B T_lin = sup{k_B T : F not >= 0}`, consistent with the following sentence | `main.tex:205` |
| F2 | P0 | the extraneous `sqrt(lambda)` is removed from Corollary `cor:value`; the ceiling is `C(lambda) sqrt(M) <= C_inf sqrt(M)` | `main.tex:327` |
| F3 | P0 | replaced inward rounding of the seven `C_E` displays with eight-decimal outward rounding after converting the exact rational `q_E` endpoints with `C_E=sqrt(q)/(2 pi sqrt(lambda))` | Version 1 Tables `tab:cex`, `tab:brackets` and calibration prose, this file §§5 and 6 |
| F4 | P1 | E1 decimal weights corrected to `0.984975` at `0.1` and `0.015025` at `60` (exact `590/599` and `9/599`) | `main.tex:438` |
| F5 | P1 | replaced the width-based obstruction with the opposite dependence of diagonal and off-diagonal entries on the phonon transfers. The displayed off-diagonal `-a_{\|i-j\|}-a_{i+j+1}` is the phonon part; the full masked entry also includes `2mu* [i<k][j<k]`. | historical `main.tex:340-348`; full matrix from `eq:form` |
| F6 | P1 | the empty-mask argument no longer invokes the rank-one term, which is positive semidefinite and cannot preserve indefiniteness; it uses the empty mask on the open interval `(4R^2, q_ph(lambda))` | `main.tex:383-387` |
| F7 | P1 | all process language is removed from the PDF: `provisional`, `currently sound`, `is being finished`, `expected to be replaced or withdrawn`, `upgrade or replace`, and the truncation wording | `main.tex` throughout |
| F8 | P2 | the `tab:brackets` caption distinguishes the outwardly rounded printed endpoints from the exact `q_ph^hi(lambda) >= q_ph(lambda)` at which the ceiling takes over without a gap | Version 1 `tab:brackets`; this file §6 |
| F9 | P2 | the normal diagonal is dimensionless: `D_n = Z_n abs(omega_n)/(pi k_B T) = abs(2n+1) + a_0 + 2 sum_{j=1}^{i(n)} a_j` | historical `main.tex:182`; public Version 2 `main.tex:189` |
| F10 | P2 | this file only: empty-mask row (§4), folded matrix identity (§3), box-count citation moved to `CHECKS.txt` Note 2 with the stored first-verifier counts recorded (§5), `C_E` row (§5), hot-endpoint row (§6), one-verifier row (§8), every section line range renumbered, and §0 restated | this file |
| F11 | P3 | `Migdal--Eliashberg` on the last open-problem item, and Table `tab:brackets` names `E1, E2, E3` and `A1, A2, A3, A4` instead of "the rows above them" | `main.tex:587`, `main.tex:794` |
| P12 (`records/common-cutoff-review/REVIEW4.md` §6 item 1) | P3 | the enclosure direction is stated as soundness requires it, `C_ij - R_ij <= F_ij(q_lo)` and `F_ij(q_hi) <= C_ij + R_ij`, with the monotonicity of the off-diagonal entries in `q` supplying the direction | `main.tex:505-507` |
| P13 (`records/common-cutoff-review/REVIEW4.md` §6 item 2) | P3 | the mirror term is described as automatic in any discretization that spans the negative Matsubara axis, and the earlier `2.6` to `7` disagreement is attributed to four defects of the earlier direct implementation (bosonic frequencies, a doubled `lambda`, a wrong normal diagonal, an unsymmetrized kernel), not to a weight-position unpacking | `main.tex:300-303`, `main.tex:628-632` |

## 12. Second repair round (after the Version 1 section 8 upgrade)

1. Section 8 gained the analytic subsection and the certified labels of
   `records/mustar-half/REVIEW3.md:13-14` (§10 item 6), and the whole section states its
   evidence standard once.
2. Every entry of Table `tab:phase` was verified against `records/mustar-half/RESULT.md:45-58`
   with a comparison script that normalizes the typesetting only.
3. The caption and the readings of Table `tab:phase` were rewritten so that the meaning of
   the `infinity` cells, of the rows whose infimum reads one half, and of the mask-count
   column match what the scan computes.
4. `r_min` is quoted at the coupling of the source's finer estimate, `lambda ≈ 25.58`
   (`records/mustar-half/RESULT.md:19-21`), with `lambda = 25.6` kept in Table `tab:half`
   where it is the certified row (`records/mustar-half/RESULT.md:27`).

## 13. Third round (section 8 delta review, verdict PASS-WITH-FIXES, zero P0 and zero P1)

| Item | Change | Location |
|---|---|---|
| D1 | the first verifier's hot head size is `n = 240`, not `m = 200`; only the second verifier uses `m = 200` (`records/mustar-half/fixtures.json`, `replay.py` head build) | Section 8.1 (`main.tex:755-760`) |
| D2 | the four second-verifier margins are stated to be in that verifier's `2^22`-scaled integer units with a strictly positive integer Gershgorin gap, and the rejected entrywise-bound witness states that both quadratic forms are on that same scale (`records/mustar-half/CHECKS.txt:26`) | Section 8.1 (`main.tex:769-775`, `main.tex:790-794`) |
| D3 | the Section 8.1 command count is twenty-one, not twenty (`records/mustar-half/CHECKS.txt`); only the structural checker has a combined-mutant mode, and the self-test loses its unfounded ordinal | Section 8.1 (`main.tex:783-787`, `main.tex:798-804`) |
| D4 | the abstract attributes the sub-one-half certificates to the second pair of exact verifiers in the same two roles; Section 9 item 4 reads `above and below one half`; Theorem `thm:large` is recorded as inheriting the zero-repulsion dependency of Theorem `thm:nomask` | Abstract (`main.tex:51-53`), Section 9 item 4 (`main.tex:1568-1571`), and the dependency in Section 8.2 and Section 9 item 6 (`main.tex:849-852`, `main.tex:1580-1582`) |

## 14. Version 2 (`records/einstein-opt2/` integration)

The released Version 1 manuscript has sha256
`3e18408a59fc3f8c2c42ed257d3638fb874ec67f6eea03c7aedba287ea8f8d9e`.
The independent review of the Version 2 replay record returned `PASS WITH FIXES` (see
Section 0 of this map). The replay-record and manuscript review findings were applied;
the manuscript fixes are listed in Section 15 of this map. Version 2 adds:

1. A "Changes in version 2" paragraph in Section 1 (`main.tex:133-152`) stating what was
   added, what was corrected in the numerical phase table, the Version 1 DOIs
   (`10.5281/zenodo.24409773` and `10.5281/zenodo.24409779`), and that no `PROVED` theorem
   or `CERTIFIED` table of Version 1 changed.
2. Lemma `lem:realizable` (`PROVED`), Corollary `cor:unrealizable` (`CERTIFIED`), and
   Table `tab:realizable` (`CERTIFIED`) in Section 8.2 (`main.tex:1074-1190`) give
   necessary conditions for a common cutoff `R` to realize failure at a fixed-`k` crossing
   and a sufficient exclusion criterion, not a converse. The audit certifies
   `9 q_E^(1) < q_ph(lambda)` for `lambda in {10,20,25,35,50,65,152}` at
   `mu*/lambda = 1/2`.
3. Section 8.2 (`main.tex:1196-1433`) adds the two-line decomposition (`lem:gb`, `PROVED`),
   the certified small-repulsion band (`thm:smallr`, `0 <= mu* <= lambda/64` for
   `lambda in [3/10,3]` and all `R >= 0`), and the exact jump-cliff onset tie at
   `lambda=2, mu*=1/32, q_cliff=962/625, 4R^2=29^2 q_cliff`. It also adds the sufficient
   second-variation criterion (`thm:d2`, `PROVED`) and certifies both operator inequalities
   with `D_2` and `D_1` on the `33` slabs and across all `20` whole fixed-`k` onset
   brackets (`cor:d2cert`, `CERTIFIED`).
4. The numerical Section 8.3 reading (3) and the `k_min` column of Table `tab:phase`
   distinguish the two cases; relative to the underlying record, the reported mask
   counts change at `lambda=10` (`1 -> 2`) and `lambda=20` (`1 -> 5`)
   (`main.tex:1465,1488-1491,1514-1520`).

## 15. Version 2 pre-release review fixes (independent review of the Version 2 manuscript)

The pre-fix Version 2 manuscript copy, its statement-map copy, its build record and its
supplement README are not part of this release tree. Nothing in the independent review was
edited.

| Finding | Severity | Change | Location after fix |
|---|---|---|---|
| P1-1 | P1 | restored necessary conditions in `lem:realizable`(ii): mask-window containment, no Einstein preemption at larger `q`, and `q_p^(k) < 4R^2/(2k-1)^2` when the competitor's higher onset is witnessed on the same `k` branch. The mask count `k(q,R)` is right-continuous in `q` and left-continuous in `R^2`. The iff describes pointwise mask-window membership only. | `main.tex:1074-1124` |
| P1-2 | P1 | inserted the exact moment weight `theta = (1-u_1)/(u_2-u_1) = 33333/583333`, replacing `19999/174990`, which does not give unit first moment for the stated supports | `main.tex:1157-1159` |
| P1-3 | P1 | restored all three hypotheses of `thm:d2`: an off-jump Einstein onset, a uniformly positive Einstein upper branch away from `q_E` as quantified in the theorem, and both strict operator inequalities at `q_E`. Split the analytic criterion (`PROVED`) from `cor:d2cert` (`CERTIFIED`). The fixed-mask benchmarks certify local operator positivity on each whole onset bracket, not global upper non-degeneracy under a common cutoff. | `main.tex:1309-1415`, this file §8 |
| P1-4 | P1 | corrected the numerical crossing of `9 q_E^(1)(lambda,lambda/2) = q_ph(lambda)` from `5.85` to about `9.85`; the exact endpoint ratio at `lambda=10` is `q_0^cold/(9 q_1^hot) = 122818/122229 > 1`, certifying exclusion of `k=1` there. The phase table reports `k_min=2` at `lambda=10`. | `main.tex:1175,1465,1488-1489,1514-1520` |
| P1-5 | P1 | rewrote `records/einstein-opt2/README.md` so every theorem number (`Lemma 8.8`, `Corollary 8.9`, `Table 6`, `Lemma 8.10`, `Theorem 8.11`, `Theorem 8.12`, `Corollary 8.13`, `Table 7`), box count (`171 + 66`, `2,361`, `18 + 18`, `352 + 20 + 20`, `266 + 117`), CLI flag (`--mutants`, `--mutant <name>`, `--bounds <path>`) and mutant list (`8` in `replay.py`, `6` in `independent.py`) matches `bounds.json`, the scripts, and `main.pdf`; regenerated `records/einstein-opt2/SHA256SUMS` | `records/einstein-opt2/README.md`, `records/einstein-opt2/SHA256SUMS` |
| P1-6 | P1 | bundled the drivers and inputs for the paper's three certificate records: `records/common-cutoff/` and `records/mustar-half/` from Version 1, plus the Version 2 record `records/einstein-opt2/`. The bundled `C-LAMBDA/` inputs include the needed calibration brackets, not the upstream drivers cited in that record. | `C-LAMBDA/`, `records/common-cutoff/`, `records/mustar-half/`, `records/einstein-opt2/`, `MANIFEST.sha256` |
| P2-1 | P2 | added the Version 1 DOIs (`10.5281/zenodo.24409773` and `10.5281/zenodo.24409779`) in Section 1 (`Changes in version 2`) | `main.tex:133-135` |
| P2-2 | P2 | updated Section 9 (`sec:not`) and Section 10 (`sec:open`) to reflect Version 2's proved and certified results (`lem:realizable`, `cor:unrealizable`, `lem:gb`, `thm:smallr`, `thm:d2`, `cor:d2cert`) and the settled `r_*(lambda,R) >= 1/64` lower bound on `lambda in [3/10,3]` | Sections 9 and 10 (`main.tex:1544-1631`) |
| P2-3 | P2 | sanitized all private working-tree paths and lane names in `BUILD.md` and `CLAIMS.md` to repository-relative paths | `BUILD.md`, `CLAIMS.md` |
| P3-1 | P3 | defined `b_{eff,2,j} = lambda(1+x+x^2)/(1+x)^3` and `b_{eff,1,j} = lambda/(1+x)^2` (with `x = q j^2`) explicitly in the proof of Corollary `cor:d2cert` | `main.tex:1417-1426` |
| P3-2 | P3 | reduced the unreduced fractions in Corollary `cor:unrealizable` and Table `tab:realizable` (`8671/2000`, `81253/1250`, `49863/250`) to match `bounds.json` | `main.tex:1159,1179,1181` |
| P3-3 | P3 | pinned `SOURCE_DATE_EPOCH=1795132800` in `BUILD.md` and rebuilt `main.pdf` deterministically | `BUILD.md:12,33`, `main.pdf` |

Build of Version 2 after all findings of both independent reviews: from-scratch Tectonic
with `SOURCE_DATE_EPOCH=1795132800`, exit `0`, 26 pages, `0` overfull, `0` underfull, `0`
undefined references or citations, `0` LaTeX warnings in `main.log`, `0` em dashes, `0`
forbidden tokens in `main.tex` or `main.pdf`. The only change to the reviewed bytes after
the re-review is the restoration of the `\bottomrule` that closes Table 6
(`tab:realizable`), recorded in `BUILD.md`. Bytes:
`main.tex` sha256 `0eb17fe0de77bb723bcec2233baf3edd752e77fb0c1d6a238d6cd93d56588894`,
`refs.bib` sha256 `9d56e7292d499f044b6eaf12df61ea7aec5cf216b2f2995b873a1667f4264cd2`,
`main.pdf` sha256 `9d3bd9975260cc255a6f1b30dd56d018ae6e5afbaaa6b4cee5c24f5387a3bb55`.
