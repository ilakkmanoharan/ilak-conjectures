# ASRA-NFM: Near-Symbolic World Models for Adaptive Reasoning in ARC-AGI-3

**Subtitle:** Learning from action-conditioned transitions with frozen neural weights and explicit world-model memory

**Ilakkuvaselvi (Ilak) Manoharan | Independent Researcher | November 2026**

## Abstract

ASRA-NFM (Adaptive Scientific Reasoning Architecture) investigates adaptation through explicit world-model memory rather than neural weight updates alone. Its near-symbolic formulation connects observations, actions, and outcomes through transition records, while representing candidate mechanisms as revisable structures. The broader architecture combines neural proposals with evidence-based checking and planning. A preliminary ARC-AGI-3 development record reports scores of approximately 0.15 and 0.88 across successive configurations. In the documented Phase-B workflow, symbolic memory was constructed from sealed Phase-A exploration logs while Qwen weights remained frozen. These aggregate observations motivate further evaluation but do not isolate a causal contribution from memory. This paper distinguishes that workflow from a fuller hypothesis-testing architecture and specifies the experiments needed to test its proposed benefits.

## 1. Motivation

ARC-AGI-3 evaluates agents in unfamiliar interactive environments requiring exploration, discovery of goals and dynamics, and action-efficient planning [1]. The challenge concerns acquiring useful skills from limited experience, consistent with the broader motivation of ARC [2]. A successful action sequence alone does not establish that an agent learned a transferable mechanism.

ASRA asks whether experience can be converted into a compact, inspectable model of what actions do, under which conditions, and with what uncertainty. Its central unit is a transition, T = (s, a, s'), rather than an isolated frame or an ungrounded explanation. The intended benefit is to replace repeated unsuccessful behavior with predictions that can be challenged by subsequent observations.

## 2. What Near-Symbolic Means

Here, near-symbolic denotes a hybrid representation: explicit objects, properties, relations, and candidate transition rules coexist with uncertain or learned representations. Symbols are provisional interpretations of observations. A color region is not automatically a player; a visually unchanged board does not prove that nothing happened internally.

The architecture separates three responsibilities: constructing a state description, proposing explanations of transitions, and selecting actions. Neural components can suggest interpretations and mechanisms; structured memory preserves their evidence and contradictions. A generated explanation is a candidate, not an established environmental rule.

This formulation permits adaptation without changing neural parameters. Updating a belief, recording a transition, and modifying model weights are distinct operations and should be evaluated separately.

## 3. Approach and Algorithm

The following describes the architectural target. Section 4 identifies the narrower workflow documented for Phase B; the complete loop is not claimed as a verified implementation of that submission.

**State and evidence.** Preserve raw observations alongside structured states. An extended transition record includes the observation before and after an action, inferred state, environmental feedback, and termination status. State construction should retain geometry, candidate object identity, relations, and uncertainty. State differencing identifies changes without discarding no-op observations.

**Mechanism hypotheses.** Represent each candidate mechanism using preconditions, an action condition, predicted effects, and references to supporting or contradicting transitions. Maintain alternative explanations when evidence is ambiguous. For example, an action that fails to move an object might indicate a wall, an unselected object, or a context-dependent control. This is an illustrative example, not a reported game result.

**Prediction and revision.** Evaluate candidates against recorded transitions and future outcomes. A contradiction may expose an incorrect rule, a perception error, or a missing state variable. Preserve the contradictory record rather than silently rewriting the history. Neural plausibility alone is insufficient evidence of behavioral correctness.

**Action selection.** The proposed controller balances predicted progress, the ability to distinguish competing hypotheses, and action cost. When mechanisms are sufficiently supported, plan over their predicted effects; when uncertainty matters, select a diagnostic intervention. Execute an action, compare prediction with observation, and revise before continuing an invalidated plan. Exact posterior estimation and calibrated information gain remain evaluation targets.

**Algorithm-level specification:**

1. Observe the environment and construct a provisional structured state.
2. Retrieve relevant transitions and candidate mechanisms.
3. Propose or revise mechanisms grounded in those records.
4. Predict candidate actions and choose progress or diagnostic value under a budget.
5. Execute an action and append its observed transition.
6. Check predictions, retain contradictions, and replan until termination.

## 4. Documented Workflow and Preliminary Results

The available development account describes Phase-A exploration logs being sealed before symbolic memory construction. The resulting memory artifact was stored at `artifacts/wm/world_model.json`. Qwen weights were not updated after scoring. A neural transition-update capability was described as present but not connected to this scoring loop. Consequently, this workflow should not be characterized as demonstrated online neural learning.

The development record reports an earlier score of approximately 0.15 and a Phase-B aggregate score of 0.88, associated with submission ID 56480484. These are reported competition score values, not percentages of games solved. Their difference is approximately 0.73 score units. Original scorecards and executable submission snapshots have not been audited for this manuscript.

Phase B was described as exposing an aggregate score without corresponding recordings. The available evidence therefore does not establish which games improved, how many levels were completed, or whether the two configurations used identical budgets and evaluation conditions. No multi-seed estimates, confidence intervals, controlled ablations, or independently reproduced results are reported here. The change cannot be attributed specifically to symbolic memory, hypothesis testing, or any other individual component.

Separate synthetic-data and LoRA work is outside this result attribution: its integration into the scored configuration is not established by the available record.

## 5. Theory and Related Work

World-model research uses learned representations of environmental dynamics to support behavior [3]. Relational inductive biases motivate explicit entities and relations for structured reasoning [4]. Neural-guided program synthesis demonstrates another route to combining learned guidance with symbolic abstractions [5]. ASRA shares these broad motivations; neither hybrid reasoning nor object-based representation is claimed as new.

The research hypothesis is that action-conditioned, evidence-linked mechanisms can reduce redundant exploration and support reuse across changed layouts. The proposed emphasis is a transition ledger connecting a hypothesis to observations that support or falsify it. This is an architectural emphasis, not a demonstrated priority claim or proof of superiority.

The benefit depends on representation quality. Incorrect object identity can corrupt several subsequent inferences. Symbolic rules can overfit observed transitions, and one-step prediction can succeed without useful planning. Interventions narrow explanations only when relevant alternatives and hidden-state confounds are considered. These limitations make held-out prediction and controlled task evaluation necessary.

## 6. Evaluation Needed

A decisive comparison should hold the neural checkpoint, environment version, seeds, action budget, and compute limits fixed. Compare the same agent with no persistent world-model memory, recorded-transition retrieval, and induced mechanism memory. Separately ablate hypothesis verification and diagnostic exploration once implemented.

Report official scores with per-game outcomes and action counts, plus held-out transition prediction, redundant actions, recovery after contradiction, runtime, and memory size. Publish exact commits, configurations, checkpoint identifiers, dependency versions, and permitted traces. Specify memory initialization and reset boundaries. Evaluation must distinguish new-game generalization from reuse of previously explored environments; Phase-A experience is prior exposure and must be disclosed accordingly.

## 7. Conclusion

ASRA-NFM treats adaptation as the construction and revision of an explicit world model around action-conditioned experience. The documented workflow supports a concrete distinction between frozen neural parameters and growing symbolic memory. The preliminary score record motivates further work but does not validate the complete architecture. Its next scientific test is whether evidence-linked mechanisms improve action efficiency and generalization under controlled, reproducible conditions.

## References

[1] ARC Prize Foundation. ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence. 2026. https://arcprize.org/media/ARC_AGI_3_Technical_Report.pdf

[2] Chollet, F. On the Measure of Intelligence. 2019. https://arxiv.org/abs/1911.01547

[3] Ha, D., and Schmidhuber, J. World Models. 2018. https://arxiv.org/abs/1803.10122

[4] Battaglia, P. W., et al. Relational inductive biases, deep learning, and graph networks. 2018. https://arxiv.org/abs/1806.01261

[5] Alford, S., et al. Neural-guided, Bidirectional Program Search for Abstraction and Reasoning. 2021. https://arxiv.org/abs/2110.11536
