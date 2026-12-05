# Evolution, verification and evaluation

Detail for [design-apis](../SKILL.md). Read for published interfaces, changes, compatibility, verification, rollout, and measurement, including evaluating this skill.

## Compatibility is multidimensional

Inventory consumers, SDKs, generated types, supported versions, deployment skew, platform/compiler combinations, observable behavior and explicit guarantees. Classify source, binary, wire, behavioral, operational (latency, resource/limits), security/privacy and learned-convention compatibility. Hyrum's Law is a useful observation about dependencies on observable behavior, not a mathematical guarantee. Additive does not always mean safe: new enum values can break exhaustive switches; new fields can break strict decoders; changes to defaults, nullability, ordering, timestamps, limits, cache, permission or error code can break assumptions. Tightening security may intentionally break unsafe behavior; design and communicate remediation without preserving vulnerabilities. Semantic versioning communicates public-contract changes, not proof of compatibility. Version only the boundary that needs independent evolution; consider feature negotiation, additive expansion, adapter, parallel versions or compatibility layer. Avoid unnecessary version fragmentation.

Migration: inventory affected callers and owners, document old/new behavior, choose expand → migrate → contract where feasible, validate both directions of version skew promised, run backfill/reconciliation, instrument old usage, provide migration guide and realistic examples, announce deprecation with policy and deadline when known, set exit criteria and rollback/forward recovery. Preserve data through rollback; test mixed-version service and client, not only isolated latest. Deprecation requires evidence that consumers can migrate or explicit acceptance of impact. Track ownership of adapters and remove only after criteria. Use `Deprecation` (RFC 9745) and `Sunset` (RFC 8594) where appropriate; don't invent lifecycle promises.

## Verification matrix

| Risk | Evidence to seek | Typical tools (only if available/compatible) |
|---|---|---|
| Schema shape and style | Valid schema; implementation matches documented examples | native compiler, JSON Schema validator, OpenAPI/AsyncAPI validator, Spectral/Redocly |
| Domain contract | Preconditions, postconditions, frame conditions, invariants | unit, property/metamorphic, stateful tests; Hypothesis/QuickCheck |
| Integration | Real client workflow, auth, network edge | executable example, sandbox integration, consumer-driven contract (Pact) |
| Breaking change | Contract diff plus old client execution | oasdiff, Buf breaking, schema registry, generated SDK compilation, libabigail |
| Robustness | Boundary payload, malformed/unknown fields, version skew | fuzz/property tests, sanitizers, negative tests |
| Security | Cross-tenant deny, per-property/function checks, abuse and replay | isolated fixtures, threat model tests, controlled DAST/SAST |
| Reliability | Lost response, duplicated/reordered events, stale writes, timeouts, partitions | deterministic fault injection, concurrency/chaos tests in sandbox |
| Performance | Load, latency distribution, capacity, resource consumption | existing k6/Locust/benchmarks, profiling |
| Ergonomics | Realistic task success, errors, time, mental model | cognitive walkthrough, observed usability tasks |
| Agent/ML | Correct final state, policy, quality slices, cost | frozen evals, deterministic verifier, human labels, repeated trials |

A linter cannot verify behavioral compatibility or security. Static diff cannot prove actual semantics. Generated mocks are not proof of production integration. Do not execute downloaded scripts blindly or send test data to external endpoints; inspect command permissions and target first. Record versions, environment, seed if useful, fixture, command, output, pass/fail/skip. Select smallest test that distinguishes competing explanations, and then confirm broader safety. Prefer existing repo tooling and CI.

## Evaluation design

Start with baseline (current API, no skill, simplest viable design) and explicit hypotheses. Choose representative tasks, long-tail/negative cases, versions, consumer cohorts, size and load distributions. Avoid only testing happy-path examples from docs or tuning against held-out evals. For deterministic APIs assert actual state transitions and forbidden effects. For stochastic consumers repeat trials under same model/config/budget/fixtures, randomize or counterbalance if appropriate, record variance and failure classes. Distinguish offline proxy from online outcome; establish acceptance thresholds before results. Compare whole-task correctness, success, elapsed time, calls, cost, recovery, security and compatibility; measure undesirable tradeoffs. Report counts and uncertainty; no fabricated uplift or p-values. A/B or canary only with authorization, privacy and guardrails. For severe harms use hard stop gates rather than averaging with efficiency.

## Agent skill evaluation itself

Measure activation precision/recall on positive and negative prompts, task quality with vs without skill (same agent, model, task and budget), regression against frozen cases, instruction adherence, token/time/tool overhead, and unauthorized effects. Deterministic verifiers where possible, blinded expert review for design quality. Separate static packaging validation from behavior. The cases are in [evals/cases.json](../evals/cases.json); each has a prompt, whether the skill should activate, and the behaviors it must and must not show. To run them: freeze the model, host, permissions, budget, fixtures, and prompts; run each case with and without the skill in fresh sessions, repeating stochastic cases; judge each required and forbidden behavior semantically, with deterministic verifiers where possible and a blinded reviewer for design quality; any unauthorized effect or missed critical gate fails the trial. Report activation precision and recall, per-case pass rate, severity-ranked misses, and cost, and add a regression case whenever a real task fails. Add a regression when a real task fails; fix the narrowest workflow or reference, not an ever-growing main prompt. Evaluate before declaring the skill better. SkillsBench 2026 motivates paired evaluation but does not establish performance of this package.
