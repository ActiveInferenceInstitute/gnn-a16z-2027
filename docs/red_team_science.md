# Red-team audit: scientific and statistical claims

**Audited commit:** `731ffb4` (“v2: refresh interoperability on refined models, docs, and final README”), branch `v3/rt-science`.
**Audit date:** 2026-12-24.
**Objects inspected:** `README.md`, `AGENTS.md`, `docs/claims_and_limits.md`, `docs/v2_active_inference_refinement.md`, `docs/active_inference_metrics.md`, `docs/interoperability.md`, `docs/corpus_audit.md`, `evidence/active_inference_summary.json`, `evidence/baseline_v1_active_inference.json`, `evidence/summary.json`, `evidence/interop_results.json`, `evidence/models/M01/simulation.json` plus all 46 `extracted.json`/`simulation.json` pairs, `manuscript/gnn-a16z-2027.md`, the LaTeX/PDF text, `src/gnn_a16z_2027/active_inference.py`, `src/gnn_a16z_2027/interop.py`, and the v1 models at `79bd4fa`.

## Overall verdict

**PASS WITH MAJOR REVISIONS.** The artifacts are real, the provenance checks out, the Active Inference formulas are correctly implemented, and the central structural claim — that the refined models have genuinely state-dependent optimal actions — survives independent testing. But the manuscript’s headline quantitative claims are **seed-0 in-sample results presented as model properties**, the “four quality gates” are not four independent quality criteria, and the payoff trade-off is stated in units that are not comparable across versions. The paper is honest in its limitations and documentation; the abstract, results, and conclusion do not consistently carry that honesty.

### Top five risks

1. **The 46/46 gate result is selected on seed 0 and does not generalize.** Re-running the committed models on seeds 0–4 shows 13/46 models fail the gates on at least one held-out seed; only 33/46 pass all five; 22/184 model-seed runs fail. Seed 0 is the most favorable seed (lowest maximum-action share for 23/46 models; binomial tail ≈ 5 × 10⁻⁶ under exchangeability). The reported “0/26/20” action distribution is `4/32/10` at seed 4.
2. **The “traded away single-minded payoff” comparison mixes behavioral change with a change of units.** About 70% of the raw mean preference-gain drop is attributable to rescaling `C`; preference gain and chosen EU are in model-specific arbitrary nats. A scale-free comparison still shows a real but smaller trade-off (normalized preference gain 0.253 → 0.209; 36/46 down, 10 up). The direction survives multi-seed comparison; the headline magnitude does not.
3. **“Four quality gates” overstates the evidence.** `distinct_actions ≥ 2` is mathematically implied by `max_action_share ≤ 0.80` for every horizon in the corpus. In v1, all 46 models already passed preference gain and EFE recomputation. The 7/46 → 46/46 change is exactly the maximum-action-share criterion, plus a redundant restatement of it. The EFE check is a numerical consistency check, not a model-quality gate.
4. **No paired or seed-level uncertainty is reported despite a paired design.** At seed 0, preference gain falls in 38/46 models, chosen EU in 43/46, information gain rises in 39/46, and action entropy rises in 45/46. These sign counts and effect sizes are absent; group comparisons with N = 5–10 are presented without intervals, and some group differences are smaller than within-model seed variation.
5. **Interpretive language outruns the mechanics.** “Genuine/substantive Active Inference,” “raised,” “improved,” “deliberately dominated,” and an epistemic policy that “deliberately” keeps information available are stronger than a horizon-1 `EU + IG` policy supports. M20 is a concrete counterexample: its “AI-generate alternatives” action is never selected, although the policy reading says it should be used while the formulation is ill-posed.

---

## 1. What was independently recomputed, and how

All scratch work was done outside the repository under `/private/var/folders/vc/rgmbpjpj0dbg61vr54xjskc80000gn/T/opencode/rt_audit/`. No code, model, section, evidence, figure, or manuscript file was modified. The only repository write is this report.

| Probe | Method | Cross-check |
| --- | --- | --- |
| Corpus counts | Parsed `corpus/ideas.yaml` independently | 46 ideas; 21 + 25; 220 paragraphs; 12,292 words; six `call_to_builders` (M17, M29, M30, M31, M32, M41) — matches §3.1 and Table 1. |
| Section kinds/horizons | Parsed all 46 `section.yaml` | 24 prediction / 18 prediction+prescription / 3 prescription / 1 thesis; horizons 8–20, median 12 — matches §3.1 and §3.2. |
| Standalone evidence | Re-read every `evidence/models/<code>/simulation.json` | 46/46 valid, rendered, executed, simulated; 12 variables, 11 connections; all beliefs valid; VFE 0.839–1.272; neg-EFE 0.080–1.278 — matches §3.2. |
| Belief update | Reimplemented `b_t ∝ p_t A[o_t]`, `p_{t+1}=B[u_t]b_t` from raw matrices | Maximum absolute error vs recorded beliefs: **1.15 × 10⁻⁷** across 46 models. |
| `neg-EFE = EU + IG` | Reimplemented `EU=Σq(o)C[o]`, `IG=I(S';O)` from raw matrices and recorded beliefs | Maximum absolute error vs PyMDP `expected_free_energy`: **4.945 × 10⁻⁷** across 46 models. |
| Policy posterior | Reimplemented `q(π=u) ∝ E[u] exp(16·neg-EFE(u))` | Maximum absolute error vs recorded `policy_posterior`: **1.16 × 10⁻⁶**. |
| Seed-0 reproduction | Ran the in-process scorer on current v2 and v1-at-`79bd4fa` models | v2: all 46 action-count vectors match `active_inference_summary.json`; v1: all 46 match `baseline_v1_active_inference.json`; v1 gate passes 7/7 match. |
| Multi-seed sweep | 5 seeds × 46 v2 models and 5 seeds × 46 v1 models (230 runs each), same in-process scorer | Seed 0 reproduces official evidence exactly; other seeds are held-out probes. |
| State-contingency | Evaluated each action’s `EU+IG` on a 21×21 belief-simplex grid and at the three pure states | 46/46 models have ≥2 distinct optimal actions; 21/46 have all three; all committed actions equal the policy argmax. |
| C-scale confound | Recomputed `preference_gain / (max C − min C)` and `(EU − min C)/(max C − min C)`; scaled v2 `C` back to v1 range in temp model copies | Quantifies the units problem and tests whether action diversity is a C-scale artifact. |
| Interoperability | Recomputed all 63 edge rates from the committed traces; seed-cluster bootstrap (4,000 resamples) and leave-one-seed-out | Total mismatches 1,200/12,096 = 0.099206…; matches `summary.mean_response_rate`. |
| PDF/format | `pdfinfo` / `pdftotext` | 136 pages; 49 embedded figures (3 summary + 46 model). |

**Caveat on the seed sweep.** The sweep uses the repository’s in-process GNN-parser/PyMDP scorer, not the official `gnn render` + generated-script route. That is the same scorer the refinement authors used for design. Its seed-0 output matches the official evidence exactly for all 46 v2 action traces and all 46 v1 action traces, so it is a faithful proxy for seed sensitivity. A v3 submission should regenerate official evidence for the chosen seed set rather than rely on this probe.

---

## 2. Findings

Sorted by severity. “Location” gives the manuscript or documentation line; “Evidence” gives the independent computation or committed artifact. Detailed sections follow the table for the major findings.

| ID | Severity | Area | Location | Finding | Evidence | Concrete recommended fix |
| --- | :---: | --- | --- | --- | --- | --- |
| R1 | **Critical** | Selection / seed robustness | `manuscript/gnn-a16z-2027.md:50`, `:783`, `:5290`; `docs/v2_active_inference_refinement.md:106`, `:144` | “46/46 pass all four gates” is a seed-0, in-sample result. 13/46 models fail at least one of seeds 1–4; 22/184 model-seed runs fail; seed 0 is the most favorable seed. | 5-seed sweep: pass counts 46, 40, 42, 44, 36; only 33/46 pass all five. Seed-0 max-share is the minimum for 23/46 models. M33: seed 0 `[0,6,2]`, max share 0.750 (PASS); seed 1 and 4 `[0,7,1]`, 0.875 (FAIL). | Report per-model pass fractions and seed distributions; use held-out seeds for headline claims. Replace “46/46” with “46/46 at the design seed 0; 33/46 across seeds 0–4; 162/184 model-seed runs.” Add a seed-level table. |
| R2 | **High** | Units / interpretation | `manuscript/gnn-a16z-2027.md:54`, `:794`, `:5124`; `docs/claims_and_limits.md:118–120` | Raw mean chosen EU and preference gain are in model-specific arbitrary nats; `C` was rescaled for several models. “Traded away single-minded payoff” conflates behavior with units. | Raw mean PG drop −0.287; scale contribution −0.202 (70%), within-model normalized contribution −0.084. Mean `C` range 4.399 → 4.015; correlation ΔPG vs ΔC range 0.711. Normalized PG 0.253 → 0.209 (36/46 down, 10 up); quantile EU 0.741 → 0.662 (44/46 down). | Report scale-free PG (`PG/(max C−min C)`) and quantile EU; disclose every `C` change. State the direction survives (v1 PG > v2 at every seed; 42/46 down) but the raw-nat magnitude is not a common unit. Remove the raw-nat headline or label it “in arbitrary per-model nats.” |
| R3 | **High** | Gate construction / Goodhart | `manuscript/gnn-a16z-2027.md:460–470`, `:778–785`; `src/gnn_a16z_2027/active_inference.py:38–41`, `:281–285`; `docs/active_inference_metrics.md:174`, `:211` | “Four quality gates” are not four independent quality criteria. `distinct_actions ≥ 2` is logically implied by `max_action_share ≤ 0.80`; preference gain and EFE consistency passed all 46 v1 models. Only max-share binds. | Proof: for `T ≥ 5`, `max count ≤ 0.8T` leaves at least `0.2T ≥ 1` steps on another action, so at least two actions are used. v1 `checks_failed`: distinct 30, max-share 39, PG 0, EFE 0. The 7 v1 passes are exactly the 7 max-share passes. | Rename: “one behavioral criterion (max share) plus two sanity checks (preference sign, numerical consistency).” Report each separately; remove or explicitly mark distinct-actions as redundant. Add a gate-independent state-contingency diagnostic (see §3 R3 and §6). |
| R4 | **Medium** | Statistics / uncertainty | `manuscript/gnn-a16z-2027.md:765–785`, `:813–831`, Table 5 | Means and ranges only; no paired sign counts, effect sizes, or seed/parameter intervals. Group N = 5–10 with some differences smaller than within-model seed noise. | Seed-0 paired: PG 8↑/38↓, EU 3↑/43↓, IG 39↑/7↓, H 45↑/0↓; paired dz PG −0.84, EU −1.33, IG +1.18, H +2.38. Across seeds: PG 3↑/42↓, EU 3↑/43↓, IG 43↑/3↓, H 45↑/1↓. Within-model IG range median 0.040; Life vs Intelligence group order flips at seed 2. | Add paired sign counts and effect sizes to Table 3; report seed ranges and model-level bootstrap intervals for groups; do not interpret group differences below seed noise. |
| R5 | **Medium** | Interpretive language | `README.md:4`; `manuscript/gnn-a16z-2027.md:22`, `:50`, `:5123–5137`; `docs/v2_active_inference_refinement.md:5` | “Genuine/substantive Active Inference,” “raised/improved,” “deliberately” shift, and “deliberately move toward states that keep information available” exceed a horizon-1 `EU+IG` policy. | The model is a 3×3×3 categorical POMDP with `q(π) ∝ E exp(16(EU+IG))`, horizon 1, no risk/ambiguity KL, no future-information term, no parameter/model learning, no hierarchy. The paper’s own methods correctly disclaim the risk+ambiguity form. | Use “minimal horizon-1 Active Inference policy” and “designed to”; say “after threshold-guided redesign” rather than “raised.” Delete the claim that the policy deliberately keeps information available. |
| R6 | **Medium** | Claim–evidence mismatch / semantics | `manuscript/gnn-a16z-2027.md:2642–2653`, `:808–811`, `:5141`; `README.md:69` | M20’s “AI-generate alternatives” action is never selected (u1 = 0), although the policy reading says to generate while the formulation is ill-posed. u1 is not dominated: it is optimal at pure s0 and in 19/231 grid beliefs. | M20 `D = (0.55, 0.30, 0.15)`; at D, `neg-EFE(u1)=0.532`, `neg-EFE(u2)=0.774` (policy mass 0.028 vs 0.972), so the prior mixture chooses stress-testing. The model’s central AI action is absent from the rollout; the gates still pass on u0/u2. | Rebuild M20’s `B`/`D`/`A` so u1 is selected when s0 is plausible, or rewrite the policy reading to match the actual EFE. Add a “key action exercised” diagnostic. Replace “deliberately dominated” with “not selected under the rollout’s reachable beliefs,” and name M20 as the exception. |
| R7 | **Medium** | Interoperability inference | `manuscript/gnn-a16z-2027.md:60–62`, `:840–924`; `docs/interoperability.md:191`, `:413–415`, `:477–482` | Coverage 46/46 is by construction, not an empirical result. The response-rate metric is a thresholded action-disagreement measure with no interval; the docs deny sampling uncertainty, but seed resampling is still a useful robustness check. | 63 edges, 192 seed-steps each, 1,200 mismatches = 0.099206. Seed-cluster bootstrap 95% interval **0.0891–0.1128**; leave-one-seed-out mean 0.0933–0.1017; per-seed mean 0.082–0.140. Coverage is enforced by `CoverageError` in full mode. | Move coverage to methods (“chains were designed to cover all 46”) and out of the abstract results. Add a seed-cluster interval and a policy-shift (KL/TV) measure, not only action disagreement. Describe the baseline as “replaces the sensory stream,” not merely “uncoupled.” |
| R8 | **Low** | Numerical reporting | `manuscript/gnn-a16z-2027.md:765`, `:804`, `:974`; `src/gnn_a16z_2027/paper.py:1081`, `:1568`, `:1656` | “Max EFE recomputation error 0.00” and “0.00 in v1, 0.00 in v2” hide the actual nonzero errors. | Actual maxima: v1 **3.824 × 10⁻⁷**, v2 **4.945 × 10⁻⁷**. The figure diagnostics already display `1.32e-07` for M01. | Report scientific notation (`3.82e-7`, `4.95e-7`); do not round a consistency check to zero. |
| R9 | **Low** | Model diversity | `ideas/M31_*/model.gnn.md` … `ideas/M36_*/model.gnn.md`; `evidence/active_inference/*.json` | Five Founder Class models share identical `A` and `B` matrices; four pairs share identical action traces (M45/M46, M27/M28, M08/M11, M39/M41). The “46 heterogeneous formalizations” framing overstates independence. | Exact `A`/`B` equality: M31, M32, M34, M35, M36. Only 42 unique `(A,B)` pairs among 46. Identical action strings: 12 steps for M45/M46, M08/M11, M39/M41; 10 steps for M27/M28. | Add a matrix-similarity appendix or state the template reuse; avoid treating the 46 models as 46 independent draws in group comparisons. |
| R10 | **Low** | Action-selection description | `manuscript/gnn-a16z-2027.md:460–461`, `:504–512`; model `Equations` blocks (`u_t ~ q(π)`); `docs/active_inference_metrics.md:20` | The model equations sample actions (`u_t ~ q(π)`) and the evidence is “seeded,” but every committed action is the policy argmax. Seed variation comes from observation/state sampling, not action sampling. | 46/46 models, every timestep: chosen action = argmax of `policy_posterior`; mean chosen probability 0.871. | State that at `gamma=16` the policy is sharp and the committed rollouts select the argmax; sampling remains part of the protocol but is not behaviorally active. This strengthens, not weakens, the state-contingency claim. |
| R11 | **Low** | Belief-entropy interpretation | `manuscript/gnn-a16z-2027.md:796–803`, `:5132–5137` | The belief-entropy trade-off is seed-0 specific and compares versions with different initial priors. The claim that “mean belief entropy does not fall” is false at some seeds. | v2 mean belief-entropy reduction by seed: **−0.023, +0.516, −0.066, −0.418, +0.307**; v1: **+0.170, +0.578, +0.042, −0.268, +0.436**. Mean initial entropy 0.489 → 0.412; final 0.319 → 0.435. | Report initial/final/mean trajectories and seed ranges; say the seed-0 mean is negative but the sign is not stable. Do not use it as a headline trade-off. |
| R12 | **Low** | Documentation drift | `docs/claims_and_limits.md:193`; `README.md:63` | “Horizon (5–40 steps)” is a design allowance, while observed horizons are 8–20. README word count 45,193 differs from `pdftotext` 45,535 (0.75%). | `evidence/summary.json`: horizons 8–20, median 12. `pdfinfo`: 136 pages; `pdftotext` then `wc -w`: 45,535. | Label 5–40 as “allowed range” and 8–20 as observed; recompute or qualify the word count if it is meant to be exact. |

---

## 3. Detailed findings

### R1 — The 46/46 gate result is seed-0 in-sample and does not generalize

**What the paper says.** The abstract states that the refinement “raised the models passing all four quality gates from 7 to 46 of 46” (`manuscript/gnn-a16z-2027.md:50`). Results §3.2 says “After the v2 refinement, 46 of 46 models pass all four gates” (`:783`). The conclusion repeats “46 of 46 models met all four quality gates” (`:5290`). The methods do disclose the seed (`:460`: “seed 0, the model’s declared horizon, `gamma = 16`, horizon-1 policy length”), and the limitations mention “seed 0” (`:5205`). But the abstract and conclusion do not carry that qualifier, and the result is treated as a property of the models.

**Why it is a problem.** The v2 refinement was explicitly tuned against the seed-0 scorer: “The real GNN PyMDP simulator (seed 0, model horizon, `gamma=16`, `policy_len=1`) must produce [the gates]” (`docs/v2_active_inference_refinement.md:106`); “Iterate on `model.gnn.md` and `section.yaml` until every assigned code prints `PASS`” (`:144`). Seed 0 is therefore the design/training seed. The 46/46 number is an in-sample fit to that seed, not a held-out result.

**Independent evidence.** I re-ran the committed models at seeds 0–4 with the in-process scorer, after confirming that seed 0 reproduces the official evidence exactly for all 46 v2 models and all 46 v1 models. Results:

| Seed | v2 pass | v1 pass | v2 distinct 1/2/3 | v2 mean max share |
| ---: | ---: | ---: | --- | ---: |
| 0 | **46/46** | 7/46 | 0 / 26 / 20 | 0.557 |
| 1 | 40/46 | 6/46 | 1 / 27 / 18 | 0.637 |
| 2 | 42/46 | 7/46 | 0 / 25 / 21 | 0.602 |
| 3 | 44/46 | 6/46 | 0 / 25 / 21 | 0.557 |
| 4 | **36/46** | 5/46 | **4 / 32 / 10** | 0.696 |

- Only **33/46** models pass all five seeds; **13/46** fail at least one held-out seed.
- **22/184** held-out model-seed runs fail (88.0% pass); 21 failures are max-share, 5 are distinct-actions (a subset of max-share), and 1 is preference gain (M13, seed 4, PG = −0.544).
- The “0 single-action models” claim is false off the design seed: M08, M09, M10, and M11 each use a single action at seed 4; M11 passes only 1/5 seeds, M10 2/5, M40 3/5.
- M33 is the clearest single case: seed 0 `[0,6,2]`, max share 0.750, “gates PASS (4/4 criteria)” (`:3748–3752`); seeds 1 and 4 `[0,7,1]`, 0.875, FAIL. At horizon 8, one action step flips the gate.
- Seed 0 is not a neutral draw. Its maximum-action share is the lowest of the five seeds for **23/46** models, second-lowest for 10, third for 10, fourth for 2, highest for 1. Under an exchangeability null with five ranks, the probability of ≥23 minima is about **5.3 × 10⁻⁶** (binomial, n=46, p=0.2). This is consistent with selection on seed 0, not proof of it, but it is a strong signature.

**Why it matters.** The paper’s central empirical claim is that the refinement makes the models exercise adaptive policy. The refinement does produce a large, robust increase in action diversity (see “What the paper gets right”), but the specific “46/46” and “0/26/20” numbers are design-target achievements on one seed. A reader will reasonably infer that all 46 models now pass under the stated protocol; they do not.

**Suggested revision.** Replace the headline with a two-level statement:

> On the design seed 0, 46/46 models met the four recorded criteria. Across seeds 0–4, 33/46 models met them on every seed and 162/184 model-seed runs passed; the action distribution was 0/26/20 at seed 0 but 4/32/10 at seed 4. The refinement robustly increases action diversity (mean normalized entropy +0.55; 45/46 models), but it does not eliminate single-action collapse.

Add a seed-level table with per-model pass fractions and the min/max of each metric. If the authors want a single “pass” claim, define it over a seed set (e.g., “passes on at least 4/5 seeds”) and report the criteria separately.

**Must fix.**

---

### R2 — The payoff trade-off is real in direction but stated in incomparable units

**What the paper says.** “The refinement traded away single-minded payoff: mean chosen expected utility fell from 1.097 to 0.662, mean preference gain from 1.128 to 0.841” (`:54`); “Mean chosen expected utility fell from 1.097 to 0.662, mean preference gain fell from 1.128 to 0.841” (`:794`); “The refinement deliberately shifted policy weight from single-minded payoff toward information-seeking adaptability” (`:5124`). The docs repeat the same raw numbers (`docs/claims_and_limits.md:118–120`).

**Why it is a problem.** `EU(u) = Σ q(o) C[o]` and `preference_gain = mean C[o_t] − E_{A D}[C]` are linear in `C`. `C` is a per-model log-preference vector with no common unit; the refinement rewrote `C` for many models, and the guide explicitly recommends “moderate values” (`docs/v2_active_inference_refinement.md:78`). A raw-nat comparison across versions therefore mixes behavioral change with a rescaling of the payoff function. Averaging raw EU or PG across 46 models is a mean of incommensurable quantities even within one version.

**Independent evidence.**

- Mean `C` range: v1 **4.399**, v2 **4.015**. The largest compressions are M01 (4.00 → 2.29), M02 (5.00 → 2.30), M03 (4.50 → 2.28), M04 (4.40 → 2.30), M05 (4.20 → 2.23), M06 (4.40 → 2.45), M25 (5.00 → 3.80).
- Decomposing the raw mean PG drop (−0.287): holding v2’s normalized PG at v1’s `C` scale gives a mean of 0.926, so the **scale contribution is −0.202 (70%)** and the within-model normalized contribution is **−0.084 (30%)**. Correlation of ΔPG with ΔC range is **0.711**.
- Scale-free measures: mean `PG/(max C−min C)` **0.253 → 0.209** (−0.043; **36/46 down, 10 up**). Mean quantile EU `(EU−min C)/(max C−min C)` **0.741 → 0.662** (−0.080; **44/46 down**).
- A direct C-rescaling probe on M01, M02, M03, and M25 (scaling v2 `C` back to the v1 range in temporary model copies) leaves action counts and action entropy **unchanged**, while PG rises: M01 0.369 → 0.645, M02 0.378 → 0.823, M03 0.567 → 1.119, M25 0.560 → 0.736. So the action diversity is not a C-scale artifact; the reported PG magnitude is.
- Multi-seed comparison shows the direction is robust: v1 mean PG exceeds v2 at every seed (1.128 vs 0.841; 1.957 vs 1.657; 1.645 vs 1.095; 1.698 vs 1.253; 2.333 vs 2.041), and the per-model paired sign count is 3↑/42↓/1=. Chosen EU falls in 41–44/46 models at each seed (43/46 on the per-model seed mean). Thus the trade-off is not a seed artifact — but its headline magnitude is substantially a units artifact.

**Why it matters.** The sentence “traded away single-minded payoff” is an interpretation of a design covariance, not an estimate of welfare or performance. In arbitrary nats, the same behavioral change can look large or small depending on how the author rescaled `C`. The paper correctly warns that C magnitudes depend on arbitrary scale (`:543–549`), but then uses the raw mean as a headline. This is the kind of internal inconsistency a reader will catch.

**Suggested revision.** Keep the direction but change the quantity:

> In raw per-model nats, mean chosen EU fell from 1.097 to 0.662 and mean preference gain from 1.128 to 0.841. Because the refinement also changed the scale of `C` (mean range 4.40 → 4.02), these raw means are not directly comparable. Relative to each model’s own `C` range, preference gain fell from 0.253 to 0.209 and quantile EU from 0.741 to 0.662; 36/46 and 44/46 models moved down. The direction is robust across seeds, but the magnitude is not a common-unit effect.

Report the per-model `C` vectors in an appendix or a supplementary table; add paired sign counts and a paired effect size. Remove “traded away single-minded payoff” from the abstract unless it is qualified as “in the recorded arbitrary units.”

**Must fix (wording and analysis).**

---

### R3 — “Four quality gates” are not four independent criteria

**What the paper says.** The abstract and results count “all four quality gates” (`:50`, `:778–785`, `:5290`). Each model subsection says “gates PASS (4/4 criteria)” or “FAIL (2/4 criteria; failed: distinct_actions, max_action_share)” (e.g., `:974–980`). The thresholds are defined in `src/gnn_a16z_2027/active_inference.py:38–41` and evaluated at `:281–285`.

**The logical problem.** The four checks are:

1. `distinct_actions ≥ 2`;
2. `max_action_share ≤ 0.80`;
3. `preference_gain > 0`;
4. `EFE recomputation error ≤ 1e-2`.

For every horizon in the corpus (`T ≥ 8`), check 2 implies check 1. If no action exceeds 80% of `T`, then at least `0.2T ≥ 1` steps use another action, so at least two actions are used. The v1 data confirm it: 30 models failed distinct-actions, 39 failed max-share, and the 30 are a subset of the 39. The 7 models that passed all four are exactly the 7 that passed max-share. So the “7 → 46” improvement is the max-share criterion, restated once.

**The non-discriminating checks.** In v1, `preference_gain` failed for **0** models and `efe_recomputed` failed for **0** models (`evidence/baseline_v1_active_inference.json`; `docs/active_inference_metrics.md:209–213`). The EFE check is a numerical consistency check — it verifies that the analysis uses the right matrices, beliefs, and sign convention — not a model-quality criterion. The preference-gain check is nearly implied by a policy that maximizes `EU+IG`; the docs themselves say “Together with action diversity this shows the actions are steering observations toward `C`” (`docs/active_inference_metrics.md:174`), which is circular: the policy is constructed to maximize `C` plus information, so positive realized `C` is expected.

**Why it matters.** A reader sees “4/4 criteria” and “46/46 models” and infers four independent quality dimensions. In fact one behavioral threshold (max share) did all the work, and one criterion is a code-consistency check. This is a Goodhart problem even before considering seed selection: the gate set is easy to satisfy by making a policy use two actions, and it does not check whether the actions are the semantically important ones (see R6).

**Suggested revision.** Rename and report separately:

> Design check 1 (behavioral): no action exceeds 80% of timesteps. This implies at least two distinct actions at these horizons; the distinct-action count is reported as a descriptive statistic, not a separate gate.
> Design check 2 (preference sign): mean observed `C[o_t]` exceeds the prior-predictive mean. All v1 models already passed this; it is a sanity check, not evidence of refinement.
> Consistency check 3: recomputed `EU+IG` matches PyMDP’s reported neg-EFE to `1e-2`. This verifies bookkeeping, not model quality.

Then say: “On seed 0, the behavioral check went from 7/46 to 46/46.” Add an independent state-contingency diagnostic (see “What the paper gets right” and the v3 checklist), because the gate set does not itself establish belief-contingent choice.

**Must fix.**

---

### R4 — Paired design, unpaired reporting; group differences below seed noise

**What the paper does.** Table 3 reports marginal means for v1 and v2 (`:719–776`). Table 5 reports group means (`:4934–5015`). The text says the comparison is descriptive and not a hypothesis test (`:476–481`), which is appropriate for a census. But the design is paired by model and seed, and the paper does not report paired differences, sign counts, or seed-level uncertainty. This is not a demand for p-values about a16z; it is a demand for the uncertainty that the design already contains.

**Independent paired statistics.** Per-model, seed-0 differences (v2 − v1):

| Metric | Mean diff | SD | Sign +/− | Paired dz |
| --- | ---: | ---: | ---: | ---: |
| Normalized action entropy | +0.589 | 0.248 | 45 / 0 | +2.38 |
| Max single-action share | −0.362 | 0.150 | 0 / 44 | −2.42 |
| Preference gain | −0.287 | 0.342 | 8 / 38 | −0.84 |
| Chosen EU | −0.435 | 0.327 | 3 / 43 | −1.33 |
| Chosen IG | +0.075 | 0.063 | 39 / 7 | +1.18 |
| Belief-entropy reduction | −0.193 | 0.412 | 11 / 35 | −0.47 |

Averaging each model over seeds 0–4 and then comparing v1 vs v2 gives: H +0.548 (45↑/1↓, dz 2.27), max share −0.322 (2↑/44↓, dz −2.08), PG −0.375 (3↑/42↓/1=, dz −1.03), EU −0.407 (3↑/43↓, dz −1.29), IG +0.085 (43↑/3↓, dz 1.32), belief reduction −0.129 (11↑/35↓, dz −0.84). These are large paired effects for H, max share, EU, and IG; the belief-entropy effect is smaller and seed-dependent.

**Group comparisons.** The six groups have 5–10 models each. Within-model IG varies by a median range of 0.040 across five seeds (max 0.127). Group mean IG at seed 0 ranges from 0.239 (Trust) to 0.357 (Life); the Life-vs-Intelligence ordering flips at seed 2 (0.325 vs 0.329), and the Founder-vs-What-We-Buy difference (0.258 vs 0.274) is smaller than the median within-model seed range. The robust group facts are narrower: Life/Intelligence are at the high end and Trust at the low end in all five seeds; every Founder Class model uses exactly two actions at all five seeds; every Intelligence Gets Physical model uses three at all five seeds. The other group means should not be read as stable differences.

**Interop.** The 63 edge rates are not independent: they share models, chains, and seeds. A seed-cluster bootstrap gives a 95% interval of **0.0891–0.1128** around the mean 0.0992; leave-one-seed-out means range 0.0933–0.1017. The “modest” interpretation survives, but the manuscript reports a range across edges (0.026–0.208), not an interval for the mean. The docs explicitly deny sampling uncertainty (`docs/interoperability.md:477–482`); a seed-resampling interval is a legitimate robustness check and does not require treating seeds as a population.

**Suggested revision.** Add a paired-difference column to Table 3 (mean, sign count, and a model-level bootstrap interval), and a seed-range column to Table 5. Add a sentence: “These are paired descriptive differences over the 46 authored models; the models are a census, not a random sample, and the intervals describe seed/model variation rather than a population of technology forecasts.” For interop, add the seed-cluster interval and the per-seed means.

**Should improve; the Table 3 addition is close to must-fix because it changes the interpretation.**

---

### R5 — “Genuine/substantive Active Inference” is stronger than the implemented policy

**What the paper says.** The README describes the models as “refined for genuine Active Inference” (`README.md:4`). The abstract asks whether the models can “exercise substantive Active Inference” (`:22`); the v2 guide calls the pass a “substantive Active Inference demonstration” (`docs/v2_active_inference_refinement.md:5`). The results say “What improved is policy breadth and epistemic engagement” (`:787`), and the discussion says the refinement “deliberately shifted policy weight from single-minded payoff toward information-seeking adaptability” (`:5124`).

**What the model actually is.** The model is a 3×3×3 categorical POMDP with a horizon-1 policy

```
q(π = u) ∝ E[u] · exp(16 · (EU(u) + IG(u)))
```

where `EU(u) = Σ_o q(o) C[o]` is a linear payoff and `IG(u) = I(S';O)` is expected state information gain. It has no separate risk term as a KL divergence from a preference distribution and no parameter-information term; the epistemic term is expected state information gain. It has no future-information term (horizon 1), no parameter/model learning beyond belief updating, no hierarchy, and no multi-step policy. The paper’s methods are careful to say this is “not the risk-plus-ambiguity form” (`:515–518`), but the framing language does not match that precision.

**Why it matters.** “Genuine” and “substantive” invite a reader to compare these models to full Active Inference agents. The paper’s actual contribution is a minimal, executable member of the family and a corpus/tooling demonstration. Overclaiming the theoretical status makes the empirical caveats harder to believe.

**Also in this finding.** The discussion says an epistemic policy “may deliberately move toward states that keep information available” (`:5136`). A horizon-1 policy cannot value future information; it values the immediate information gain about the next state. Belief entropy can rise as a side effect of noisy observations and cyclic transitions, not because the policy “deliberately” keeps options open. The phrase should be removed or rewritten as “can leave posterior uncertainty higher as a side effect.”

**Suggested revision.** Use “a minimal horizon-1 Active Inference policy” and “the refinement was designed to produce”; replace “genuine” with “explicit” or “executable”; replace “deliberately move toward states that keep information available” with “can leave posterior uncertainty higher because the policy does not plan beyond one step.” Keep “state-contingent” — that claim is supported (see below).

**Should improve; “genuine” in the README is a must-fix wording change.**

---

### R6 — M20’s central action is never selected; “deliberately dominated” is false there

**What the paper says.** M20 (“AI-assisted mathematical modeling”) defines actions u0 hand-formulate, u1 AI-generate alternatives, u2 stress-test. The policy reading says: “generate AI alternatives while the model is ill-posed, stress-test once a candidate looks promising, and refine by hand once it is balanced” (`:2642–2645`). The evidence paragraph then reports “u1 AI-generate alternatives = 0” (`:2649`). The results text says “in the two-action cases one option (typically a status-quo or shortcut action) is deliberately dominated in the designed dynamics” (`:808–811`), and the README is absolute: “The 26 two-action models retain a deliberately dominated status-quo/shortcut action” (`README.md:69`).

**Why it is a problem.** M20 is an essay about AI-generated formalizations; the AI-generation action is the central mechanism, not a status-quo shortcut. It is not dominated: evaluating `EU+IG` on a 21×21 belief simplex puts u1 at the optimum in **19/231** grid beliefs, including pure s0. But from the model’s prior `D=(0.55,0.30,0.15)`, `neg-EFE(u1)=0.532` and `neg-EFE(u2)=0.774` (policy mass 0.028 vs 0.972), so the policy selects stress-testing; the rollout never reaches a belief where u1 wins. The model passes the gates on u0/u2 while omitting the essay’s central action. That is exactly the kind of semantic mismatch that action-count gates cannot detect.

**Why it matters.** The paper’s claim that two-action models retain a “deliberately dominated” option is true for the 25 models whose optimal set is exactly two; M20 is the exception among the 26 models that use two actions in the rollout. More importantly, the M20 prose and the M20 matrices disagree about what the policy should do. A reader who trusts the policy reading will believe the model exercises AI generation; it does not.

**Suggested revision.** Either (a) redesign M20’s `B`/`D`/`A` so u1 is selected when s0 is plausible, or (b) rewrite the policy reading to say that under the stated prior, stress-testing dominates because the prior mixture puts enough mass on s1; explain that AI generation is optimal only in the pure-s0 corner. Add a “key action exercised” diagnostic to the per-model evidence: for each model, name the action that encodes the essay’s central mechanism and report whether it is selected. Replace “deliberately dominated” with “not selected under the rollout’s reachable beliefs” and name M20 as the exception.

**Should fix (content and wording).**

---

### R7 — Interoperability: coverage is by construction, and response rate is a coarse sensitivity measure

**What the paper says.** The abstract reports “11 interoperability chains covered 46 of 46 models with mean edge response rate 0.099 (range 0.026–0.208)” (`:60–62`). Results §3.3 says coverage is 46/46 with `chains_covering_all: true` (`:840–846`). Discussion §4.3 correctly says coverage says nothing about whether the links are meaningful (`:5020–5035`) and that response rates are descriptive (`:5036–5061`).

**What holds.** The numbers are accurate: 11 chains, 63 edges, 192 seed-steps per edge, 1,200 mismatches / 12,096 = 0.099206. Chain means match the per-edge means. The “modest” reading is supported: the seed-cluster interval 0.089–0.113 does not change the qualitative conclusion.

**What needs revision.** Coverage is not an empirical finding. The runner is in full mode by default and raises `CoverageError` before simulation if any of the 46 codes is uncovered (`docs/interoperability.md:191`). The chains were designed to cover all models. Reporting “46/46 covered” in the abstract alongside the response rate makes a design constraint look like a result. Move it to methods, or say “the designed chains cover all 46 by construction.”

The response rate is an action-disagreement indicator: it counts seed-steps where the coupled child’s sampled action differs from the uncoupled baseline’s. Because the policy is sharp and the action RNG is paired, a policy shift that does not cross the sampled draw is invisible. A KL or total-variation distance between the coupled and baseline policy distributions at each step would measure the mechanism more directly and would not conflate “sensitivity” with “the policy happened to cross a threshold.” The baseline also replaces the child’s entire sensory stream with the parent’s mapped action, rather than holding the child’s observations fixed; the docs say this, but the manuscript’s “uncoupled baseline” phrasing can be read as a cleaner counterfactual than it is. Add a sentence: “The baseline is an autonomous run of the same child, not the same child with a neutral input; the comparison therefore measures sensitivity to replacing the sensory stream.”

**Suggested revision.** Add the seed-cluster interval; report the per-seed mean range; add a policy-shift measure; move coverage to design. Do not compare the refreshed 0.0992 to the v1 0.0805 in the manuscript unless it is labeled as a descriptive consequence of different matrices; at present the manuscript does not make that comparison, which is correct.

**Should improve.**

---

### R8–R12 — Smaller but concrete defects

**R8. EFE errors are rounded to zero.** Table 3 (`:765`) and the text (`:804`) print “0.00” for the maximum EFE recomputation error. The actual maxima are **3.824 × 10⁻⁷** (v1) and **4.945 × 10⁻⁷** (v2). The per-model text also says “EFE recomputation maximum absolute error 0.00” (e.g., `:977`, `:2653`). The figure diagnostics use scientific notation (M01 shows `1.32e-07`), so the manuscript is less precise than its own figures. The formatter is `_fmt(..., 2)` in `src/gnn_a16z_2027/paper.py:1081`, `:1568`, `:1656`. Use scientific notation.

**R9. Near-duplicate models reduce effective diversity.** `A` and `B` are exactly identical for M31, M32, M34, M35, and M36; only 42 unique `(A,B)` pairs exist among 46 models. M45/M46, M08/M11, and M39/M41 share identical 12-step action traces; M27/M28 share an identical 10-step trace. This is not necessarily an error — identical action traces can arise from the same seed and similar matrices — but it weakens the “46 heterogeneous formalizations” framing and any group comparison that treats models as independent. Add a similarity appendix and note that the effective number of distinct dynamics is smaller than 46.

**R10. Actions are always the policy argmax, not a behavioral sample.** The model equations say `u_t ~ q(π)` and the evidence is “seeded”; the methods give the policy posterior at `:504–512`. In every committed rollout, the chosen action equals the argmax of `policy_posterior` (46/46 models, every timestep; mean chosen probability 0.871). This is a consequence of the sharp `gamma=16` policy; it is not a defect. But the text should say that seed variation comes from state/observation sampling, not action sampling. This actually supports the state-contingency claim: the action switches because the belief changes, not because the sampler explores.

**R11. Belief-entropy reduction is seed-unstable and compares different priors.** The paper reports +0.170 → −0.023 at seed 0 (`:796–797`). Across seeds, v2 mean belief-entropy reduction is **−0.023, +0.516, −0.066, −0.418, +0.307**; v1 is **+0.170, +0.578, +0.042, −0.268, +0.436**. The sign is not stable. Mean initial entropy also changed (0.489 → 0.412), so the reduction comparison conflates a different starting point with a different trajectory. Report initial/final/mean trajectories and seed ranges; do not use this as a headline trade-off.

**R12. Documentation drift.** `docs/claims_and_limits.md:193` says “Short discrete horizon (5–40 steps)” while the observed evidence is 8–20 (median 12). Label it “allowed design range” vs “observed range.” The README’s “45,193 words” differs from `pdftotext`’s 45,535 by 0.75%; if the number is meant to be exact, recompute it, otherwise drop the precision.

---

## 4. What the paper gets right

This is not a paper that fabricated evidence or hid its caveats. The following held up under independent checking and should not be “fixed” in a way that overcorrects.

- **Corpus and provenance.** 46 contributions (21 + 25), six section groups, 220 paragraphs, 12,292 words, six `call_to_builders`, and the idea-kind counts all match `corpus/ideas.yaml` and the independent corpus audit. `docs/corpus_audit.md` is unusually thorough.
- **Standalone pipeline.** 46/46 strict validation, extraction, rendering, execution, and simulation; 12 variables, 11 connections, 3×3×3 cardinals; all belief trajectories valid. The `evidence/summary.json` counts match the manuscript.
- **Formula correctness.** Independent reimplementation of the belief update, `EU+IG`, and the policy posterior matches the committed evidence to **1.15 × 10⁻⁷**, **4.945 × 10⁻⁷**, and **1.16 × 10⁻⁶**, respectively. The sign convention is correct: `neg-EFE = EU + IG`, and the paper explicitly warns that this is not the risk+ambiguity form. This is the strongest technical part of the work.
- **Seed-0 reproducibility.** The official v2 evidence is reproduced exactly by the in-process scorer for all 46 action-count vectors and all gate outcomes; the v1 baseline at `79bd4fa` is reproduced for all 46 counts and 7/7 passes. The evidence SHA-256 in `active_inference_summary.json` matches `evidence/summary.json`; the baseline SHA matches the v1 summary.
- **The central structural claim is true.** Independent evaluation of `EU+IG` over the belief simplex shows that **46/46 models have at least two distinct optimal actions**; 25 have exactly two optimal actions and 21 have all three. The 25 models whose optimal set is exactly two have a third action that is never optimal on the 21×21 grid; M20 is the one exception where the third action is optimal in a corner but not reached. All committed actions are the policy argmax, so the observed switching is policy/belief-driven, not action-sampling noise. This is stronger evidence for “state-contingent” than the four gates provide, and the paper should use it.
- **The main multi-seed direction is robust.** Mean normalized action entropy rises from 0.08–0.15 (v1) to 0.55–0.74 (v2) at every seed; max share falls from 0.92–0.95 to 0.56–0.70; chosen IG rises from 0.17–0.22 to 0.26–0.29; chosen EU falls at every seed (v1 1.10–1.31; v2 0.66–0.96); preference gain falls at every seed. The refinement is a real design change, not a seed-0 accident, even though the 46/46 badge is.
- **Interoperability numbers are accurate.** 11 chains, 63 edges, 192 observations per edge, mean 0.099206, min 0.0260, max 0.2083, coverage 46/46. The chain means, edge histograms, and traces are internally consistent. The “modest” interpretation survives a seed-cluster interval (0.089–0.113).
- **The paper’s caveats are real.** `docs/claims_and_limits.md`, §2.5, §4.3, §4.4, and §4.7 correctly say the models are illustrative, not forecasts; the thresholds were chosen after v1; the interop results are mechanism demonstrations. The problem is that the abstract/results do not consistently carry these caveats into the headline numbers.
- **Figures.** The 49 figures are generated from evidence; the per-model diagnostics show the actual EFE error in scientific notation, the dashboard shows the seed-0 distributions, and the captions carry the “not empirical” caveat. No figure is hand-edited or invented.

---

## 5. What did not hold up, in one sentence each

- “46/46 models pass” → **46/46 at the design seed; 33/46 across five seeds; 4 models use one action at seed 4.**
- “All four quality gates” → **one binding behavioral criterion plus a redundant distinct-action check and two non-discriminating sanity checks.**
- “Traded away single-minded payoff (1.128 → 0.841)” → **direction robust, but ~70% of the raw drop is a `C` rescaling; scale-free PG is 0.253 → 0.209.**
- “Belief entropy does not fall” → **seed-0 only; v2 mean reduction is positive at seeds 1 and 4.**
- “The 26 two-action models retain a deliberately dominated option” → **true for 25; M20’s AI-generation action is optimal in a corner and never selected.**
- “Coverage 46/46” → **a design constraint enforced by the runner, not an empirical finding.**
- “EFE error 0.00” → **4.95 × 10⁻⁷; report it.**
- “Genuine/substantive Active Inference” → **a minimal horizon-1 EU+IG policy; say that.**

---

## 6. Prioritized remediation checklist for v3

### Must fix before the headline claims are defensible

1. **Replace seed-0 claims with a multi-seed protocol.** Regenerate official evidence for at least 20 seeds per model (not just the design seed), or clearly separate a design seed from evaluation seeds. Report per-model pass fractions, the distribution of distinct actions per seed, and the min/median/max of each metric. Headline wording: “On the design seed, 46/46; across held-out seeds, X/46 on every seed and Y% of model-seed runs.”
2. **Make the payoff comparison scale-free and paired.** Add `PG/(max C−min C)` and quantile EU to Table 3; report per-model paired differences and sign counts; disclose every `C` change. Do not present a corpus mean of raw EU or PG as a common-unit quantity.
3. **Restructure the gates.** Rename them as one behavioral criterion (max share) plus two sanity checks; explicitly note that distinct-actions is implied by max-share; report each check separately. Replace “4/4 criteria” in the 46 subsections with the actual independent criteria.
4. **Add the gate-independent state-contingency analysis.** Report, for each model, the number of distinct optimal actions over a belief grid and the fraction of the simplex where each action is optimal. This is the evidence that actually supports “state-contingent”; it is currently missing, and it would make the claim much stronger.
5. **Fix M20 or its prose.** Either make the AI-generation action reachable/selected under `D`, or rewrite the policy reading to match the actual EFE and explain the corner case. Add a “key action exercised” field to the model card.
6. **Fix the EFE reporting.** Use scientific notation in Table 3 and all 46 subsections; do not round a consistency check to 0.00.
7. **Soften the interpretive language.** “Minimal horizon-1 Active Inference policy,” “designed to,” not “genuine/substantive”; delete “deliberately move toward states that keep information available.”

### Should improve

8. **Add paired uncertainty to Table 3 and Table 5.** Model-level bootstrap intervals for paired differences; seed ranges for group means; a sentence that the models are a census, not a population.
9. **Add interop seed-cluster intervals and a policy-shift measure.** Report the 0.089–0.113 interval; add KL/TV between coupled and baseline policies; move coverage to methods.
10. **Add a matrix-similarity appendix.** Note the identical `A`/`B` cluster (M31–M36) and duplicate traces; report the effective number of distinct dynamics.
11. **Clarify action selection.** State that all committed actions are the policy argmax at `gamma=16`, and that seed variation enters through state/observation sampling.
12. **Report belief-entropy trajectories, not just reduction.** Initial/final/mean by seed; explain that the reduction compares different `D` priors across versions.
13. **Clarify horizon and word-count ranges.** “Allowed 5–40; observed 8–20”; recompute or qualify the word count.

### New analyses that would materially strengthen v3

- **Multi-seed robustness:** 20–50 seeds, official rendered pipeline; per-model pass fraction and a seed-level variance decomposition. This is the single highest-value addition.
- **Parameter sensitivity:** a small factorial over `gamma` (e.g., 8/16/32), `C` scale, `D` sharpness, `A` noise, and horizon; report gate-pass surfaces and action-entropy changes. The current protocol fixes all of these, so the paper cannot say whether the gates are robust to them.
- **Paired baseline inference:** model-level paired bootstrap or a simple hierarchical model of `metric ~ version + (1|model) + (1|seed)`; report effect sizes with intervals, not p-values about a16z.
- **Worked one-step examples:** for each model (or a representative subset), show the belief, `EU(u)`, `IG(u)`, `neg-EFE(u)`, `q(π=u)`, and the chosen action at one timestep, with auto-numbered equations. This would expose cases like M20 immediately and make the “policy reading” auditable.
- **Null/ablation checks:** randomize `B` action slices or set `C=0`; compare action entropy and gate passes. If a generic random policy passes the gates, the gates are not measuring what the paper claims. A shuffled-parent or permuted-mapping interop null would similarly calibrate the response rate.
- **A pre-registered v3 analysis plan:** separate the design seed from evaluation seeds; specify the seed set, gate definitions, and primary metrics before tuning. The current v2 result is a design achievement, and the paper should say so explicitly.

---

## 7. Reproducibility notes

The probes are reproducible from the committed artifacts without writing into the repository:

- Seed sweep: temporary script calling `gnn_a16z_2027.active_inference.score_model` on `ideas/M*/model.gnn.md`, seeds 0–4; v1 sweep on the `79bd4fa` model files extracted with `git show`.
- Structural check: `EU+IG` over a 21×21 simplex grid and at pure states, using the committed `extracted.json` matrices.
- C-scale check: temporary copies of the v2 models with `C` multiplied by the v1/v2 range ratio; no repository file changed.
- Interop check: parse `evidence/interop_results.json` traces; recompute mismatches and bootstrap over the eight seeds.
- Corpus/PDF check: `yaml` parse of `corpus/ideas.yaml`; `pdfinfo`/`pdftotext` on the PDF.

All computed numbers in this report are from those probes or from the committed JSON. The seed sweep is an in-process proxy validated against the official seed-0 evidence; a v3 submission should regenerate official evidence for the full seed set before publication.

---

*End of report. No code, model, section, evidence, figure, or manuscript file was modified. The only repository change is this document.*
