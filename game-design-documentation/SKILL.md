---
name: game-design-documentation
description: Convert fragmented, unstructured game ideas into a scoped, traceable, implementation-ready game design document set. Use when Codex needs to intake or consolidate a game concept, diagnose missing or conflicting requirements, create or revise GDDs and feature specifications, select only the documents appropriate to project size, or translate design into rules, states, data, formulas, tasks, dependencies, edge cases, and acceptance criteria without inventing unconfirmed decisions.
---

# Game Design Documentation

Turn ideas into decision-ready specifications, not decorative prose. Preserve the user's intent and expose uncertainty.

## Establish project truth

1. Inspect supplied notes and existing project files before drafting.
2. Build a fact ledger using exactly these labels:
   - `[CONFIRMED]`: explicitly stated or approved by the user.
   - `[INFERRED]`: conservative, reversible derivation; state rationale.
   - `[TBD]`: decision or information still needed.
   - `[RISK/CONFLICT]`: inconsistency, feasibility concern, dependency, or scope hazard.
3. Never silently promote `[INFERRED]` or `[TBD]` to `[CONFIRMED]`.
4. Give every important item a stable ID such as `VIS-001`, `SYS-COMBAT-004`, or `QST-012`.
5. Treat prior documents as evidence, not truth, when they disagree; record the conflict and owner decision required.

Read [references/intake-framework.md](references/intake-framework.md) when ideas are incomplete, scattered, or contradictory. Copy [assets/standard-input-template.md](assets/standard-input-template.md) when the user needs a reusable intake form.

## Choose the minimum document set

Classify the project as concept, prototype, vertical slice, production, or live operation. Use the smallest set that supports the current decision or development milestone.

- Concept: fact ledger, concept/vision, core loop, open decisions, risks.
- Prototype: add feature/system specification, UX flow, technical/data needs, tasks, acceptance criteria.
- Vertical slice: add economy where relevant, representative content, level/quest specs, production-quality UI/UX requirements, telemetry and save implications.
- Production: cover all affected document domains, content pipelines, balancing, dependencies, milestone backlog, and verification matrix.
- Live operation: add migration, compatibility, operations, analytics, rollout, rollback, and player-impact requirements.

Do not create empty documents to satisfy a checklist. State why each selected document is needed and why omitted documents are unnecessary now. Read [references/document-map.md](references/document-map.md) for selection rules and ownership boundaries.

## Work in gates

### Gate 1 — Normalize

Convert raw input into the standard intake structure. Retain original wording beside interpretations when nuance matters. Identify missing decisions, vocabulary ambiguity, contradictions, and scope mismatches.

Ask only high-impact questions that block the current milestone. Batch related questions, explain the consequence of each, and offer conservative options when helpful. If the user asks to proceed without answers, use explicit `[INFERRED]` defaults and list what would invalidate them.

### Gate 2 — Model

Create a design model before long-form documents:

- player fantasy, audience, platform, session shape, and design pillars;
- moment-to-moment actions, core loop, meta loop, progression, failure and recovery;
- system boundary map and dependencies;
- content taxonomy and production units;
- state ownership, persistence, data sources, and external constraints;
- decision, assumption, risk, conflict, and question registers.

Stop and request approval when conflicting choices materially change the core loop, business model, target platform, permanent progression, economy, multiplayer authority, save compatibility, or production scope.

### Gate 3 — Specify

Draft selected documents with the templates in [references/document-templates.md](references/document-templates.md). For every implementable design item, specify when applicable:

- purpose and player-visible outcome;
- preconditions, trigger/input, rules, state transitions, output/feedback;
- formulas, parameters, units, defaults, allowed ranges, and rounding;
- success, failure, cancellation, interruption, timeout, and boundary cases;
- dependencies, ownership, persistence/save behavior, and migration;
- data entities, fields, types, constraints, references, and validation;
- UI states, disabled reasons, navigation, accessibility, and error recovery;
- analytics events and debug observability;
- acceptance criteria and traceability to source decisions.

Prefer tables, state diagrams, pseudocode, schemas, and worked examples where they eliminate ambiguity. Never use “balanced,” “intuitive,” “fun,” “appropriate,” or similar adjectives without measurable conditions or an explicit research/test plan.

### Gate 4 — Decompose

Translate specifications into vertical, testable development tasks. Each task must include outcome, scope, dependencies, affected rules/data/UI/save, deliverables, verification, and definition of done. Separate design decisions from implementation work; unresolved owner decisions are not engineering tasks.

### Gate 5 — Validate

Run the quality gates in [references/quality-gates.md](references/quality-gates.md). Check at minimum:

- provenance labels and stable IDs are present;
- no contradiction is hidden by prose;
- every loop has entry, continuation, exit, failure, and recovery;
- resources have sources, sinks, caps, timing, and anti-deadlock rules;
- every stateful feature defines ownership, transitions, persistence, and reset;
- data fields support all stated rules and UI;
- tasks trace to specifications and acceptance criteria;
- acceptance criteria are observable and testable;
- open decisions name an owner, impact, and latest useful decision point.

Report a coverage matrix and a release recommendation: `READY`, `READY WITH ASSUMPTIONS`, or `BLOCKED BY DECISIONS`.

## Deliver and iterate

For a new file-based project, run `scripts/create_gdd_workspace.py <output-dir> --name "Project Name" --scale <concept|prototype|vertical-slice|production|live>` to create the selected document workspace. Then populate only applicable files.

Keep one canonical source for each rule. Link instead of duplicating. On revision:

1. record the requested change and affected IDs;
2. run an impact scan across loop, systems, economy, content, UI, data, save, tasks, and tests;
3. update the canonical rule and all dependent artifacts;
4. append a concise decision/change record;
5. rerun affected quality gates and report remaining uncertainty.

Deliver the chosen documents plus:

- fact/decision ledger;
- open questions and conflict register;
- traceability and coverage matrix;
- explicit assumptions and risks;
- next approval batch or recommended implementation slice.

