# Evidence register and research radar

<!-- toc:start -->
## Contents

- [Foundations (durable)](#foundations-durable)
- [Human factors and empirical API research](#human-factors-and-empirical-api-research)
- [Naming](#naming)
- [System design anchor](#system-design-anchor)
- [Standards and implementation references (recheck before use)](#standards-and-implementation-references-recheck-before-use)
- [Frontier research (2024–2026)](#frontier-research-20242026)
- [Open questions as experiments (not settled recommendations)](#open-questions-as-experiments-not-settled-recommendations)
- [Research refresh protocol](#research-refresh-protocol)
<!-- toc:end -->

Detail for [design-apis](../SKILL.md). Read when research, a disputed rule, a current specification, or a novel technology bears on the decision.

Research cutoff: 2026-12-05. This is a curated narrative synthesis, not a systematic review or a claim that every source was read in full. Use the links as primary discovery seeds, check exact versions/claims before applying. Evidence labels: **F** formal/theoretical under assumptions; **N** normative only within the applicable standard/version; **E** empirical, generalizability limited to studied context; **P** practitioner/engineering heuristic; **H** hypothesis/early research. A source may span categories. Distinguish a standard's requirements from this skill's preferences. A DOI/URL is a discovery pointer, not a substitute for reading. No live Connected Papers graph is included.

## Foundations (durable)

| Source | Type | Operational implication |
|---|---|---|
| Hoare, [An Axiomatic Basis for Computer Programming](https://doi.org/10.1145/363235.363259), 1969 | F | Specify pre/postconditions, invariants and proof assumptions. |
| Parnas, [On the Criteria to Be Used in Decomposing Systems into Modules](https://doi.org/10.1145/361598.361623), 1972 | F/P | Hide change-prone decisions behind stable abstractions. |
| Liskov & Zilles, [Programming with Abstract Data Types](https://doi.org/10.1145/942572.807045), 1974 | F | Model operations through semantics independent of representation. |
| Reynolds, Types, Abstraction and Parametric Polymorphism, 1983 | F | Abstract types should constrain representation-dependent reasoning. |
| Liskov & Wing, [A Behavioral Notion of Subtyping](https://doi.org/10.1145/197320.197383), 1994 | F | Substitution preserves promised behavior. |
| Strom & Yemini, Typestate: A Programming Language Concept for Enhancing Software Reliability, 1986 | F | Encode legal operation sequences. |
| Reynolds, Separation Logic: A Logic for Shared Mutable Data Structures, 2002 | F | Model mutable ownership and aliasing. |
| Honda, Types for Dyadic Interaction, 1993 | F | Model protocol sequencing. |
| Pierce, Types and Programming Languages, 2002 | F | Type-system tradeoffs and formal contracts. |
| Herlihy & Wing, [Linearizability: A Correctness Condition for Concurrent Objects](https://doi.org/10.1145/78969.78972), 1990 | F | Define concurrent semantics with precision. |
| Lamport, [Time, Clocks, and the Ordering of Events in a Distributed System](https://doi.org/10.1145/359545.359563), 1978 | F | Ordering and causality are distinct from wall-clock time. |
| Saltzer, Reed & Clark, [End-to-End Arguments in System Design](https://doi.org/10.1145/357401.357402), 1984 | F/P | Place guarantees where they can actually be enforced. |
| Birrell & Nelson, [Implementing Remote Procedure Calls](https://www.microsoft.com/en-us/research/publication/implementing-remote-procedure-calls/), 1984 | F/P | RPC mechanics and failure. |
| Waldo et al., [A Note on Distributed Computing](https://waldo.scholars.harvard.edu/publications/note-distributed-computing), 1994 | F/P | Do not conceal independent failures and latency. |
| Fielding, [REST dissertation](https://ics.uci.edu/~fielding/pubs/dissertation/top.htm), 2000 | F/P | Architectural constraints and tradeoffs, not route syntax alone. |
| Ousterhout, A Philosophy of Software Design; Hanson, C Interfaces and Implementations; Reddy, API Design for C++; Evans, Domain-Driven Design; Kleppmann, Designing Data-Intensive Applications | P | Deep modules, opaque abstractions, compatibility, vocabulary and distributed semantics. |
| Bloch, [How to Design a Good API and Why It Matters](https://research.google/pubs/how-to-design-a-good-api-and-why-it-matters/); [2020 Hacker News seed](https://news.ycombinator.com/item?id=24383180) | P | Practitioner heuristics; not controlled evidence. |

## Human factors and empirical API research

| Source | Type | Implication and caveat |
|---|---|---|
| Norman, The Design of Everyday Things, revised 2013 | F/P | Mental models, signifiers, feedback; adapt physical interaction concepts with care. |
| Green & Petre, [Cognitive Dimensions Framework](https://doi.org/10.1006/jvlc.1996.0009), 1996 | F/P | Diagnose representation tradeoffs, not a universal numerical score. |
| Clarke & Becker, [Cognitive Dimensions to Evaluate a Class Library](https://www.ppig.org/papers/2003-ppig-15th-clarke/), 2003 | E/P | Apply task-context dimensions to developer APIs. |
| Sweller, [Cognitive Load During Problem Solving](https://doi.org/10.1207/s15516709cog1202_4), 1988 | E | Learning research; API transfer is an engineering hypothesis. |
| Furnas et al., The Vocabulary Problem in Human-System Communication, 1987; Pirolli & Card, Information Foraging, 1999; Reason, Human Error, 1990 | F/E | Search vocabulary, information scent and error prevention. |
| Ellis, Stylos & Myers, [Factory Pattern usability evaluation](https://www.cs.cmu.edu/~NatProg/apiusability.html), 2007 | E | Factory discovery friction in studied tasks; not ban on factories. |
| Stylos & Clarke, Usability Implications of Requiring Parameters in Objects' Constructors, 2007 | E | Premature commitment can impede exploration; invariants may justify required fields. |
| Stylos & Myers, [Method Placement on API Learnability](https://doi.org/10.1145/1453101.1453117), 2008 | E | Natural entry points aid discovery. |
| Robillard & DeLine, [A Field Study of API Learning Obstacles](https://www.microsoft.com/en-us/research/publication/field-study-api-learning-obstacles/), 2011 | E | Intent, examples and documentation matter. |
| Myers & Stylos, [Improving API Usability](https://doi.org/10.1145/2896587), 2016 | E/P | Human-centered API evaluation and practical methods. |
| Acar et al., [Comparing the Usability of Cryptographic APIs](https://doi.org/10.1109/SP.2017.52), 2017 | E | Functional success is not necessarily secure success. |
| [A Systematic Approach to API Usability](https://doi.org/10.1016/j.infsof.2017.12.010), 2018 | E | Taxonomy and context-dependent criteria. |
| [A Systematic Mapping Study of API Usability Evaluation Methods](https://www.sciencedirect.com/science/article/abs/pii/S1574013718301515), 2019 | E | Survey of evaluation approaches. |
| [A Systematic Review of API Evolution Literature](https://doi.org/10.1145/3470133), 2021 online | E | Change impacts, compatibility and research gaps. |
| Bogner, Kotstein & Pfaff, [REST design rules and understandability](https://doi.org/10.1007/s10664-023-10367-y), 2023 | E | Controlled study supports some conventions; not proof that REST is universally best. |
| [Web API Usability: A Systematic Mapping Study](https://academic.oup.com/iwc/article-abstract/37/2/120/7903921), 2024 online/2025 issue | E | Web-specific usability measurement remains an active area. |
| [ISO 9241-11](https://www.iso.org/standard/63500.html), 2018 | N | Effectiveness, efficiency and satisfaction in context of use. |
| [DevEx: What Actually Drives Productivity?](https://doi.org/10.1145/3610285), 2023 | P/E | Feedback loops, flow and cognitive load; not proof of a specific API rule. |

## Naming

| Source | Type | Implication and caveat |
|---|---|---|
| [Swift API Design Guidelines](https://www.swift.org/documentation/api-design-guidelines/) | P | Name operations by side effect: imperative verb phrases for mutation, noun phrases or `-ed`/`-ing` forms for non-mutating variants; `-ing` also names capabilities. |
| Google [AIP-190](https://google.aip.dev/190) and [AIP-136](https://google.aip.dev/136) | N/P | `VerbNoun` methods from a small vocabulary, the same term for the same concept, no prepositions in names, GET for reads and POST for effects. |
| [PowerShell approved verbs](https://learn.microsoft.com/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands) | N/P | Verb-Noun names from an approved list, with no synonyms or inflected forms, so commands are discoverable by verb. |
| [Command Line Interface Guidelines](https://clig.dev/) | P | The same verbs across objects, no ambiguous or similarly named commands, explicit and stable aliases. |
| Furnas et al., [Statistical Semantics](https://archive.org/details/bstj62-6-1753), 1983, and [The Vocabulary Problem in Human-System Communication](https://doi.org/10.1145/32206.32212), 1987 | E | Users match a designer's word 7–18% of the time. Recognizing many words and offering candidates works; a better single name barely helps. |
| Landauer et al., [Natural Command Names and Initial Learning](https://doi.org/10.1145/358150.358157), 1983 | E | Distinct names for operations with different syntax mattered; naturalness made little difference. Text editing, first learning. |
| Grudin & Barnard, [The Cognitive Demands of Learning and Representing Command Names for Text Editing](https://doi.org/10.1177/001872088402600404), 1984 | E | Specific names best, unrelated letter strings worst. |
| Høst & Østvold, [Debugging Method Names](http://publ.nr.no/rask/old/hoest_oestvold_ecoop2009.pdf), 2009 | E | Verbs carry measurable conventional meanings in Java code; a verb that misdescribes its method is a naming bug. |
| Alsuhaibani et al., [On the Naming of Methods: A Survey of Professional Developers](https://arxiv.org/abs/2102.13555), 2021 | E | 85% of more than 1,100 developers agree that method names should contain a verb; dissent centers on queries. |
| Fu & Pirolli, [SNIF-ACT](https://research.google.com/pubs/archive/25938.pdf), 2007 | E/F | Choice follows the overlap between goal words and a label's words, relative to competing labels (information scent). |
| [From Internal Evidence to Behavioral Commitment in Embodied Skill Selection](https://arxiv.org/abs/2612.00018), 2026 | H/E | When a skill's name and description conflict, 4–8B vision-language models side with the name. Preprint. |
| [Which Metadata Matters for LLM Tool Selection in MCP?](https://arxiv.org/abs/2610.14334), 2026 | H/E | Among plausible names, wording rarely changes selection. Preprint. |
| [Don't Adapt Small Language Models for Tools; Adapt Tool Schemas to the Models](https://arxiv.org/abs/2510.07248), 2025 | E | Meaningless names sharply hurt small models; names the model finds familiar help. |
| Microsoft Research, [Tool-space interference in the MCP era](https://www.microsoft.com/en-us/research/blog/tool-space-interference-in-the-mcp-era-designing-for-agent-compatibility-at-scale/), 2025 | E/P | Generic tool names collide across servers. |

## System design anchor

Babushkin & Kravchenko, *Machine Learning System Design: With End-to-End Examples* (Manning, 2025). [Publisher](https://www.manning.com/books/machine-learning-system-design), [public chapter outline](https://livebook.manning.com/learn/machine-learning-system-design), [companion repository](https://github.com/ML-SystemDesign/MLSystemDesign), [companion skill](https://github.com/ML-SystemDesign/MLSystemDesign/tree/main/skills/ml-system-design-review). P: lifecycle, metrics, baselines, validation, error analysis, integration and maintenance. This skill is an independent adaptation, not the authors' endorsed skill. The public materials and companion skill were consulted, not the full book. See system-design.md for the explicit crosswalk.

## Standards and implementation references (recheck before use)

- Agent Skills [specification](https://agentskills.io/specification), [OpenAI skill creator](https://github.com/openai/skills/tree/main/skills/.system/skill-creator). N/P: name/description trigger, progressive disclosure, portable resources. Host installation/discovery is client-specific.
- [HTTP RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), [RFC 9111 caching](https://www.rfc-editor.org/rfc/rfc9111.html), [RFC 9457 problem details](https://www.rfc-editor.org/rfc/rfc9457.html), [RFC 9700 OAuth BCP](https://www.rfc-editor.org/rfc/rfc9700.html), [RFC 9745 deprecation](https://www.rfc-editor.org/rfc/rfc9745.html), [RFC 8594 sunset](https://www.rfc-editor.org/rfc/rfc8594.html). N: use only as applicable to pinned protocol.
- [OpenAPI](https://spec.openapis.org/oas/), official listing showed 3.2.1 at cutoff; [Arazzo](https://openapis.org/arazzo-specification/), [AsyncAPI](https://www.asyncapi.com/docs/reference/specification/latest), [JSON Schema](https://json-schema.org/specification), [CloudEvents](https://cloudevents.io/), [GraphQL](https://spec.graphql.org/), [Protobuf](https://protobuf.dev/), [gRPC](https://grpc.io/). N: choose supported ecosystem versions.
- [MCP specification](https://modelcontextprotocol.io/specification/); [2026-07-28 official release](https://blog.modelcontextprotocol.io/posts/2026-07-28/). N: actual client negotiation and security profile govern, not release recency.
- [OWASP API Security Top 10](https://api-security.owasp.org/), [SRE book](https://sre.google/sre-book/table-of-contents/), [OpenTelemetry](https://opentelemetry.io/docs/specs/otel/), [Google AIP](https://google.aip.dev/), [Microsoft guidelines](https://github.com/microsoft/api-guidelines), [Rust guidelines](https://rust-lang.github.io/api-guidelines/), [Swift guidelines](https://www.swift.org/documentation/api-design-guidelines/), [Hyrum's Law](https://www.hyrumslaw.com/), [Stripe idempotency](https://stripe.com/blog/idempotency), [SemVer](https://semver.org/). P/N depending on applicable organizational commitments; not universal mandates.
- [Itanium C++ ABI](https://itanium-cxx-abi.github.io/cxx-abi/abi.html), [System V AMD64 psABI](https://gitlab.com/x86-psABIs/x86-64-ABI), [GCC ABI policy](https://gcc.gnu.org/onlinedocs/libstdc++/manual/abi.html), [libabigail](https://sourceware.org/libabigail/). N/P: platform-specific binary obligations.

## Frontier research (2024–2026)

| Source | Status / appropriate use |
|---|---|
| [AI-Enhanced API Design: A New Paradigm in Usability and Efficiency](https://research.google/pubs/ai-enhanced-api-design-a-new-paradigm-in-usability-and-efficiency/), 2024 | E/H; investigate LLM-assisted design, not automatic quality proof. |
| Peldszus et al., [Developer Perspectives on REST API Usability](https://arxiv.org/abs/2601.16705), 2026; [FSE Companion replication package](https://zenodo.org/records/19390281) | E; developer perceptions/adoption, not universal causal rules. |
| [Lessons from API Usability Analyses Using an LLM](https://hcirxiv.org/2026.chi-ea.235/), CHI extended abstracts 2026 | E/H; LLM-supported cognitive-dimensions discussions; use human verification. |
| [What developers ask about OpenAI APIs](https://www.sciencedirect.com/science/article/abs/pii/S0164121226001007), JSS 2026 | E; observed developer questions and support gaps; selection limitations. |
| [Writing effective tools for AI agents](https://www.anthropic.com/research/writing-tools-for-agents), 2025 | P; intent-oriented tools, bounded responses and evaluation; validate locally. |
| [Berkeley Function Calling Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard), v4 | E; benchmark scope is not domain safety proof. |
| [SkillsBench](https://arxiv.org/abs/2602.12670), 2026; [benchmark site](https://www.skillsbench.ai/) | E; paired with/without skill evaluation. Do not extrapolate uplift to this skill. |
| [From Anatomy to Smells: An Empirical Study of SKILL.md](https://arxiv.org/abs/2607.01456), 2026 | H/E; preprint, inspect methods before applying. |
| [What Keeps Agent Skills from Being Reusable?](https://arxiv.org/abs/2608.08453), 2026 | H/E; preprint, motivates packaging quality and portability checks. |

## Open questions as experiments (not settled recommendations)

| Question | Experiment | Guardrail |
|---|---|---|
| Which API abstractions reduce cognitive burden without hiding necessary semantics? | Matched task study, mental-model predictions and error recovery vs baseline | No regression in invariant enforcement |
| Do typed state machines reduce misuse or impede exploration? | Compare validated builder, typestate and conventional APIs on novice/expert tasks | Correct final state, invalid transitions rejected |
| Do task-level tools beat CRUD for agents? | Same model, budget and task corpus; measure final state, confusion, token cost | Same authority/consent, zero forbidden effects in test |
| Can agent-based usability review predict human problems? | Blind comparison with observed developer sessions | No claim of equivalence without replication |
| Can compatibility include learned mental models? | Longitudinal migration tasks; track confusion and workarounds | Source/wire/behavioral obligations preserved |
| Can machine-readable semantic contracts improve agent planning? | Compare schema-only vs schema + state/pre/postconditions | Verify actual effect, not valid JSON |
| How much progressive disclosure improves skill effectiveness? | Paired skill/no-skill and short/long variants; held-out tasks | Activation and token overhead, unauthorized actions |
| How to expose ML uncertainty ergonomically? | Compare response models on decision quality, calibration understanding and abstention | No unvalidated confidence or harmful actions |
| Can telemetry detect usability regressions without invading privacy? | Cohort-level task/error proxy validation against user reports | Data minimization and opt-in where needed |

## Research refresh protocol

Use primary official specs and peer-reviewed literature first; distinguish abstract-only and full-text review. Follow backward and forward citations from Parnas, Green/Petre, Myers/Stylos, the 2019 mapping study, the 2021 evolution review, Bogner et al., and SkillsBench. Use [Connected Papers](https://www.connectedpapers.com/), [Semantic Scholar](https://www.semanticscholar.org/), [OpenAlex](https://openalex.org/), [DBLP](https://dblp.org/), ACM/IEEE, PPIG and [CMU Natural Programming](https://www.cs.cmu.edu/~NatProg/apiusability.html). Search by API family + usability/evolution/contract + task context; for recent work add agentic tool use, protocol interoperability, cognitive dimensions, benchmark or skill evaluation. Record date, query, source, version, study design/sample, claim, limitation, conflicting evidence, local applicability and next test. Verify latest stable vs proposal/RC; prefer version installed in repo. Update frontier reference and tests only when evidence changes a decision; do not churn core principles for a new release. Revalidate skill behavior after edits.
