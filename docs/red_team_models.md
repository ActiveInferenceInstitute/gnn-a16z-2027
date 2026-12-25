# Red-Team Audit of the 46 Refined Example Models (v2)

**Audited commit:** `731ffb4` on branch `v3/rt-models` (base for this audit).
**Audit date:** 2026-12-24.
**Method / tools:** pure-Python matrix and narrative probes over all 46
`ideas/Mxx_*/model.gnn.md`, `section.yaml`, `evidence/models/Mxx/{extracted,simulation,summary}.json`,
`evidence/active_inference/Mxx.json`, `evidence/active_inference_summary.json`,
`evidence/interop_results.json`, `interop/chains.yaml`, `corpus/ideas.yaml`, and the
manuscript model subsections; live GNN validation via
`$GNN_HOME/.venv/bin/python scripts/validate_repo.py --gnn --verbose`;
live scoring via `$GNN_HOME/.venv/bin/python scripts/score_active_inference.py --all --thresholds`;
per-action EU/IG/neg-EFE recomputed from matrices with the repository's own
`decompose_efe` on the prior, every rollout belief, and a 0.1-step grid over the belief
simplex; six figures and six manuscript model subsections spot-checked visually and
against JSON.

**Overall verdict:** **Structurally clean and reproducible, but not yet a
high-quality exemplar corpus.** All 46 models pass live strict validation and all four
v2 gates, and the evidence/manuscript/figures are internally consistent. However, the v2
refinement reused the same noisy-identity likelihood and the same linear three-stage
`B` ladder across large families of models (including one exact five-model `B` clone),
and in 27+ models the prose claims that a specific action is the informative/epistemic
or state-optimal action when the matrices show otherwise. Treat the pipeline and
contract as sound; treat the current example dynamics and several narrative claims as
needing revision before v3.

## Summary counts

| Check | Result |
| --- | --- |
| Models checked programmatically | 46 / 46 |
| Structured sections + `active_inference` + model prose deep-read | 46 / 46 |
| Full `model.gnn.md` / equations deep-checked | representative sample (M01–M07, M25, M31, M37, M43, M45, M46) plus scan of all 46 equation blocks |
| Live `gnn validate --strict` / `validate_repo.py --gnn` | 46 / 46 PASS |
| Live `score_active_inference.py --all --thresholds` | 46 / 46 PASS (0 FAIL) |
| Evidence summary vs per-model JSON / manuscript numbers | 46 / 46 consistent (0 mismatches) |
| EFE recomputation max absolute error across corpus | `4.95e-07` (threshold `1e-2`) |
| Structural / normalization / horizon hard failures | 0 |
| Hard errors (math, naming, factual contradiction) | 8 findings (H1–H8: High: M05, M37, equation indexing M07–M12 and M25–M30; plus Medium M10/M13/M15/M41→M42) |
| Semantic-gaming / weak-model findings | 9 findings (M1–M4, S1–S5) |
| Prose / example-quality findings | 5 findings (P1–P5) |
| Models needing immediate attention | **M05, M10, M13, M31–M36, M37, M45–M46** (plus equation fixes for M07–M12 and M25–M30, and interop rationale fix for M15) |

Severity counts for the 22 findings-table rows: **High 8, Medium 11, Low 3**.

---

## Findings table (sorted by severity)

| ID | Severity | Model(s) / file:line | Finding | Evidence (computed values / quote) | Concrete fix |
| --- | --- | --- | --- | --- | --- |
| H1 | High | M05 `ideas/M05_bits-wedge-atoms-prize/section.yaml:124-143` | Policy and epistemic narrative invert the matrix-optimal actions at `s0` and contradict the stated bits-OS fallback rule. | Matrices: at one-hot `s0`, optimal neg-EFE is `u0` "Deepen the bits operating system" (`EU=-0.16, IG=0.31, G=0.16, p=1.00`), while `u1` "Deploy glasses and teleoperation" is `G=-0.50, p=0.00`; `u0` also has the largest IG (`gridBestIG={0:42,1:18,2:6}`, mean IG `u0=.42 > u1=.38 > u2=.34`). Prose says glasses/teleoperation is the high-information action and is chosen when bits-only, and bits-OS work should appear only on fallback. | Rewrite `policy_reading`/`epistemic_value` to match the matrices, or swap the `u0`/`u1` semantics or `B`/`C` so the narrative and dynamics agree. |
| H2 | High | M37 `ideas/M37_experiencemaxxing/section.yaml:132-148` | Claim that solo engagement is the high-information action with "largest expected state information gain" is false; inviting friends is the maximal-IG action. | At one-hot states IG is max for `u2` at `s0` (`u2=.25 > u1=.22 > u0=.14`) and `s1` (`u2=.27 > u0=.23 > u1=.20`); `gridBestIG={0:10,1:0,2:56}`; rollout mean IG `u0=.23, u1=.23, u2=.27`. `u1` is never IG-optimal on the grid. | Remove the "largest IG" claim or redesign `B`/`A` so solo engagement actually produces higher information gain; align Equations reading too. |
| H3 | High | M07–M12 `ideas/M07_*/model.gnn.md:94`, M08:94, M09:94, M10:95, M11:94, M12:94 | Belief-update equation uses `A[:, o_t]` (a column indexed by an observation, yielding an observation-shaped vector) where the likelihood over hidden states is the row `A[o_t, :]`. | Quote: `q(s_t) = sigma( log A[:, o_t] + log E_{q(s_{t-1})}[ B[u_{t-1}, :, s_{t-1}] ] )`. With `A[o,s]=P(o|s)`, `A[:, o_t]` has the wrong axis and dimension for a belief over `s`; M13–M18 correctly write `A[o_t, :]`. | Replace `A[:, o_t]` with `A[o_t, :]` in all six files. |
| H4 | High | M25–M30 `ideas/M25_*/model.gnn.md:107`, M26:104, M27:104, M28:103, M29:105, M30:104 | Belief-update equation writes `A[:, s_t] * o_t * ...`, which is dimensionally wrong and multiplies a column of `A` by an observation scalar; it should select the likelihood `A[o_t, s_t]`. | Quote: `q(s_t) proportional to A[:, s_t] * o_t * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).` Compare M31–M36 which correctly write `A[o_t, s]`. | Replace with `q(s_t) ∝ A[o_t, s_t] · Σ_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})`. |
| H5 | High | M31–M36 `ideas/M31_*/model.gnn.md:64` etc.; `section.yaml:136-148` | Five models share an **exact identical `B` tensor**, all six share an **exact identical `A` matrix**, and M32–M36 reuse the same policy-reading sentence template; the dynamics are not idea-specific. | `max|B(M31)-B(M32/34/35/36)| = 0.0`; M33 `B` differs by 0.64 but all six share `A=[[.78,.16,.05],[.17,.68,.17],[.05,.16,.78]]`; `B` rows identical at line 64. Policy texts share the frame "from [s0] it chooses [u1] rather than [u0]; once [s1] is inferred it shifts to [u2]; ... [u0] should rarely be selected because ...". | Author distinct `A`/`B` for M31–M36 (different state-transition structures, noise levels, and action payoffs) and rewrite policy prose from each model's own matrices. |
| H6 | High | M01–M05, M37–M42, M45–M46; `evidence/models/Mxx/extracted.json` | Large near-clone matrix families; identical rollout action traces; identical action histograms; generic 3-stage ladder across unrelated ideas. | `B` clusters (max abs diff): `{M01,M02,M03,M05}` ≤0.05; `{M37,M38,M39,M41,M42}` ≤0.08; M45/M46 0.11. `A` identical for M01/M02/M06, M04/M05, M26/M29, M27/M28, M31–M36; 45/46 `A` matrices lie within 0.12 of one another. Identical action traces: M08=M11, M27=M28, M39=M41, M45=M46 (`[2,1,2,0,0,1,1,2,0,0,1,2]`); identical counts M01=M19=M43 `[4,2,6]`, M08=M09=M11 `[0,4,8]`. | Regenerate `A`/`B` per idea with distinct observation noise and action-transition structure; add a corpus-level near-duplicate matrix check to CI. |
| H7 | High | M07–M24, M27–M30, M37–M46 (27 models) | Systemic narrative–math mismatch: `epistemic_value`/equations name an action as informative/probing that is not IG-optimal; in many models that action is never IG-optimal anywhere on the simplex. | Examples: M16 mining `u1` `gridBestIG={0:20,1:0,2:46}`; M17 partial AI `u1` `{0:11,1:0,2:55}`; M21 replication `u1` `{0:40,1:0,2:26}`; M22 testing `u1` `{0:33,1:0,2:33}`; M25 isolation `u2` `{0:12,1:47,2:7}`; M27 proof `u1` `{0:31,1:0,2:35}`; M28 decoys `u1` `{0:51,1:0,2:15}`; M29 launch `u1` `{0:52,1:0,2:14}`; M30 specialist hire `u1` `{0:38,1:0,2:28}`; M31 co-build `u1` `{0:25,1:0,2:41}`; M32 consult `u1` `{0:25,1:0,2:41}`; M34 verify `u1` `{0:25,1:0,2:41}`; M35 honeypot `u1` `{0:25,1:0,2:41}`; M36 revision interview `u1` `{0:25,1:0,2:41}`; M38 customization `u1` `{0:8,1:0,2:58}`; M39 suggest `u1` `{0:10,1:0,2:56}`; M40 treat-as-humans `u0` `{0:0,1:9,2:57}`; M42 contact `u1` `{0:10,1:0,2:56}`; M45 push `u1` `{0:38,1:5,2:23}`; M46 compose `u1` `{0:36,1:6,2:24}`. Structural cause: `A` is near-symmetric noisy-identity in 45/46 models, so IG is driven mostly by spread of `B[u]q(s)` rather than by a genuine probe. | Either redesign `A`/`B` so the claimed probe is actually IG-maximal, or rewrite epistemic prose to name the action that is IG-maximal and explain the pragmatic reason the chosen action wins. Add an automated claim-vs-IG check for named actions. |
| H8 | High | M31–M36, M37–M42, M45–M46; `evidence/models/Mxx/simulation.json` | Action diversity is partly mechanical cycling/forced alternation rather than belief-contingent exploration; policy entropy is near-deterministic in several models. | M31–M36 observed traces alternate `1,2,1,2,...` (M31/32/34/35/36 counts `[0,6,6]`, M33 `[0,6,2]`); M45/M46 have exactly `[4,4,4]` with identical traces; `policy_entropy_normalized_mean` is `0.036` (M08), `0.033` (M33), `0.058` (M35), `0.053` (M36), `0.081` (M31). | Review B self-transition/cycle structure so switches follow belief changes rather than a two-step loop; report policy margin and switch rationale in ModelAnnotation; do not rely on deterministic cycling to satisfy `distinct_actions ≥ 2`. |
| M1 | Medium | M10 `ideas/M10_multi-enterprise-agents/section.yaml:106-111` | Claim that accepting self-reported authority "produces little resolving evidence" is contradicted by the matrices. | `u1` (accept self-report) has the **highest** rollout mean IG (`0.429` vs `u0=0.399`, `u2=0.437` at D; rollout means `u1` highest at D; grid best IG `{0:22,1:18,2:26}` and mean IG `u0=.399,u1=.429,u2=.437`). Its avoidance is justified by pragmatic EU (`u1 EU=-0.659`), not by low IG. | Rewrite: "accepting self-report is pragmatically costly and dominated despite comparable information"; or lower its uncertainty/IG in `B`/`A`. |
| M2 | Medium | M13 `ideas/M13_swarm-at-frontier/section.yaml:101-105` | "a small team is tried before a large one" attributed to IG; matrices show large swarm has the highest mean IG and single agent has the most IG-optimal grid points. | Rollout mean IG `u0=.37, u1=.40, u2=.50`; `gridBestIG={0:31,1:18,2:17}`. At D, `u1` wins on EU (`0.64` vs `u2 .46`, `u0 .33`), not IG. | Attribute small-swarm preference to pragmatic EU/coordination cost and state that large swarms are the higher-IG action, or adjust `A`/`B`. |
| M3 | Medium | M15 `interop/chains.yaml:191` | Stale pre-v2 action name in chain rationale. | Rationale: "M15's validation decision—defer and stay silicon (u0)" but `section.yaml` action `u0` is "Sustain and stabilize cultures"; `u1` "Validate in drug discovery and testing". | Update the rationale to use the current `u0`/`u1`/`u2` semantics and re-check mapping. |
| M4 | Medium | M41→M42 `interop/chains.yaml:445-449` (also spanning edge 651) | Mapping/rationale mismatch: identity mapping sends `u1` "Scroll the global feed" to `o1` "Quote and availability gathered", and rationale says "passive scrolling stalls with offline vendors (o0/o1)" though `o1` is a gathered quote, not a stall. | Quote line 448: "while broadcast noise or passive scrolling stalls with offline vendors (o0/o1)"; target `o1` is "Quote and availability gathered". | Rewrite mapping/rationale, e.g. map `u0/u1` to `o0` (stall/unlisted) and `u2` to `o2`, or justify an explicit permutation. |
| S1 | Medium | 26 two-action models: M08, M09, M10, M11, M16, M17, M20, M21, M22, M24, M27–M42 | Every two-action model's third action is never optimal anywhere on the 0.1 belief-simplex grid; many are "strawman" status-quo/shortcut actions rather than real strategic alternatives. | For M08, M09, M11, M16, M17, M21, M22, M24, M27–M39, M41, M42: action `u0` has `gridBestEFE=0/231`; for M10 and M40 action `u1` has 0; for M20 action `u1` has 0; for M33 action `u0` has 0. Some prose acknowledges this ("dominated", "forgotten", "rarely selected"), but the POMDP effectively becomes 2-action and passes `distinct_actions=2`. | Where the source has three genuine levers, make the third competitive in at least some belief region (or explicitly document it as a deliberate dominated shortcut in `assumptions_and_limits` and ModelAnnotation); vary which index is dominated across ideas. |
| S2 | Medium | M01, M09, M12, M32, M33, M37, M42, M43 | Belief entropy rises sharply over the rollout despite the "inference problem" narrative; agents end less certain than they started. | `belief_entropy_reduction`: M09 `-0.589`, M12 `-0.581`, M01 `-0.544`, M43 `-0.527`, M37 `-0.521`, M33 `-0.475`, M42 `-0.380`, M32 `-0.343`; final belief entropy up to `0.82` (M09), `0.81` (M12/M43). | Check whether actions correctly concentrate belief; if exploration is intended, state explicitly that rising entropy is expected, otherwise tune `A` noise/B transitions and report final entropy in the model card. |
| S3 | Medium | M45, M26, M22, M23, M30 | Decisions occur near policy-posterior ties or at very low policy margin, so switching is weakly determined; M45 chooses carve at `D` despite narrative "push from default". | M45 at `D`: `p(u1)=0.475, p(u2)=0.524` (0.049 margin), observed `t0=u2`; M26 at `D`: `p(u0)=0.427, p(u1)=0.434` (0.007); min policy margins: M22 `0.047`, M23 `0.049`, M30 `0.044`. | Increase preference separation where a clear reading is claimed, or acknowledge near-ties and report policy margin; make `D` consistent with the stated first action. |
| S4 | Medium | M44, M01, M02, M21–M24, M26 | Weak gate margins / low epistemic contribution. | Preference gain: M44 `0.217`, M01 `0.369`, M02 `0.378` (threshold >0); mean chosen IG: M26 `0.194`, M24 `0.200`, M21 `0.222`, M23 `0.226`, M22 `0.249`; M20 action counts `[4,0,6]` with u1 never used. | Strengthen `C`/`B` contrast so preference gain is comfortably positive; ensure epistemic term actually contributes to selected actions or label model as primarily pragmatic. |
| S5 | Medium | M08, M09, M10, M11, M40, M44, M46 | Actor/action semantics drift from the source: strawman or invented actions/decision makers; M33 makes "public listing" optimal from unmatched/at `t0` though source frames public listing as a bad signal. | M08 `u0` conflates "share data or rent generic AI"; M09 `u0` "Push autonomously" is a strawman; M10 `u1` "Accept self-reported authority" is not a source action; M11 `u0` is current retrieval mode, not a strategic action; M40 action set is "treat as humans / block / design native"; M44/M46 invent an operator/thinker actor not in the essay. M33 `D=(.86,.10,.04)`, `Dprof` picks `u2` public listing `p=.995`, observed `t0=u2`. | Keep actor consistent with the contribution; replace strawman actions with the essay's actual levers or explicitly describe them as illustrative foils; for M33 either demote public listing (or make it clearly costly from `s0`) or state the contrarian tradeoff in `thesis`/limits. |
| P1 | Medium | M07–M30, M37–M46 (34 models) `model.gnn.md` Equations | Equations are largely boilerplate; most lack model-specific numbers or a worked one-step calculation, and the required numeric `C` substitution appears only in M01–M06 and M31–M36. | M07–M24, M25–M30, M37–M46 give generic `EU(u)=sum_o q(o|u)C[o]` without `C` values or per-action EU/IG; M01–M06 give explicit `-1.28 q(o0|u)+...`; M13–M18 write `A[o_t,:]`, M07–M12/M25–M30 use the wrong indexing above. | Add auto-generated number-masked equations from each model's actual `A/B/C/D/E`, and a worked `t=0` EU/IG/neg-EFE/policy-posterior table per model. |
| P2 | Medium | Corpus-wide `section.yaml` / `model.gnn.md` prose | Templated prose across unrelated ideas: repeated frames and n-grams. | 24 models use "expected state information gain"; 22 use "C prefers"; 17 use the literal `"information gain IG(u)=I(S';O)"`; 10 use "noisy readouts"; 21 models share the 6-gram "information gain ig u i s o"; M31–M36 policy readings share a sentence frame; M43–M46 epistemic values share a 6-gram structure. | Rewrite policy/epistemic prose from each model's actual optimal policies and IG rankings; avoid copying the same frame across a family. |
| P3 | Low | `interop/chains.yaml` vs `section.yaml` ports | 33 of 63 edges use a `semantic_type` not present in the target model's declared `consumes` port types, and chain rationales refer to action/observation prose rather than named ports; only one non-identity mapping exists. | Examples: M01→M02 edge `option` vs M02 consumes `['information','evidence']`; M32→M33 `trust` vs `['evidence','market']`; M41→M42 `trust` vs `['information','state']`. Section-loop coverage is correct (46/46, 6 loops, 63 edges, all mappings permutations). | Reconcile edge `semantic_type` with target port semantics or explicitly document that edge types are relationship labels; add a port-level mapping check. |
| P4 | Low | M15, M41→M42 interop rationales; M33/M44/M46 model prose | Stale interpretation text and source-fidelity footnotes. | M15 stale `u0` name; M41→M42 o1 mismatch; M44/M46 actors invented; M33 public listing tension. | Edit rationales/limits to match v2 semantics and state the illustrative actor explicitly. |
| P5 | Low | `manuscript/figures/models/*.png` labels | Cosmetic truncation of long labels in figures (e.g., observation labels clipped with "…" in M13/M27/M33/M43/M46). | Visual spot-check of M01, M13, M27, M33, M43, M46: panel values/labels match JSON, 6-panel structure, diagnostics, and gate status; no numerical mismatch found. | Optional label shortening/wrapping; no data change required. |

---

## (a) Hard errors / inconsistencies

1. **M05 semantic inversion (High).** `section.yaml:124-143` describes deploy-glasses (`u1`)
   as the high-information action and the bits-OS action (`u0`) as a fallback. Matrices give
   `s0` optimal neg-EFE to `u0` (`p=1.00`, `IG=.31`) and `u1` negative (`G=-.50`); grid
   IG-optimal counts `{0:42,1:18,2:6}`. This is a direct factual contradiction between prose
   and math; fix either the matrix/action labels or prose.
2. **M37 IG contradiction (High).** `section.yaml:132-137` says solo engagement has the
   "largest expected state information gain" and inviting friends is weak evidence. Computed
   rollout mean IG is `.23/.23/.27` (u0/u1/u2) and grid IG-optimal is `{0:10,1:0,2:56}`:
   inviting friends (`u2`) is the high-IG action; solo (`u1`) is never IG-optimal.
3. **M07–M12 equation indexing (High).** `A[:, o_t]` is not the likelihood over `s`; it is
   a column indexed by an observation. Replace with `A[o_t, :]` (as in M13–M18).
4. **M25–M30 equation indexing (High).** `A[:, s_t] * o_t` conflates a matrix column with
   the observed emission; replace with `A[o_t, s_t]` (as in M31–M36).
5. **M10 false epistemic justification (Medium).** "accepting self-reported authority produces
   little resolving evidence" is false: `u1` has the highest mean IG (`0.429` at D / rollout
   means `u1=.429` vs `u0=.399`, `u2=.437` at D per decomposition; grid mean IG `u1` highest),
   plus `gridBestIG` 18 points. Its dominance is pragmatic, not informational.
6. **M13 IG attribution (Medium).** Small team "tried before a large one" is not driven by
   IG: `gridBestIG={0:31,1:18,2:17}`, rollout mean IG `u2=.50 > u1=.40`.
7. **M15 interop stale action name (Medium).** `interop/chains.yaml:191` says `u0`
   "defer and stay silicon"; current `u0` is "Sustain and stabilize cultures".
8. **M41→M42 interop rationale (Medium).** `interop/chains.yaml:445-449` maps passive scrolling
   to `o1` and calls `o1` a stall, but `o1` is "Quote and availability gathered".

No structural/schema/normalization failures were found: canonical 13 sections/order,
12 variables, counts 3/3/3, `b_tensor_order`, A/B column sums, no zero rows/columns,
D/E sums, horizons, C/preference ordering, labels in StateSpaceBlock vs `section.yaml`,
verbatim excerpts, and active-inference fields all passed for 46/46.

---

## (b) Semantic-gaming / weak-model concerns

- **Matrix template families (High).** Exact `B` duplication across M31, M32, M34, M35, M36
  (`max|ΔB|=0.0`), exact `A` duplication across M31–M36; near-clone `B` in M01–M05 and
  M37–M42; M45/M46 near-clone `B` and identical action traces. This is the single largest
  quality defect: the v2 mandate to "design for this idea; do not leave template numbers
  unchanged" is only partly met.
- **Epistemic narrative vs IG (High, systemic).** In 27+ models the named "informative" action
  is not IG-maximal; in 20+ it is never IG-optimal on the simplex grid. Because `A` is nearly
  the same symmetric noisy-identity matrix across 45/46 models, IG is largely a function of
  predicted-state spread rather than a state-specific probe. This makes "exploration" claims
  unreliable and can be read as gate-gaming through `IG` labels rather than design.
- **Two-action reduction (Medium).** All 26 two-action models have one action never optimal
  on the belief-simplex grid; many are explicit strawmen (`u0` "status quo"/shortcut). The
  threshold `distinct_actions ≥ 2` is satisfied, but the 3×3×3 POMDP is effectively 2-action;
  a reviewer should not read action diversity as three meaningful strategies.
- **Cycling/low policy entropy (Medium).** M31–M36 alternate `1,2,...` deterministically;
  M08/M33/M35/M36 have policy entropy `0.033–0.078` (max policy probability `0.97–0.99`);
  M45/M46 produce identical `4,4,4` traces. Action switching is real at the simulator level but
  is not always evidence of belief-contingent choice.
- **Rising belief entropy (Medium).** Eight models end substantially more uncertain than they
  start (M01, M09, M12, M32, M33, M37, M42, M43; reductions `-0.34` to `-0.59`), which sits
  awkwardly with narratives about learning/verification unless explicitly framed as rational
  exploration.
- **Weak margins (Medium).** M44 preference gain `.217`; M01 `.369`; M02 `.378`; M45's first
  action comes from a `0.475/0.524` policy split; M26 prior split `.427/.434`; M22/M23/M30
  have minimum policy margins `<0.05`. Several "policy reading" claims are therefore not
  robustly supported by the seeded rollout.
- **Source semantics (Medium).** Several ideas have invented actors or strawman third
  actions (M08, M09, M10, M11, M40, M44, M46); M33 makes public listing optimal from `s0`
  though the source says the round should not be visibly for sale. Excerpts/theses/mechanisms
  are otherwise verbatim/factually faithful (only numeric-token check: "2027" added in M08
  request; no unsupported numbers found).

---

## (c) Prose / example-quality issues

- **Equations are mostly generic.** 34/46 lack model-specific numeric substitution; no model
  has a worked one-step EU/IG/neg-EFE table; M07–M12 and M25–M30 have the indexing errors above.
- **Template prose across models.** Repeated phrases and sentence frames ("C prefers", "expected
  state information gain", "within a small expected-free-energy margin", "should rarely be
  selected", "state-contingent", "noisy readouts") make independent ideas read like one
  template; M31–M36 and M43–M46 are the clearest clusters.
- **Interop port/edge taxonomy.** 33/63 chain edges use a `semantic_type` absent from the
  target's `consumes` port types; M15 rationale is stale; M41→M42 mapping/rationale is loose.
  Coverage itself is correct: 11 chains, 6 section loops partition all 46 exactly once, all
  mappings are permutations, only one non-identity mapping (`M24→M25 [0,2,1]`) which is
  correctly explained.
- **Figures/manuscript.** Six spot-checked figures (M01, M13, M27, M33, M43, M46) match their
  JSON values, panel labels, action strips, and gate status; all 46 manuscript model
  subsections match `active_inference_summary.json` on action counts and headline metrics
  (0 mismatches found). Cosmetic label truncation remains.
- **Fidelity.** All 46 `source.excerpt` values are verbatim substrings of corpus paragraphs;
  all model names match the frozen plan; all `thesis/request/mechanism/bottleneck` read
  faithfully to the paragraphs; no fabricated numbers other than a benign "2027" framing in
  M08.

---

## (d) What held up across all 46

- Canonical GNN sections/order, 3×3×3 shapes, `action_next_state_previous_state` declaration,
  normalized `A`/`B` columns, nondegenerate rows/columns, valid `C/D/E`, horizon/`ModelTimeHorizon`
  consistency, and schema compliance: **46/46**.
- Live GNN strict validation and repository validation: **46/46 PASS**.
- Live seeded PyMDP scoring: **46/46 PASS**; all evidence thresholds met; EFE recomputation
  max error `4.95e-07`; no summary/per-model/manuscript numeric mismatches.
- Active Inference reading fields are present, substantive, and model-specific enough to
  mention the correct state/observation/action vocabulary in every model; C ordering matches
  `gnn_model.preference` in every model; labels in comments match `section.yaml` in every model.
- Interoperability mechanics: 6 section loops cover M01–M46 exactly once, 63 typed edges,
  all `from`/`to` nodes in their chain steps, all mappings valid permutations, and the single
  non-identity rationale is accurate.
- Figures are generated from committed evidence and, in the spot-checked set, are internally
  consistent with matrices and rollouts.

---

## Per-model quick-status table

Flags: structural = canonical GNN/schema/matrix contract; labels = state/obs/action names and
C-ordering consistency; equation = equation-block check; semantic concern = substantive
narrative/math or duplicate-model concern (`Y` = needs attention, `N` = no material issue
found; notes flag minor issues).

| Model | Structural | Labels | Equation check | Semantic concern (Y/N + note) |
| --- | --- | --- | --- | --- |
| M01 | OK | OK | OK (numeric C) | N — consistent; belief entropy rises 0.16→0.70; near-clone B with M02/03/05 |
| M02 | OK | OK | OK (numeric C) | N — consistent; near-clone B/A family |
| M03 | OK | OK | OK (numeric C) | N — consistent; near-clone B/A family |
| M04 | OK | OK | OK (numeric C) | N — consistent; distinct B |
| M05 | OK | OK | OK (numeric C) | **Y — policy/epistemic claims inverted vs matrices; near-clone B family** |
| M06 | OK | OK | OK (numeric C) | N — consistent; A identical to M01/M02 |
| M07 | OK | OK | **INDEX `A[:, o_t]`** | Y — simulation claim; simulation `u0` never IG-optimal (grid 0) |
| M08 | OK | OK | **INDEX `A[:, o_t]`** | Y — reward-model `u1` low IG (grid 4); identical trace to M11; low policy entropy |
| M09 | OK | OK | **INDEX `A[:, o_t]`** | Y — calls `u1` lowest IG (grid 3); belief entropy rises strongly |
| M10 | OK | OK | **INDEX `A[:, o_t]`** | **Y — "self-report little evidence" contradicted (u1 max mean IG); dominant u1** |
| M11 | OK | OK | **INDEX `A[:, o_t]`** | Y — fuzzy search `u1` near-zero IG (grid 3); identical trace to M08 |
| M12 | OK | OK | **INDEX `A[:, o_t]`** | Y — "discourages introductions" vs `u2` max grid IG; entropy rises |
| M13 | OK | OK | OK | **Y — small-team IG attribution false (u2 mean IG .50); u2 used once** |
| M14 | OK | OK | OK | Y — trace collection `u1` never IG-optimal (grid 0); first action `u2` at D |
| M15 | OK | OK | OK | Y — interop rationale stale `u0` name; sustaining/validation not max IG |
| M16 | OK | OK | OK | Y — mining `u1` never IG-optimal (grid 0); dominant u0 explained |
| M17 | OK | OK | OK | Y — partial AI `u1` never IG-optimal (grid 0); dominant u0 explained |
| M18 | OK | OK | OK | N — consistent; distinct dynamics |
| M19 | OK | OK | OK | Y — inverse question `u1` low IG (grid 6) despite probing narrative |
| M20 | OK | OK | OK | N — consistent; near-flat IG; action `u1` never optimal |
| M21 | OK | OK | OK | Y — replication `u1` never IG-optimal (grid 0); dominant u0 explained; low IG |
| M22 | OK | OK | OK | Y — defensive swarm `u1` never IG-optimal (grid 0); near policy tie |
| M23 | OK | OK | OK | Y — containment `u1` lowest IG; near policy tie; low chosen IG |
| M24 | OK | OK | OK | Y — security investment `u1` lowest IG; low chosen IG `.20` |
| M25 | OK | OK | **INDEX `A[:, s_t] * o_t`** | Y — isolation `u2` least IG-optimal; policy otherwise matches [2,0,1] |
| M26 | OK | OK | **INDEX `A[:, s_t] * o_t`** | Y — vague epistemic claim; near-tie prior `.427/.434` |
| M27 | OK | OK | **INDEX `A[:, s_t] * o_t`** | Y — proof `u1` never IG-optimal; identical trace to M28; B near-clone family |
| M28 | OK | OK | **INDEX `A[:, s_t] * o_t`** | Y — decoys `u1` never IG-optimal; identical trace to M27; B near M29 |
| M29 | OK | OK | **INDEX `A[:, s_t] * o_t`** | Y — launch `u1` never IG-optimal; B near M28; dominant u0 explained |
| M30 | OK | OK | **INDEX `A[:, s_t] * o_t`** | Y — specialist hire `u1` never IG-optimal; near policy tie; dominant u0 |
| M31 | OK | OK | OK | **Y — exact B clone (M32/34/35/36); policy template; co-build u1 never IG-optimal** |
| M32 | OK | OK | OK | **Y — exact B clone; policy template; consult u1 never IG-optimal** |
| M33 | OK | OK | OK | **Y — public listing u2 chosen at t0 vs source caution; low policy entropy; u0 dominated** |
| M34 | OK | OK | OK | **Y — exact B clone; policy template; verify u1 never IG-optimal** |
| M35 | OK | OK | OK | **Y — exact B clone; policy template; honeypot u1 never IG-optimal; low entropy** |
| M36 | OK | OK | OK | **Y — exact B clone; policy template; revision interview u1 never IG-optimal; low entropy** |
| M37 | OK | OK | OK | **Y — solo IG claim false; near-clone B family; belief entropy rises .52** |
| M38 | OK | OK | OK | Y — customization u1 never IG-optimal; near-clone B family |
| M39 | OK | OK | OK | Y — suggest u1 never IG-optimal; near-clone B family; trace = M41 |
| M40 | OK | OK | OK | Y — treat-as-humans u0 never IG-optimal; B distinct; dominant u1 |
| M41 | OK | OK | OK | Y — scroll u1 never IG-optimal; near-clone B family; interop rationale o1 mismatch |
| M42 | OK | OK | OK | Y — contact u1 never IG-optimal; near-clone B family; entropy rises |
| M43 | OK | OK | OK | N — policy consistent; generic epistemic; belief entropy rises .527 |
| M44 | OK | OK | OK | N — consistent; lowest preference gain `.217`; actor invented |
| M45 | OK | OK | OK | **Y — push u1 lowest IG; near-tie t0 action; B/trace clone with M46** |
| M46 | OK | OK | OK | **Y — compose u1 lowest IG; identical trace to M45; actor invented** |

---

## Prioritized remediation for v3

### Targeted model edits (do first)

1. **M05** — reconcile policy/epistemic prose with matrices (or swap `u0`/`u1` semantics/B),
   because it is the clearest narrative–math inversion.
2. **M37** — fix the IG/epistemic claims and `s2` policy reading; the matrices make inviting
   friends the high-IG action, not solo engagement.
3. **M07–M12** — fix `A[:, o_t]` → `A[o_t, :]`; **M25–M30** — fix `A[:, s_t] * o_t` →
   `A[o_t, s_t]`.
4. **M31–M36** — break the exact `A`/`B` clone: give each idea distinct observation noise,
   transition structure, and dominated/competitive action profile; rewrite the shared policy
   template from each model's own matrices. Replace the five-way identical `B`.
5. **M01–M05, M37–M42, M45–M46** — de-duplicate `B`/`A`/action traces; especially M45/M46
   (identical rollout trace) and M08/M11, M27/M28, M39/M41.
6. **M10, M13, M14, M16, M17, M21, M22, M31, M32, M34–M36, M38–M42, M45, M46** — rewrite
   `epistemic_value` to name the actually IG-maximal action or change `B`/`A` so the claimed
   probe is informative. Add a test that extracts any action claimed "high-information /
   largest IG" and checks it against `compute_metrics` IG.
7. **M15** — update stale interop rationale; **M41→M42** — fix mapping/rationale; reconcile
   edge `semantic_type` with target `consumes` port types (or document the difference).
8. **M33** — address the public-listing tension (source says round should not be visibly for
   sale); **M44** — strengthen preference gain above the near-threshold `.217`; **M45/M46** —
   break the M45 initial policy tie and differentiate transition dynamics.

### Cross-corpus programmatic improvements (all 46)

- **Auto-numbered, model-specific equations** generated from the committed matrices: include
  explicit `C` substitution in `EU`, per-action `B[u]q(s)` and `A q(s')` terms, IG definition,
  and policy posterior with printed `gamma`; replace the generic blocks and fix both indexing
  errors centrally.
- **Worked one-step EFE table at `t=0`** from real matrices (columns: action, `q(s')`,
  `q(o)`, `EU`, `IG`, `neg-EFE`, `E[u]`, `q(pi=u)`), inserted per model in
  `model.gnn.md` or generated doc; this makes claims auditable and exposes false IG narratives.
- **State/action reachability + dominance summary** per model: which actions are optimal on
  the belief simplex, which are never optimal, and which actions are IG-maximal; surface
  whether the model is effectively 2-action.
- **Explicit meaning of each `B` column and each action slice** in generated model cards
  (currently prose is present but uneven; make it template-generated from labels and matrix
  values).
- **Design intent vs observed rollout separation** in the manuscript/model cards: label
  statements about intended switching separately from the seeded rollout, show policy
  posterior margins and action-entropy, and add a "not a unique optimum / near tie" flag.
- **Corpus-level near-duplicate checks in CI**: flag exact/near-identical `A`/`B`/action
  traces, duplicated long prose sentences, and any `epistemic_value` claim whose named action
  is not IG-maximal; keep the current structural/validator/scoring gates as-is.

---

*All computed values in this report were produced from the committed matrices and simulation
files at commit `731ffb4`; no model, section, evidence, figure, manuscript, or other file was
modified.*
