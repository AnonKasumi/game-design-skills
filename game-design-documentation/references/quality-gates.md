# Quality gates

Score each applicable gate `PASS`, `PARTIAL`, `FAIL`, or `N/A` with evidence. `N/A` requires a reason.

1. **Truth:** Every material claim has a provenance label and source or rationale.
2. **Scope:** Milestone, inclusions, exclusions, constraints, and non-goals agree.
3. **Consistency:** Terms, rules, formulas, states, rewards, and dependencies do not conflict.
4. **Completeness:** Each selected domain covers inputs, rules, outputs, edges, data, and verification.
5. **Loop closure:** Entry, repeated choice, feedback, progression, exit, failure, and recovery exist.
6. **State safety:** Ownership, transition priority, interruption, reset, persistence, and migration exist.
7. **Economy safety:** Sources, sinks, caps, rates, conversions, rounding, exploit and deadlock checks exist.
8. **Content feasibility:** Atomic units, schemas, budgets, volume, pipeline, and validation exist.
9. **UX coverage:** All gameplay states have visible feedback, navigation, accessibility, and recovery.
10. **Data feasibility:** Fields, types, constraints, references, source of truth, and validators support rules.
11. **Buildability:** Tasks are bounded, vertically useful, dependency-aware, and linked to requirements.
12. **Testability:** Criteria are observable, measurable, and cover success, failure, boundaries, and reload.

## Severity

- `BLOCKER`: implementation would require a core decision or could invalidate architecture/economy/save.
- `MAJOR`: meaningful ambiguity likely creates rework or inconsistent behavior.
- `MINOR`: local clarification or polish issue with a safe default.

## Release recommendation

- `READY`: all applicable gates pass; no blocker or major unresolved assumption.
- `READY WITH ASSUMPTIONS`: no blockers; labeled assumptions have owners and validation plans.
- `BLOCKED BY DECISIONS`: at least one unresolved blocker affects the requested milestone.

