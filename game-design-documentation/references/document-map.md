# Document selection map

| Document | Generate when | May omit when | Canonical ownership |
|---|---|---|---|
| Concept & vision | always | never; keep brief for feature-only work | fantasy, audience, pillars, goals/non-goals |
| Core gameplay & loops | player activity is affected | purely administrative change | verbs, loops, win/fail/recovery |
| System design | a rule-bearing feature exists | concept discovery only | rules, states, dependencies, edge cases |
| Numbers & economy | quantities influence choice/progression | no tunable resources yet | formulas, parameters, sources/sinks, balance hypotheses |
| Content design | repeatable authored units exist | system-only prototype | taxonomy, templates, volume, pipelines |
| Level/mission design | spatial or objective sequence matters | no levels/tasks/quests | beats, objectives, encounters, validation |
| UI/UX requirements | player or operator interaction changes | noninteractive model only | flows, states, feedback, accessibility |
| Technical/data needs | implementation or feasibility is in scope | early fantasy-only exploration | data, save, authority, performance, integrations |
| Development breakdown | work will be scheduled | ideation only | vertical tasks, dependencies, deliverables |
| Acceptance criteria | anything is intended for implementation | ideation only | observable verification and traceability |

## Scale rule

Use `concept` for alignment, `prototype` for hypothesis testing, `vertical-slice` for production proof, `production` for repeatable delivery, and `live` for operated change. A smaller phase does not justify vague rules; it just narrows what must be specified.

## Cross-document dependency order

Vision → loops → systems → numbers/content/levels → UI → technical/data → tasks → acceptance. Feed discoveries backward when downstream specification exposes contradictions.

