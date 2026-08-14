# Document templates

## Shared header for every document

- Project / document / version / status / owner / last updated
- Purpose and milestone
- In scope / out of scope
- Source IDs and related documents
- `[CONFIRMED]`, `[INFERRED]`, `[TBD]`, `[RISK/CONFLICT]` summary

## Concept and vision

Elevator pitch; player fantasy; audience/platform/session; pillars with measurable implications; experience goals; non-goals; unique hypothesis; references and deliberate differences; scope/constraints; success signals; decisions and risks.

## Core gameplay and loops

Player verbs; control/input; moment-to-moment decision model; loop table (entry → action → feedback → reward/cost → progression → exit); meta loop; win/fail/recovery; difficulty and mastery; session lifecycle; state diagram; boundary cases; acceptance scenarios.

## System specification

For each `SYS-*`: purpose; actors/ownership; preconditions; inputs/triggers; rules ordered by priority; states/transitions; outputs/feedback; formulas/parameters; success/failure/cancel/interrupt; cooldown/timing; dependencies; save/reset/migration; data schema; UI; analytics/debug; edge-case table; acceptance criteria.

## Numbers and economy

Resource ledger; sources/sinks/faucet rates; caps/storage/overflow; conversion graph; pricing/reward formulas; units/rounding; progression curves; expected session/day cohorts; worked examples; sensitivity bounds; anti-exploit/deadlock/inflation controls; tuning ownership; simulation/telemetry plan; balance hypotheses, not claims.

## Content design

Content taxonomy; atomic production unit; content schema; tags/eligibility; variation rules; authoring and validation pipeline; volume matrix; difficulty/budget rules; reuse/localization/accessibility; dependencies; sample complete item; acceptance checklist.

## Level or mission specification

Intent; prerequisites; start/end; player objective; spatial/beat flow; encounter and resource budgets; scripted states; fail/retry/checkpoint; branching; NPC/enemy/item placements; pacing targets; quest state machine; rewards; exploits/softlocks; data hooks; acceptance playthroughs.

## UI/UX requirements

User goals; information architecture; flow diagram; screen/component inventory; per-screen state table (loading/empty/default/selected/disabled/error/success/offline); input/focus/back behavior; feedback timing; exact disabled/error reasons; accessibility; localization; safe area/responsiveness; gameplay-state binding; analytics; acceptance criteria. Wireframes illustrate requirements but do not replace them.

## Technical and data requirements

Constraints and non-goals; runtime ownership/authority; component boundaries; event/API contracts; entity/schema tables (field, type, required, default, range, reference, persistence, validation); save/version/migration/reset; generated vs source data; performance budgets; determinism; networking/offline; security/privacy/platform constraints; logging/telemetry; tools and pipeline; risks/spikes; technical acceptance.

## Development task breakdown

Use vertical slices. Each task: ID, player-visible outcome, linked specification IDs, included/excluded scope, dependencies, rule/data/UI/save impact, deliverables, test evidence, definition of done, estimate/confidence, owner/status. Identify critical path and decision blockers.

## Acceptance and traceability

Use Given/When/Then or equivalent observable cases. Cover happy path, failure, bounds, interruption, persistence/reload, compatibility, and recovery where relevant. Matrix columns: requirement ID, source decision, implementation task, test/inspection method, status, evidence, residual risk.

## Registers

- Decision: ID, question, options, decision, rationale, owner, date, affected IDs.
- Assumption: ID, statement, rationale, invalidation signal, impact, validation owner/date.
- Risk/conflict: ID, description, likelihood, impact, trigger, mitigation, contingency, owner.
- Change: ID, request, before/after, reason, affected documents/data/tests, approval.

