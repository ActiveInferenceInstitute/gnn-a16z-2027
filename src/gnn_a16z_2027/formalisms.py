"""Auto-numbered registry of canonical formalisms for gnn-a16z-2027.

This module is the single source of truth for the formal objects shared by the
manuscript, the catalog, and the worked-example evidence builder:

* the eight family definitions (generative model, belief updating, predicted
  distributions, expected utility, information gain, negative expected free
  energy and policy posterior, preference gain, entropy diagnostics,
  interoperability response rate),
* the four Active Inference quality gates and their stretch goals,
* the v2 refinement/evidence protocol and the paired interoperability
  evaluation protocol,
* the symbol/notation table, and
* every numbered display equation used by those objects.

Numbers are assigned by :func:`build_formalism_registry` from registry order;
callers never type ``Definition 3`` or ``(7)`` themselves.  Labels are stable
slugs (``def:generative-model``, ``eq:predicted-state``) so prose can carry
placeholders such as ``[[def:generative-model]]`` or ``[[eq:predicted-state]]``
that :func:`resolve_placeholders` turns into the current number.

Rendering targets
-----------------
* Markdown (the repository's Pandoc route): numbered display equations carry
  their number inside the math (``\\qquad \\text{(7)}``) so the number survives
  MathML conversion in HTML as well as PDF.
* LaTeX: real ``equation`` environments with ``\\tag{...}`` and ``\\label{...}``
  so ``\\eqref`` and ``\\hyperref`` resolve automatically in the PDF.

The registry is deliberately data-only apart from the small Markdown/LaTeX
renderers; it does not attempt to be a general typesetting engine.

Epistemic caveat
----------------
Every model in this repository is an illustrative factored categorical POMDP with
hand-authored prior matrices.  The gates and protocols below describe the
internal design and evidence pipeline; they do not make the models empirical
forecasts.
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any

from .active_inference import validate_matrices

DEFAULT_GAMMA = 16.0
DEFAULT_E: tuple[float, float, float] = (1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0)
N_STATES = 3
N_OBSERVATIONS = 3
N_ACTIONS = 3

KINDS: tuple[str, ...] = ("definition", "gate", "protocol", "equation", "table")
_KIND_LABELS = {
    "definition": "Definition",
    "gate": "Gate",
    "protocol": "Protocol",
    "equation": "Equation",
    "table": "Table",
}
_KIND_PREFIX = {
    "definition": "def",
    "gate": "gate",
    "protocol": "protocol",
    "equation": "eq",
    "table": "table",
}
_PREFIX_ALIASES = {
    "def": "definition",
    "definition": "definition",
    "gate": "gate",
    "protocol": "protocol",
    "eq": "equation",
    "equation": "equation",
    "table": "table",
}
_PLACEHOLDER_RE = re.compile(r"\[\[([A-Za-z]+):([A-Za-z0-9_.\-]+)\]\]")


class FormalismError(ValueError):
    """A formalism registry entry or render request is invalid."""


@dataclass(frozen=True)
class Equation:
    """A display equation with a globally assigned sequential number."""

    id: str
    latex_body: str
    number: int
    label: str

    @property
    def display(self) -> str:
        """Human-readable equation tag, e.g. ``(7)``."""
        return f"({self.number})"


@dataclass(frozen=True)
class FormalismEntry:
    """One numbered definition, gate, protocol, or table."""

    id: str
    kind: str
    number: int
    label: str
    tag: str
    title: str
    statement_md: str
    latex_body: str | None = None
    equations: tuple[Equation, ...] = ()
    symbols: tuple[str, ...] = ()
    caveat: str | None = None
    source_refs: tuple[str, ...] = ()
    rows: tuple[tuple[str, str], ...] = ()

    @property
    def slug(self) -> str:
        return f"{_KIND_PREFIX[self.kind]}:{self.id}"


@dataclass(frozen=True)
class FormalismRegistry:
    """Ordered registry with stable labels and automatic numbering."""

    entries: tuple[FormalismEntry, ...]
    symbols: tuple[tuple[str, str], ...] = ()

    def __iter__(self):
        return iter(self.entries)

    def __len__(self) -> int:
        return len(self.entries)

    def of_kind(self, kind: str) -> tuple[FormalismEntry, ...]:
        """Return entries of ``kind`` in canonical order."""
        if kind not in KINDS:
            raise FormalismError(f"unknown formalism kind {kind!r}; expected one of {KINDS}")
        return tuple(entry for entry in self.entries if entry.kind == kind)

    @property
    def equations(self) -> tuple[Equation, ...]:
        """All equations in global numbering order."""
        return tuple(eq for entry in self.entries for eq in entry.equations)

    def counts(self) -> dict[str, int]:
        """Counts per kind plus total equations."""
        counts = {kind: 0 for kind in KINDS}
        for entry in self.entries:
            counts[entry.kind] += 1
        counts["equation"] = len(self.equations)
        return counts

    def find(self, label: str) -> FormalismEntry | Equation:
        """Look up an entry or equation by stable label or bare id."""
        kind, ref = _parse_label(label)
        if kind == "equation":
            for entry in self.entries:
                for eq in entry.equations:
                    if eq.id == ref:
                        return eq
            raise KeyError(f"no equation with id {ref!r}")
        if kind is None:
            matches: list[FormalismEntry | Equation] = []
            for entry in self.entries:
                if entry.id == ref:
                    matches.append(entry)
                for eq in entry.equations:
                    if eq.id == ref:
                        matches.append(eq)
            if len(matches) == 1:
                return matches[0]
            if not matches:
                raise KeyError(f"no formalism with id {ref!r}")
            raise KeyError(f"ambiguous formalism id {ref!r}; use a prefixed label")
        for entry in self.entries:
            if entry.kind == kind and entry.id == ref:
                return entry
        raise KeyError(f"no {kind} with id {ref!r}")

    def resolve_ref(self, label: str, *, style: str = "long", fmt: str = "text") -> str:
        """Resolve a label such as ``eq:predicted-state`` or ``def:generative-model``.

        ``style="long"`` yields ``Equation (7)`` / ``Definition 1``;
        ``style="short"`` yields ``(7)`` / ``Definition 1``.  ``fmt="latex"``
        yields ``\\eqref{eq:...}`` or ``\\hyperref[def:...]{Definition 1}``.
        """
        if style not in {"long", "short"}:
            raise FormalismError(f"unknown reference style {style!r}")
        if fmt not in {"text", "latex"}:
            raise FormalismError(f"unknown reference format {fmt!r}")
        obj = self.find(label)
        if isinstance(obj, Equation):
            if fmt == "latex":
                return f"\\eqref{{{obj.label}}}"
            return f"Equation {obj.display}" if style == "long" else obj.display
        if fmt == "latex":
            return f"\\hyperref[{obj.label}]{{{obj.tag}}}"
        return obj.tag

    def numbering(self) -> dict[str, Any]:
        """Compact machine-readable numbering summary."""
        return {
            "counts": self.counts(),
            "definitions": [
                {"number": entry.number, "label": entry.label, "id": entry.id}
                for entry in self.of_kind("definition")
            ],
            "gates": [
                {"number": entry.number, "label": entry.label, "id": entry.id}
                for entry in self.of_kind("gate")
            ],
            "protocols": [
                {"number": entry.number, "label": entry.label, "id": entry.id}
                for entry in self.of_kind("protocol")
            ],
            "tables": [
                {"number": entry.number, "label": entry.label, "id": entry.id}
                for entry in self.of_kind("table")
            ],
            "equations": [
                {"number": eq.number, "label": eq.label, "id": eq.id}
                for eq in self.equations
            ],
        }


# ---------------------------------------------------------------------------
# Registry content
# ---------------------------------------------------------------------------


def _specs() -> list[dict[str, Any]]:
    """Raw specs; numbers and labels are assigned by build_formalism_registry."""
    return [
        {
            "id": "symbols",
            "kind": "table",
            "title": "Symbol and notation conventions",
            "statement_md": (
                "The registry uses one orientation and one sign convention throughout. "
                "All logarithms are natural (nats) unless stated otherwise; probability "
                "vectors are rows or columns exactly as named below."
            ),
            "rows": (
                ("$s = (s_1,\\dots,s_F)$", "Joint hidden state over $F$ state factors; each factor has its own categorical levels."),
                ("$o = (o_1,\\dots,o_M)$", "Joint observation over $M$ observation modalities; each modality has its own categorical outcomes."),
                ("$u \\in \\{0,\\dots,A-1\\}$", "Action index for the single control factor; $A$ ranges from 2 to 4 across models."),
                ("$\\pi$", "Policy variable; $q(\\pi=u)$ is the horizon-1 policy posterior."),
                (
                    "$A[o,s] = P(o \\mid s)$",
                    "Likelihood matrix, rows observations and columns hidden states; every column sums to 1.",
                ),
                (
                    "$B[u,s',s] = P(s' \\mid s,u)$",
                    "Transition tensor in action-slice order; rows next state, columns previous state; "
                    "every previous-state column within a slice sums to 1.",
                ),
                (
                    "$C[o]$",
                    "Real log-preference over observations in nats; unnormalized, only differences matter.",
                ),
                ("$D[s]$", "Initial hidden-state prior over the joint state; nonnegative and sums to 1."),
                ("$E[u]$", "Habit/policy prior over actions; nonnegative and sums to 1."),
                ("$q_t(s)$", "Posterior belief after observing $o_t$; $q_0$ is posterior after the first observation."),
                ("$q(s' \\mid u)$", "Predicted next-state distribution for action $u$ from the current belief."),
                ("$q(o \\mid u)$", "Predicted observation distribution for action $u$."),
                ("$EU(u)$", "Expected utility: expected log-preference under $q(o \\mid u)$."),
                ("$IG(u)$", "Expected state information gain: mutual information $I(S';O)$ under action $u$."),
                (
                    "$\\mathrm{negEFE}(u)$",
                    "One-step negative expected free energy in the PyMDP 1.0 convention: "
                    "$EU(u)+IG(u)=-G(u)$.",
                ),
                ("$\\gamma$", "Policy precision; default 16.0 in the committed evidence."),
                ("$\\ln$", "Natural logarithm; terms with zero probability contribute 0, so $0\\ln 0 = 0$."),
            ),
            "caveat": None,
            "source_refs": (
                "docs/active_inference_metrics.md",
                "docs/interoperability.md",
                "manuscript/02_methods.md",
            ),
        },
        {
            "id": "generative-model",
            "kind": "definition",
            "title": "Generative model on the factored categorical family",
            "statement_md": (
                "The family is a factored categorical partially observable Markov decision process. "
                "Each model declares $F$ state factors $s_f$ with levels $n_f$, $M$ observation "
                "modalities $o_m$ with outcomes $m_m$, and one control factor with $A$ actions. Its "
                "parameters are the factorized initial priors $D_f[s_f]$, the action-conditioned "
                "factor transitions $B_f[u,s_f',s_f] = P(s_f' \\mid s_f,u)$ (action slice, rows next "
                "state, columns previous state), the modality likelihoods "
                "$A_m[o_m,\\mathbf{s}] = P(o_m \\mid s_1,\\dots,s_F)$ over all state factors, the "
                "modality log-preferences $C_m[o_m]$ in nats, and the action habit prior $E[u]$. "
                "The joint likelihood and transition are products over modalities and factors, "
                "yielding joint matrices $A[o,s]$ and $B[u,s',s]$ used by evidence extraction and "
                "simulation. Given an action sequence, the state-observation sample path factorizes "
                "as [[eq:sample-path]], with the conditional independences in "
                "[[eq:conditional-independence]]. Policies are not part of the generative model; "
                "they are the variational posterior over actions in [[def:negative-efe-policy]]."
            ),
            "equations": (
                {
                    "id": "sample-path",
                    "latex": (
                        "P(o_{0:T-1}, s_{0:T-1} \\mid u_{0:T-2}) = D(s_0) "
                        "\\prod_{t=0}^{T-1} A(o_t \\mid s_t) "
                        "\\prod_{t=0}^{T-2} B(s_{t+1} \\mid s_t, u_t)"
                    ),
                },
                {
                    "id": "conditional-independence",
                    "latex": (
                        "o_t \\perp (s_{<t}, o_{<t}) \\mid s_t, \\qquad "
                        "s_{t+1} \\perp s_{<t} \\mid (s_t, u_t)"
                    ),
                },
            ),
            "symbols": ("s", "o", "u", "A", "B", "C", "D", "E"),
            "caveat": (
                "Every model in this repository is an illustrative factored categorical POMDP with "
                "hand-authored prior matrices, not an empirical forecast."
            ),
            "source_refs": (
                "src/gnn_a16z_2027/active_inference.py",
                "docs/active_inference_metrics.md",
                "manuscript/02_methods.md",
            ),
        },
        {
            "id": "belief-updating",
            "kind": "definition",
            "title": "Variational belief updating",
            "statement_md": (
                "Belief updating is exact categorical filtering, not a gradient-descent "
                "approximation. At $t=0$ the prior is $D$ and the first observation yields "
                "[[eq:initial-posterior]]. For $t \\ge 1$, after action $u_{t-1}$ the previous "
                "posterior is propagated through $B[u_{t-1}]$, then the new observation updates it "
                "in [[eq:propagated-posterior]]. This is the empirical-prior convention used by "
                "the committed PyMDP evidence: `simulation.json` stores `beliefs[t]` as the "
                "posterior after observing $o_t$, so `beliefs[0]` equals "
                "[[eq:initial-posterior]], not $D$. The update is undefined only when the "
                "observation has zero probability under the predicted prior; the committed "
                "evidence matrices do not trigger that case."
            ),
            "equations": (
                {
                    "id": "initial-posterior",
                    "latex": (
                        "q_0(s) = \\frac{A[o_0,s]\\,D(s)}"
                        "{\\sum_{s'} A[o_0,s']\\,D(s')}"
                    ),
                },
                {
                    "id": "propagated-posterior",
                    "latex": (
                        "p_t(s) = \\sum_{s_{t-1}} B[u_{t-1}, s, s_{t-1}]\\,q_{t-1}(s_{t-1}), "
                        "\\qquad q_t(s) = \\frac{A[o_t,s]\\,p_t(s)}"
                        "{\\sum_{s'} A[o_t,s']\\,p_t(s')}"
                    ),
                },
            ),
            "symbols": ("q_t", "p_t", "D", "A", "B"),
            "caveat": (
                "The convention is the one recorded by the committed PyMDP rollouts; it is not a "
                "claim that every Active Inference implementation uses the same empirical prior."
            ),
            "source_refs": (
                "src/gnn_a16z_2027/active_inference.py",
                "docs/active_inference_metrics.md",
                "docs/interoperability.md",
            ),
        },
        {
            "id": "predicted-distributions",
            "kind": "definition",
            "title": "Predicted distributions and expected utility",
            "statement_md": (
                "For a current belief $q(s)$, action $u$ induces the predicted next-state "
                "distribution [[eq:predicted-state]] and predicted observation distribution "
                "[[eq:predicted-observation]]. Expected utility [[eq:expected-utility]] is the "
                "expected log-preference under $q(o \\mid u)$; because $C$ is a log-preference "
                "vector, $EU$ is a linear payoff in nats, not a KL divergence or a risk term. "
                "Only differences of $C$ matter."
            ),
            "equations": (
                {
                    "id": "predicted-state",
                    "latex": (
                        "q(s' \\mid u) = \\sum_{s} B[u,s',s]\\,q(s)"
                    ),
                },
                {
                    "id": "predicted-observation",
                    "latex": (
                        "q(o \\mid u) = \\sum_{s'} A[o,s']\\,q(s' \\mid u)"
                    ),
                },
                {
                    "id": "expected-utility",
                    "latex": (
                        "EU(u) = \\sum_{o} q(o \\mid u)\\,C[o]"
                    ),
                },
            ),
            "symbols": ("q(s'|u)", "q(o|u)", "EU", "C"),
            "caveat": None,
            "source_refs": (
                "src/gnn_a16z_2027/active_inference.py",
                "docs/active_inference_metrics.md",
            ),
        },
        {
            "id": "information-gain",
            "kind": "definition",
            "title": "Expected state information gain",
            "statement_md": (
                "Expected state information gain is the mutual information between the predicted "
                "next hidden state $S'$ and the predicted observation $O$ under action $u$, "
                "computed from the joint $q(s' \\mid u)\\,A[o,s']$. It appears as "
                "[[eq:information-gain]], equivalently as the expected reduction in state entropy "
                "[[eq:entropy-decomposition]] using the conditional posterior "
                "[[eq:conditional-state-posterior]]. Terms with zero joint or zero marginal "
                "contribute zero "
                "($0 \\ln 0 = 0$). This is PyMDP's hidden-state information gain with parameter "
                "information gain disabled; it is not expected parameter information."
            ),
            "equations": (
                {
                    "id": "information-gain",
                    "latex": (
                        "IG(u) = I(S';O) = \\sum_{s'}\\sum_{o} "
                        "q(s' \\mid u)\\,A[o,s']\\,"
                        "\\ln\\!\\left(\\frac{A[o,s']}{q(o \\mid u)}\\right)"
                    ),
                },
                {
                    "id": "entropy-decomposition",
                    "latex": (
                        "IG(u) = H\\big(q(s' \\mid u)\\big) - "
                        "\\sum_{o} q(o \\mid u)\\,H\\big(q(s' \\mid u,o)\\big)"
                    ),
                },
                {
                    "id": "conditional-state-posterior",
                    "latex": (
                        "q(s' \\mid u,o) = \\frac{A[o,s']\\,q(s' \\mid u)}{q(o \\mid u)}"
                    ),
                },
            ),
            "symbols": ("IG", "I(S';O)", "H"),
            "caveat": (
                "This is state information gain only. The repository does not enable parameter "
                "information gain, and it does not use the risk-plus-ambiguity form of EFE."
            ),
            "source_refs": (
                "src/gnn_a16z_2027/active_inference.py",
                "docs/active_inference_metrics.md",
                "manuscript/02_methods.md",
            ),
        },
        {
            "id": "negative-efe-policy",
            "kind": "definition",
            "title": "One-step negative expected free energy and policy posterior",
            "statement_md": (
                "The one-step negative expected free energy under the PyMDP 1.0 sign convention "
                "is [[eq:negative-efe]]: `neg-EFE(u) = EU(u) + IG(u) = -G(u)`. The policy "
                "posterior is [[eq:policy-posterior]], with default precision $\\gamma = 16$ and "
                "habit prior $E$; when $E$ is omitted the implementation uses a uniform prior over "
                "the model's actions. The numerically stable log-space form is "
                "[[eq:policy-log-softmax]]. PyMDP 1.0's historical `expected_free_energy` field "
                "stores `neg-EFE` unchanged under its enabled utility and state-information "
                "terms; it is not the risk-plus-ambiguity form of expected free energy."
            ),
            "equations": (
                {
                    "id": "negative-efe",
                    "latex": (
                        "\\mathrm{negEFE}(u) = EU(u) + IG(u) = -G(u)"
                    ),
                },
                {
                    "id": "policy-posterior",
                    "latex": (
                        "q(\\pi = u) = \\frac{E[u]\\,\\exp\\!\\big(\\gamma\\,"
                        "\\mathrm{negEFE}(u)\\big)}{\\sum_{v} E[v]\\,"
                        "\\exp\\!\\big(\\gamma\\,\\mathrm{negEFE}(v)\\big)}"
                    ),
                },
                {
                    "id": "policy-log-softmax",
                    "latex": (
                        "q(\\pi = u) = \\mathrm{softmax}_{v}\\!\\big("
                        "\\gamma\\,\\mathrm{negEFE}(v) + \\ln E[v]\\big)[u]"
                    ),
                },
            ),
            "symbols": ("negEFE", "G", "$q(\\pi=u)$", "$\\gamma$", "E"),
            "caveat": (
                "The sign convention is PyMDP 1.0's historical neg-EFE, not a generic EFE claim. "
                "Do not compare these values with risk-plus-ambiguity EFE without an explicit "
                "sign and convention mapping."
            ),
            "source_refs": (
                "src/gnn_a16z_2027/active_inference.py",
                "docs/active_inference_metrics.md",
                "evidence/README.md",
            ),
        },
        {
            "id": "preference-gain",
            "kind": "definition",
            "title": "Preference gain",
            "statement_md": (
                "Let the prior-predictive observation distribution under the initial prior $D$ be "
                "[[eq:prior-predictive]]. The realized mean log-preference over a rollout of "
                "length $T$ is $(1/T)\\sum_t C[o_t]$, and preference gain is "
                "[[eq:preference-gain]]. A positive value means the "
                "realized observations are preferred relative to what the initial prior would "
                "produce without adaptive action; it is a within-model diagnostic, not an "
                "empirical improvement."
            ),
            "equations": (
                {
                    "id": "prior-predictive",
                    "latex": (
                        "q_{\\mathrm{prior}}(o) = \\sum_{s} A[o,s]\\,D(s)"
                    ),
                },
                {
                    "id": "preference-gain",
                    "latex": (
                        "PG = \\frac{1}{T}\\sum_{t=0}^{T-1} C[o_t] - "
                        "\\sum_{o} q_{\\mathrm{prior}}(o)\\,C[o]"
                    ),
                },
            ),
            "symbols": ("q_prior(o)", "PG", "C"),
            "caveat": None,
            "source_refs": (
                "src/gnn_a16z_2027/active_inference.py",
                "docs/active_inference_metrics.md",
            ),
        },
        {
            "id": "entropy-diagnostics",
            "kind": "definition",
            "title": "Normalized entropy diagnostics",
            "statement_md": (
                "For a probability vector $p$ on $n$ categories, Shannon entropy and its "
                "normalized form are [[eq:shannon-entropy]] and [[eq:normalized-entropy]], with "
                "$0 \\ln 0 = 0$, with $n$ the number of actions for action histograms and policies "
                "and the joint state count for beliefs. The diagnostics use "
                "the action histogram over a rollout, each timestep's policy posterior, and each "
                "posterior belief vector. Belief-entropy reduction is "
                "[[eq:belief-entropy-reduction]]; a negative value means uncertainty increased, "
                "which an epistemic policy can rationally cause."
            ),
            "equations": (
                {
                    "id": "shannon-entropy",
                    "latex": (
                        "H(p) = -\\sum_{i} p_i \\ln p_i, \\qquad 0\\ln 0 = 0"
                    ),
                },
                {
                    "id": "normalized-entropy",
                    "latex": (
                        "H_{\\mathrm{norm}}(p) = \\frac{H(p)}{\\ln n}, \\qquad "
                        "H_{\\mathrm{norm}} \\in [0,1]"
                    ),
                },
                {
                    "id": "belief-entropy-reduction",
                    "latex": (
                        "\\Delta H_{\\mathrm{belief}} = "
                        "H_{\\mathrm{norm}}\\big(q_0\\big) - "
                        "H_{\\mathrm{norm}}\\big(q_{T-1}\\big)"
                    ),
                },
            ),
            "symbols": ("H", "H_norm", "$\\Delta H_{\\mathrm{belief}}$"),
            "caveat": None,
            "source_refs": (
                "src/gnn_a16z_2027/active_inference.py",
                "docs/active_inference_metrics.md",
            ),
        },
        {
            "id": "response-rate",
            "kind": "definition",
            "title": "Interoperability response rate and coverage",
            "statement_md": (
                "For a typed chain edge $e$ from an upstream to a downstream model, a seed set "
                "$Z$, and horizon $T$, let $a^c_{z,t}$ be the downstream action in the coupled "
                "run and $a^b_{z,t}$ its action in the uncoupled generative baseline under the "
                "same aligned action-sampling stream. The edge response rate is "
                "[[eq:response-rate]]. A chain's mean response rate is the unweighted mean over "
                "its edges, and the corpus summary is the unweighted mean over all edges across "
                "all executed chains, not the mean of chain means "
                "[[eq:mean-response-rate]]. Coverage is [[eq:coverage]]: every expected code must "
                "appear in at least "
                "one executed chain for a complete run. Response rates are paired "
                "policy-sensitivity indicators under one mapping, one temperature, and one seed "
                "set; they are not causal effect sizes or empirical evidence."
            ),
            "equations": (
                {
                    "id": "response-rate",
                    "latex": (
                        "r_e = \\frac{1}{|Z|\\,T}\\sum_{z \\in Z}\\sum_{t=0}^{T-1} "
                        "\\mathbf{1}\\!\\left[a^{c}_{z,t} \\neq a^{b}_{z,t}\\right]"
                    ),
                },
                {
                    "id": "mean-response-rate",
                    "latex": (
                        "\\bar{r}_{C} = \\frac{1}{|E_C|}\\sum_{e \\in E_C} r_e, \\qquad "
                        "\\bar{r} = \\frac{1}{|E|}\\sum_{e \\in E} r_e"
                    ),
                },
                {
                    "id": "coverage",
                    "latex": (
                        "\\mathrm{coverage} = "
                        "\\frac{|\\{c \\in \\mathcal{C} : c \\text{ appears in an executed chain}\\}|}"
                        "{|\\mathcal{C}|}"
                    ),
                },
            ),
            "symbols": ("r_e", "$\\bar{r}_C$", "$\\bar{r}$", "Z", "T", "m_e"),
            "caveat": (
                "A response rate is an internal synthetic sensitivity measure under one horizon-1 "
                "agent, one mapping per edge, one softmax temperature, and one deterministic seed "
                "set. It is not a causal estimate, effect size, or forecast."
            ),
            "source_refs": (
                "docs/interoperability.md",
                "src/gnn_a16z_2027/interop.py",
                "evidence/interop_results.json",
            ),
        },
        {
            "id": "two-step-verification",
            "kind": "definition",
            "title": "Two-step belief update and arithmetic verification",
            "statement_md": (
                "The worked-example builder verifies both the t=0 policy arithmetic and the next "
                "Bayesian update against the committed PyMDP rollout. For the recorded first action "
                "$u_0$ and second observation $o_1$, the predicted next-state distribution after "
                "acting is [[eq:t1-prediction]] and the posterior after observing $o_1$ is "
                "[[eq:t1-posterior]]. The t=0 expected utility decomposes into observation terms "
                "$q(o \\mid u)\\,C[o]$, and the state information gain decomposes into "
                "per-state-observation contributions "
                "$g_{s',o}(u) = q(s' \\mid u)\\,A[o,s']\\,\\ln(A[o,s'] / q(o \\mid u))$, with "
                "zero-probability terms contributing zero; the terms must sum to the reported "
                "`EU(u)` and `IG(u)`. The builder records both decompositions and compares "
                "[[eq:t1-prediction]]–[[eq:t1-posterior]] with PyMDP's committed `beliefs[1]`, "
                "failing loudly if any error exceeds the tolerance. This is an arithmetic and "
                "provenance check on illustrative matrices, not a new simulation or empirical test."
            ),
            "equations": (
                {
                    "id": "t1-prediction",
                    "latex": (
                        "p_1(s) = \\sum_{s_0} B[u_0, s, s_0]\\,q_0(s_0)"
                    ),
                },
                {
                    "id": "t1-posterior",
                    "latex": (
                        "q_1(s) = \\frac{A[o_1,s]\\,p_1(s)}"
                        "{\\sum_{s'} A[o_1,s']\\,p_1(s')}"
                    ),
                },
            ),
            "symbols": ("p_1", "q_1", "u_0", "o_1", "q(o|u)", "g_{s',o}(u)"),
            "caveat": (
                "The two-step check verifies exact categorical filtering on illustrative priors "
                "against the recorded PyMDP rollout; it is not an empirical forecast or a validation "
                "of the source essay."
            ),
            "source_refs": (
                "scripts/build_worked_examples.py",
                "docs/formalisms.md",
                "manuscript/02_methods.md",
            ),
        },
        {
            "id": "quality",
            "kind": "gate",
            "title": "Active Inference quality gates",
            "statement_md": (
                "A model passes the v2 Active Inference design gates when its default seeded "
                "rollout satisfies all four criteria:\n\n"
                "1. Distinct actions at least 2 (stretch: all available actions used).\n"
                "2. Maximum single-action share at most 0.80 (stretch: at most 0.60).\n"
                "3. Preference gain strictly greater than 0 ([[def:preference-gain]]).\n"
                "4. EFE recomputation error at most $10^{-2}$ "
                "([[def:negative-efe-policy]]).\n\n"
                "The thresholds are the module constants `MIN_DISTINCT_ACTIONS = 2`, "
                "`MAX_SINGLE_ACTION_SHARE = 0.80`, `MIN_PREFERENCE_GAIN = 0.0`, and "
                "`MAX_EFE_RECOMPUTATION_ERROR = 1e-2` in `active_inference.py`. Stretch goals are "
                "reported but not pass/fail: all available actions used, healthy normalized action "
                "entropy, positive mean chosen information gain, and belief-entropy reduction or "
                "maintained low uncertainty. These are design targets chosen after observing the "
                "v1 baseline; they detect passive, single-action collapse, not empirical quality "
                "or truth."
            ),
            "symbols": ("distinct_actions", "max_action_share", "PG", "efe_error"),
            "caveat": (
                "Passing the gates demonstrates state-contingent action selection under "
                "illustrative priors only. It is not calibration, external validation, or evidence "
                "that any a16z thesis is true."
            ),
            "source_refs": (
                "src/gnn_a16z_2027/active_inference.py",
                "docs/v2_active_inference_refinement.md",
                "docs/active_inference_metrics.md",
            ),
        },
        {
            "id": "refinement-evidence",
            "kind": "protocol",
            "title": "V2 refinement and evidence protocol",
            "statement_md": (
                "The v2 refinement and evidence protocol is the reproducible sequence used to turn "
                "an authored model into committed evidence:\n\n"
                "1. Author or refine `ideas/Mxx_<slug>/model.gnn.md` and `section.yaml`: matrices, "
                "equations, and the `active_inference` reading.\n"
                "2. Validate structure and schema with `scripts/validate_repo.py --codes ... --gnn "
                "--verbose`, including GNN strict validation.\n"
                "3. Score in process with `scripts/score_active_inference.py --codes ... "
                "--thresholds`; iterate until the four [[gate:quality]] criteria pass.\n"
                "4. Collect official evidence with `scripts/collect_evidence.py`: `gnn render`, "
                "the generated PyMDP script, and the simulation.\n"
                "5. Recompute diagnostics and summaries with "
                "`scripts/analyze_active_inference.py --label v2_refined`.\n"
                "6. Build figures and the manuscript from committed evidence with "
                "`scripts/build_visualizations.py` and `scripts/build_paper.py`.\n\n"
                "Only step 4 writes the authoritative rollout; steps 3 and 5 must agree with it "
                "within the EFE tolerance. No evidence file is hand-edited."
            ),
            "symbols": (),
            "caveat": (
                "The protocol records what the pipeline did. It does not validate the source "
                "essay's real-world claim or turn illustrative priors into empirical evidence."
            ),
            "source_refs": (
                "docs/v2_active_inference_refinement.md",
                "AGENTS.md",
                "scripts/collect_evidence.py",
                "scripts/analyze_active_inference.py",
            ),
        },
        {
            "id": "interop-evaluation",
            "kind": "protocol",
            "title": "Paired interoperability evaluation protocol",
            "statement_md": (
                "For each chain and seed, the paired interoperability evaluation protocol is:\n\n"
                "1. Parse every model's factorized parameters from `InitialParameterization`, compose the "
                "joint matrices, and validate the factored POMDP contract.\n"
                "2. Run each root generatively: $s_0 \\sim D$, $o_t \\sim A[:,s_t]$, an action from "
                "the horizon-1 policy, then $s_{t+1} \\sim B[u_t,:,s_t]$.\n"
                "3. For each coupled child with incoming edge $e$, set $o_t = m_e(u_t^{\\text{up}})$, "
                "update the belief, choose an action, and propagate the belief prior through its "
                "own chosen action.\n"
                "4. Run each node as an uncoupled baseline for the same $T$ and seed, using the "
                "same aligned action RNG stream.\n"
                "5. Compare coupled and baseline downstream actions with [[def:response-rate]] and "
                "aggregate per-edge, per-chain, and corpus response rates plus coverage.\n\n"
                "The protocol is deterministic given chains, steps, seeds, and model files; it is "
                "a mechanism demonstration, not a forecast or causal estimate."
            ),
            "symbols": ("m_e", "r_e", "Z", "T"),
            "caveat": (
                "Coupled versus baseline differences are induced by the chosen typed mapping and "
                "the aligned RNG design. They do not measure real-world influence between domains."
            ),
            "source_refs": (
                "docs/interoperability.md",
                "src/gnn_a16z_2027/interop.py",
                "interop/chains.yaml",
            ),
        },
    ]


def build_formalism_registry() -> FormalismRegistry:
    """Build the canonical registry with automatic numbering and stable labels."""
    counts = {kind: 0 for kind in KINDS}
    equation_number = 0
    entries: list[FormalismEntry] = []
    symbols: tuple[tuple[str, str], ...] = ()
    seen_ids: set[str] = set()
    seen_labels: set[str] = set()

    for spec in _specs():
        kind = spec["kind"]
        if kind not in KINDS:
            raise FormalismError(f"unknown kind {kind!r}")
        if spec["id"] in seen_ids:
            raise FormalismError(f"duplicate formalism id {spec['id']!r}")
        seen_ids.add(spec["id"])
        counts[kind] += 1
        number = counts[kind]
        label = f"{_KIND_PREFIX[kind]}:{spec['id']}"
        if label in seen_labels:
            raise FormalismError(f"duplicate label {label!r}")
        seen_labels.add(label)
        equations: list[Equation] = []
        for eq_spec in spec.get("equations", ()):
            equation_number += 1
            eq_label = f"eq:{eq_spec['id']}"
            if eq_label in seen_labels:
                raise FormalismError(f"duplicate equation label {eq_label!r}")
            seen_labels.add(eq_label)
            equations.append(
                Equation(
                    id=eq_spec["id"],
                    latex_body=eq_spec["latex"],
                    number=equation_number,
                    label=eq_label,
                )
            )
        entry = FormalismEntry(
            id=spec["id"],
            kind=kind,
            number=number,
            label=label,
            tag=f"{_KIND_LABELS[kind]} {number}",
            title=spec["title"],
            statement_md=spec["statement_md"],
            latex_body=spec.get("latex_body"),
            equations=tuple(equations),
            symbols=tuple(spec.get("symbols", ())),
            caveat=spec.get("caveat"),
            source_refs=tuple(spec.get("source_refs", ())),
            rows=tuple(spec.get("rows", ())),
        )
        entries.append(entry)
        if kind == "table" and entry.rows:
            symbols = entry.rows

    return FormalismRegistry(entries=tuple(entries), symbols=symbols)


_DEFAULT_REGISTRY: FormalismRegistry | None = None


def default_registry() -> FormalismRegistry:
    """Return the module-level canonical registry (built once)."""
    global _DEFAULT_REGISTRY
    if _DEFAULT_REGISTRY is None:
        _DEFAULT_REGISTRY = build_formalism_registry()
    return _DEFAULT_REGISTRY


def _parse_label(label: str) -> tuple[str | None, str]:
    text = label.strip()
    if text.startswith("[[") and text.endswith("]]"):
        text = text[2:-2]
    if ":" in text:
        prefix, ref = text.split(":", 1)
        kind = _PREFIX_ALIASES.get(prefix.lower())
        if kind is None:
            raise KeyError(f"unknown reference prefix {prefix!r}; use def, gate, protocol, eq, or table")
        return kind, ref
    return None, text


def resolve_ref(
    label: str,
    registry: FormalismRegistry | None = None,
    *,
    style: str = "long",
    fmt: str = "text",
) -> str:
    """Resolve a stable label against the canonical (or supplied) registry."""
    return (registry or default_registry()).resolve_ref(label, style=style, fmt=fmt)


def resolve_placeholders(
    text: str,
    registry: FormalismRegistry | None = None,
    *,
    fmt: str = "text",
) -> str:
    """Replace ``[[kind:id]]`` placeholders with their resolved reference text."""
    reg = registry or default_registry()

    def replace(match: re.Match[str]) -> str:
        label = f"{match.group(1)}:{match.group(2)}"
        return reg.resolve_ref(label, fmt=fmt)

    return _PLACEHOLDER_RE.sub(replace, text)


# ---------------------------------------------------------------------------
# Rendering helpers
# ---------------------------------------------------------------------------


def _latex_escape(text: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "—": "---",
        "–": "--",
        "’": "'",
        "“": "``",
        "”": "''",
        "∞": "$\\infty$",
        "→": "$\\to$",
        "≥": "$\\ge$",
        "≤": "$\\le$",
        "×": "$\\times$",
        "∝": "$\\propto$",
        "π": "$\\pi$",
        "γ": "$\\gamma$",
        "Δ": "$\\Delta$",
        "Σ": "$\\Sigma$",
        "∈": "$\\in$",
        "≠": "$\\neq$",
        "∼": "$\\sim$",
    }
    return "".join(replacements.get(char, char) for char in text)


def md_inline_to_latex(text: str) -> str:
    """Convert the limited inline Markdown used by registry text to LaTeX.

    Math ``$...$`` is preserved, code spans become ``\\texttt{...}``, bold and
    italic spans become ``\\textbf{...}``/``\\emph{...}``, and remaining text is
    LaTeX-escaped.  This is intentionally small: registry statements use only
    these constructs.
    """
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        char = text[i]
        if char == "$":
            end = text.find("$", i + 1)
            if end != -1:
                out.append(text[i : end + 1])
                i = end + 1
                continue
        if char == "`":
            end = text.find("`", i + 1)
            if end != -1:
                out.append("\\texttt{" + _latex_escape(text[i + 1 : end]) + "}")
                i = end + 1
                continue
        end = i
        while end < n and text[end] not in "$`":
            end += 1
        out.append(_latex_escape(text[i:end]))
        i = end
    rendered = "".join(out)
    rendered = re.sub(
        r"\*\*(.+?)\*\*", lambda m: "\\textbf{" + m.group(1) + "}", rendered, flags=re.S
    )
    rendered = re.sub(
        r"(?<!\*)\*([^*\n]+?)\*(?!\*)", lambda m: "\\emph{" + m.group(1) + "}", rendered
    )
    return rendered


def md_block_to_latex(text: str) -> str:
    """Convert a registry statement (paragraphs plus ordered lists) to LaTeX."""
    lines = [line.rstrip() for line in text.strip().splitlines()]
    blocks: list[str] = []
    paragraph: list[str] = []
    items: list[str] = []

    def flush_paragraph() -> None:
        if paragraph:
            blocks.append(md_inline_to_latex(" ".join(paragraph)))
            paragraph.clear()

    def flush_items() -> None:
        if items:
            body = "\n".join("\\item " + md_inline_to_latex(item) for item in items)
            blocks.append("\\begin{enumerate}\n" + body + "\n\\end{enumerate}")
            items.clear()

    for line in lines:
        if not line.strip():
            flush_paragraph()
            flush_items()
            continue
        match = re.match(r"^\s*\d+\.\s+(.*)$", line)
        if match:
            flush_paragraph()
            items.append(match.group(1).strip())
            continue
        if items:
            flush_items()
        paragraph.append(line.strip())
    flush_paragraph()
    flush_items()
    return "\n\n".join(blocks)


def _render_equation_markdown(equation: Equation, *, style: str) -> list[str]:
    if style == "annotated":
        return [
            "$$",
            equation.latex_body,
            f"\\qquad \\text{{({equation.number})}}",
            "$$",
            "",
        ]
    if style == "tag":
        return ["$$", f"{equation.latex_body} \\tag{{{equation.number}}}", "$$", ""]
    raise FormalismError(f"unknown markdown equation style {style!r}")


def _render_model_equation_markdown(
    equation: ModelEquation, *, style: str
) -> list[str]:
    if style == "annotated":
        return [
            "$$",
            equation.latex_body,
            f"\\qquad \\text{{({equation.number})}}",
            "$$",
            "",
        ]
    if style == "tag":
        return ["$$", f"{equation.latex_body} \\tag{{{equation.number}}}", "$$", ""]
    raise FormalismError(f"unknown markdown equation style {style!r}")


def _render_entry_markdown(
    entry: FormalismEntry,
    registry: FormalismRegistry,
    *,
    heading_level: int,
    equation_style: str,
    include_caveat: bool,
    include_sources: bool,
) -> list[str]:
    lines = [f"{'#' * heading_level} {entry.tag}: {entry.title}", ""]
    statement = resolve_placeholders(entry.statement_md.strip(), registry)
    lines.extend([statement, ""])
    if entry.rows:
        lines.append("| Symbol | Meaning |")
        lines.append("| --- | --- |")
        for symbol, meaning in entry.rows:
            lines.append(f"| {symbol} | {meaning} |")
        lines.append("")
    for equation in entry.equations:
        lines.extend(_render_equation_markdown(equation, style=equation_style))
    if entry.symbols:
        symbols = ", ".join(
            symbol if symbol.startswith("$") else f"`{symbol}`" for symbol in entry.symbols
        )
        lines.extend([f"*Symbols:* {symbols}", ""])
    if include_caveat and entry.caveat:
        lines.extend([f"> **Caveat.** {entry.caveat}", ""])
    if include_sources and entry.source_refs:
        refs = ", ".join(f"`{ref}`" for ref in entry.source_refs)
        lines.extend([f"*Sources:* {refs}", ""])
    return lines


def render_entry_markdown(
    entry: FormalismEntry,
    registry: FormalismRegistry | None = None,
    *,
    heading_level: int = 3,
    equation_style: str = "annotated",
    include_caveat: bool = True,
    include_sources: bool = False,
) -> str:
    """Render one registry entry as numbered Markdown."""
    reg = registry or default_registry()
    return "\n".join(
        _render_entry_markdown(
            entry,
            reg,
            heading_level=heading_level,
            equation_style=equation_style,
            include_caveat=include_caveat,
            include_sources=include_sources,
        )
    ).rstrip() + "\n"


def render_formalisms_markdown(
    registry: FormalismRegistry | None = None,
    *,
    kinds: Sequence[str] | None = None,
    heading_level: int = 3,
    title: str | None = "Canonical formalisms",
    title_level: int = 2,
    equation_style: str = "annotated",
    include_caveat: bool = True,
    include_sources: bool = False,
) -> str:
    """Render the registry (or a kind-filtered subset) as Markdown.

    Filtering never renumbers: a render of only the gates still calls its entry
    ``Gate 1`` and an equation retains its canonical global number.
    """
    reg = registry or default_registry()
    selected = _select_entries(reg, kinds)
    lines: list[str] = []
    if title:
        lines.extend([f"{'#' * title_level} {title}", ""])
    for entry in selected:
        lines.extend(
            _render_entry_markdown(
                entry,
                reg,
                heading_level=heading_level,
                equation_style=equation_style,
                include_caveat=include_caveat,
                include_sources=include_sources,
            )
        )
    return "\n".join(lines).rstrip() + "\n"


def _select_entries(
    registry: FormalismRegistry, kinds: Sequence[str] | None
) -> tuple[FormalismEntry, ...]:
    if kinds is None:
        return registry.entries
    requested = tuple(kinds)
    unknown = [kind for kind in requested if kind not in KINDS]
    if unknown:
        raise FormalismError(f"unknown formalism kinds {unknown}; expected one of {KINDS}")
    wanted = set(requested)
    # Equations are nested inside their host definitions, so asking for the
    # "equation" category selects the definitions that carry equations.
    include_equations = "equation" in wanted
    wanted.discard("equation")
    return tuple(
        entry
        for entry in registry.entries
        if entry.kind in wanted or (include_equations and entry.equations)
    )


def _render_latex_table(entry: FormalismEntry) -> list[str]:
    lines = [
        "\\begin{table}[htbp]",
        "\\centering",
        f"\\caption{{{md_inline_to_latex(entry.title)}}}",
        "\\begin{tabular}{ll}",
        "\\textbf{Symbol} & \\textbf{Meaning} \\\\",
        "\\hline",
    ]
    for symbol, meaning in entry.rows:
        rendered_symbol = symbol if symbol.startswith("$") else f"\\texttt{{{_latex_escape(symbol)}}}"
        lines.append(f"{rendered_symbol} & {md_inline_to_latex(meaning)} \\\\")
    lines.extend(["\\end{tabular}", "\\end{table}", ""])
    return lines


def _render_entry_latex(
    entry: FormalismEntry,
    registry: FormalismRegistry,
    *,
    heading_command: str,
    include_caveat: bool,
    include_sources: bool,
) -> list[str]:
    statement = resolve_placeholders(
        md_block_to_latex(entry.statement_md.strip()), registry, fmt="latex"
    )
    lines = [
        f"\\{heading_command}{{{entry.tag}: {md_inline_to_latex(entry.title)}}}"
        f"\\phantomsection\\label{{{entry.label}}}",
        "",
        statement,
        "",
    ]
    if entry.rows:
        lines.extend(_render_latex_table(entry))
    for equation in entry.equations:
        lines.extend(
            [
                "\\begin{equation}",
                equation.latex_body,
                f"\\tag{{{equation.number}}}\\label{{{equation.label}}}",
                "\\end{equation}",
                "",
            ]
        )
    if entry.symbols:
        symbols = ", ".join(
            symbol if symbol.startswith("$") else f"\\texttt{{{_latex_escape(symbol)}}}"
            for symbol in entry.symbols
        )
        lines.extend([f"\\emph{{Symbols:}} {symbols}", ""])
    if include_caveat and entry.caveat:
        caveat = md_inline_to_latex(entry.caveat)
        lines.extend(["\\begin{quote}\\textbf{Caveat.} " + caveat + "\\end{quote}", ""])
    if include_sources and entry.source_refs:
        refs = ", ".join(f"\\texttt{{{_latex_escape(ref)}}}" for ref in entry.source_refs)
        lines.extend([f"\\emph{{Sources:}} {refs}", ""])
    return lines


def render_entry_latex(
    entry: FormalismEntry,
    registry: FormalismRegistry | None = None,
    *,
    heading_command: str = "subsection*",
    include_caveat: bool = True,
    include_sources: bool = False,
) -> str:
    """Render one entry with native LaTeX equation labels."""
    reg = registry or default_registry()
    return "\n".join(
        _render_entry_latex(
            entry,
            reg,
            heading_command=heading_command,
            include_caveat=include_caveat,
            include_sources=include_sources,
        )
    ).rstrip() + "\n"


def render_formalisms_latex(
    registry: FormalismRegistry | None = None,
    *,
    kinds: Sequence[str] | None = None,
    heading_command: str = "subsection*",
    title: str | None = None,
    title_command: str = "section*",
    include_caveat: bool = True,
    include_sources: bool = False,
) -> str:
    """Render the registry (or subset) as LaTeX with ``equation`` environments.

    Requires ``amsmath`` for ``\\tag``/``\\eqref`` and ``hyperref`` for
    ``\\hyperref``; Pandoc's default LaTeX template loads both when needed.  The
    explicit ``\\tag`` keeps PDF numbers identical to the registry numbers even
    when the caller renders a kind-filtered subset.
    """
    reg = registry or default_registry()
    selected = _select_entries(reg, kinds)
    lines: list[str] = []
    if title:
        lines.extend([f"\\{title_command}{{{md_inline_to_latex(title)}}}", ""])
    for entry in selected:
        lines.extend(
            _render_entry_latex(
                entry,
                reg,
                heading_command=heading_command,
                include_caveat=include_caveat,
                include_sources=include_sources,
            )
        )
    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Per-model instantiated equations
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ModelEquation:
    """One instantiated family equation for a specific model code."""

    index: int
    number: str
    label: str
    title: str
    latex_body: str
    intro_md: str = ""

    @property
    def display(self) -> str:
        return f"({self.number})"


@dataclass(frozen=True)
class ModelEquationSet:
    """Auto-numbered one-step EFE equations instantiated for one model."""

    code: str
    model_name: str
    gamma: float
    equations: tuple[ModelEquation, ...]
    legend: tuple[str, ...] = ()

    def resolve_ref(self, ref: str, *, style: str = "long", fmt: str = "text") -> str:
        """Resolve ``eq:M01.3``, ``M01.3``, or ``3`` to a model-equation reference."""
        text = ref.strip()
        if text.startswith("[[") and text.endswith("]]"):
            text = text[2:-2]
        if text.startswith("eq:"):
            text = text[3:]
        if text in {"", "0"}:
            raise KeyError(f"no model equation {ref!r}")
        if text.isdigit():
            index = int(text)
            target = next((eq for eq in self.equations if eq.index == index), None)
        else:
            target = next((eq for eq in self.equations if eq.number == text), None)
        if target is None:
            raise KeyError(f"no model equation {ref!r} in {self.code}")
        if style not in {"long", "short"}:
            raise FormalismError(f"unknown reference style {style!r}")
        if fmt == "latex":
            return f"\\eqref{{{target.label}}}"
        return f"Equation {target.display}" if style == "long" else target.display

    def as_markdown(
        self,
        *,
        heading_level: int = 4,
        equation_style: str = "annotated",
        include_legend: bool = True,
    ) -> str:
        """Render the instantiated equations as Markdown with generated numbers."""
        lines = [
            f"{'#' * heading_level} Instantiated one-step EFE equations for {self.code}",
            "",
            f"These equations instantiate the shared family definitions for "
            f"**{self.code}: {self.model_name}** at the recorded or supplied belief "
            f"$q_0$; they are not a fitted model-specific law. The policy precision is "
            f"$\\gamma = {_fmt_number(self.gamma)}$.",
            "",
        ]
        if include_legend and self.legend:
            lines.extend(["*Index legend:* " + "; ".join(f"`{item}`" for item in self.legend), ""])
        for equation in self.equations:
            lines.extend(
                [f"**{equation.number} {equation.title}.**", ""]
            )
            if equation.intro_md:
                lines.extend([equation.intro_md, ""])
            lines.extend(_render_model_equation_markdown(equation, style=equation_style))
        return "\n".join(lines).rstrip() + "\n"

    def as_latex(self, *, heading_command: str = "subsection*") -> str:
        """Render the instantiated equations with native LaTeX tags and labels."""
        lines = [
            f"\\{heading_command}{{Instantiated one-step EFE equations for {self.code}}}",
            "",
            f"These equations instantiate the shared family definitions for "
            f"\\textbf{{{self.code}: {md_inline_to_latex(self.model_name)}}} at the recorded "
            f"or supplied belief $q_0$; they are not a fitted model-specific law. The policy "
            f"precision is $\\gamma = {_fmt_number(self.gamma)}$.",
            "",
        ]
        if self.legend:
            legend = "; ".join(md_inline_to_latex(item) for item in self.legend)
            lines.extend([f"\\emph{{Index legend:}} {legend}", ""])
        for equation in self.equations:
            lines.extend(
                [
                    f"\\noindent\\textbf{{{equation.number} "
                    f"{md_inline_to_latex(equation.title)}.}}",
                    "",
                ]
            )
            if equation.intro_md:
                lines.extend([md_block_to_latex(equation.intro_md), ""])
            lines.extend(
                [
                    "\\begin{equation}",
                    equation.latex_body,
                    f"\\tag{{{equation.number}}}\\label{{{equation.label}}}",
                    "\\end{equation}",
                    "",
                ]
            )
        return "\n".join(lines).rstrip() + "\n"


def _fmt_number(value: float) -> str:
    return f"{float(value):g}"


def _fmt_vector(values: Sequence[float]) -> str:
    return "(" + ", ".join(f"{float(value):.6g}" for value in values) + ")"


def _fmt_vector_compact(values: Sequence[float], max_items: int = 6) -> str:
    vals = [float(value) for value in values]
    if len(vals) <= max_items:
        return _fmt_vector(vals)
    head = vals[:3]
    tail = vals[-2:]
    return (
        "(" + ", ".join(f"{v:.4g}" for v in head) + ", \\ldots, "
        + ", ".join(f"{v:.4g}" for v in tail) + f") \\;[{len(vals)} entries]"
    )


def _label_items(items: Sequence[Mapping[str, Any]], prefix: str) -> tuple[str, ...]:
    labels = []
    for index, item in enumerate(items):
        name = str(item.get("name", f"{prefix}{index}")).strip()
        labels.append(f"{prefix}_{index} = {name}")
    return tuple(labels)


def _model_labels(section: Mapping[str, Any]) -> tuple[tuple[str, ...], tuple[str, ...], tuple[str, ...]]:
    model = section.get("gnn_model") or {}
    states = model.get("hidden_states") or ()
    observations = model.get("observations") or ()
    actions = model.get("actions") or ()

    def factor_labels(items: Sequence[Mapping[str, Any]], prefix: str) -> tuple[str, ...]:
        labels: list[str] = []
        for index, item in enumerate(items):
            if not isinstance(item, Mapping):
                labels.append(f"{prefix}_{index} = {item}")
                continue
            tag = str(item.get("gnn_name") or f"{prefix}_{index}")
            name = str(item.get("name") or "").strip()
            levels = item.get("levels")
            if isinstance(levels, Sequence) and not isinstance(levels, (str, bytes)) and levels:
                size = int(item.get("size") or len(levels))
                labels.append(f"{tag} ({name}, {size} levels)" if name else f"{tag} ({size} levels)")
            else:
                labels.append(f"{tag} = {name}" if name else tag)
        return tuple(labels)

    return (
        factor_labels(states, "s"),
        factor_labels(observations, "o"),
        factor_labels(actions, "u"),
    )


def model_equations_for(
    section: Mapping[str, Any],
    matrices: Mapping[str, Any],
    *,
    gamma: float = DEFAULT_GAMMA,
    q0: Sequence[float] | None = None,
) -> ModelEquationSet:
    """Instantiate the family equations for one model's ``section`` and matrices.

    Parameters
    ----------
    section:
        Loaded ``section.yaml`` with ``code``, ``gnn_model.name``, and the
        state/observation/action label lists.
    matrices:
        Mapping with ``A``, ``B``, ``C``, ``D``, ``E`` in the canonical
        orientations (``B[u][next][prev]``).
    gamma:
        Policy precision written into the equation; default 16.
    q0:
        Optional current belief used in the prediction equation.  Defaults to
        ``D``; the worked-example builder passes the recorded posterior after
        the first observation.
    """
    try:
        code = str(section["code"])
        model_name = str(section["gnn_model"]["name"])
    except (KeyError, TypeError) as exc:
        raise FormalismError("section must provide code and gnn_model.name") from exc
    try:
        A = [[float(x) for x in row] for row in matrices["A"]]
        B = [[[float(x) for x in row] for row in block] for block in matrices["B"]]
        C = [float(x) for x in matrices["C"]]
        D = [float(x) for x in matrices["D"]]
        E = [float(x) for x in matrices["E"]]
    except (KeyError, TypeError) as exc:
        raise FormalismError("matrices must provide A, B, C, D, E") from exc
    validate_matrices(A, B, C, D, E)
    belief = [float(x) for x in (q0 if q0 is not None else D)]
    n_states = len(D)
    if len(belief) != n_states:
        raise FormalismError(f"q0 must have length {n_states}")
    n_obs = len(C)
    n_actions = len(E)
    states, observations, actions = _model_labels(section)
    legend = states + observations + actions
    action_names = [_action_name(section, index) for index in range(n_actions)]
    if len(action_names) == 1:
        action_text = f"`{action_names[0]}`"
    else:
        action_text = ", ".join(f"`{name}`" for name in action_names[:-1]) + f", and `{action_names[-1]}`"
    s_max = n_states - 1
    o_max = n_obs - 1
    a_max = n_actions - 1

    equations = [
        ModelEquation(
            index=1,
            number=f"{code}.1",
            label=f"eq:{code}.1",
            title="Prediction and observation prediction",
            latex_body=(
                f"q_{{u}}(s') = \\sum_{{s=0}}^{{{s_max}}} B[u,s',s]\\,q_0(s), \\qquad "
                f"q_{{u}}(o) = \\sum_{{s'=0}}^{{{s_max}}} A[o,s']\\,q_{{u}}(s'), \\qquad "
                f"q_0 = {_fmt_vector_compact(belief)}"
            ),
            intro_md=(
                f"At the evaluation belief $q_0$ over {n_states} joint states, action $u$ first "
                f"predicts the next hidden state and then the observation. The {n_actions} "
                f"actions are {action_text}."
            ),
        ),
        ModelEquation(
            index=2,
            number=f"{code}.2",
            label=f"eq:{code}.2",
            title="Bayesian belief update",
            latex_body=(
                "q_0(s) = \\frac{A[o_0,s]\\,D(s)}"
                f"{{\\sum_{{s'=0}}^{{{s_max}}} A[o_0,s']\\,D(s')}}, \\qquad "
                "q_t(s) = \\frac{A[o_t,s]\\sum_{s_{t-1}=0}^{"
                f"{s_max}" + "} "
                "B[u_{t-1},s,s_{t-1}]\\,q_{t-1}(s_{t-1})}"
                f"{{\\sum_{{s'=0}}^{{{s_max}}} A[o_t,s']\\sum_{{s_{{t-1}}=0}}^{{{s_max}}} "
                "B[u_{t-1},s',s_{t-1}]\\,q_{t-1}(s_{t-1})}, \\qquad "
                f"D = {_fmt_vector_compact(D)}"
            ),
            intro_md=(
                "The first observation updates the prior $D$; later observations update "
                "the prediction propagated through the previously chosen action."
            ),
        ),
        ModelEquation(
            index=3,
            number=f"{code}.3",
            label=f"eq:{code}.3",
            title="Expected utility",
            latex_body=(
                f"EU(u) = \\sum_{{o=0}}^{{{o_max}}} q_u(o)\\,C[o], \\qquad "
                f"C = {_fmt_vector(C)}"
            ),
            intro_md=(
                f"The log-preference vector $C$ ranks the {n_obs} joint observations; only "
                "differences of $C$ matter."
            ),
        ),
        ModelEquation(
            index=4,
            number=f"{code}.4",
            label=f"eq:{code}.4",
            title="Expected state information gain",
            latex_body=(
                f"IG(u) = \\sum_{{s'=0}}^{{{s_max}}}\\sum_{{o=0}}^{{{o_max}}} q_u(s')\\,A[o,s']\\,"
                "\\ln\\!\\left(\\frac{A[o,s']}{q_u(o)}\\right)"
            ),
            intro_md=(
                "This is the mutual information between the predicted next state and the "
                "predicted observation under action $u$; zero-probability terms contribute 0."
            ),
        ),
        ModelEquation(
            index=5,
            number=f"{code}.5",
            label=f"eq:{code}.5",
            title="Negative expected free energy and policy posterior",
            latex_body=(
                "\\mathrm{negEFE}(u) = EU(u) + IG(u), \\qquad "
                "q(\\pi=u) = \\frac{E[u]\\exp\\!\\big(\\gamma\\,\\mathrm{negEFE}(u)\\big)}"
                f"{{\\sum_{{v=0}}^{{{a_max}}} E[v]\\exp\\!\\big(\\gamma\\,\\mathrm{{negEFE}}(v)\\big)}}, "
                f"\\qquad \\gamma = {_fmt_number(gamma)}, \\ E = {_fmt_vector(E)}"
            ),
            intro_md=(
                "The policy posterior uses the PyMDP 1.0 sign convention and the model's "
                "habit prior $E$; it is the softmax of $\\gamma\\,\\mathrm{negEFE} + \\ln E$."
            ),
        ),
    ]
    return ModelEquationSet(
        code=code,
        model_name=model_name,
        gamma=float(gamma),
        equations=tuple(equations),
        legend=legend,
    )


def _action_name(section: Mapping[str, Any], index: int) -> str:
    actions = (section.get("gnn_model") or {}).get("actions") or ()
    if 0 <= index < len(actions):
        item = actions[index]
        return str(item.get("name", f"u_{index}")) if isinstance(item, Mapping) else str(item)
    return f"u_{index}"


__all__ = [
    "DEFAULT_E",
    "DEFAULT_GAMMA",
    "Equation",
    "FormalismEntry",
    "FormalismError",
    "FormalismRegistry",
    "KINDS",
    "ModelEquation",
    "ModelEquationSet",
    "N_ACTIONS",
    "N_OBSERVATIONS",
    "N_STATES",
    "build_formalism_registry",
    "default_registry",
    "md_block_to_latex",
    "md_inline_to_latex",
    "model_equations_for",
    "render_entry_latex",
    "render_entry_markdown",
    "render_formalisms_latex",
    "render_formalisms_markdown",
    "resolve_placeholders",
    "resolve_ref",
]
