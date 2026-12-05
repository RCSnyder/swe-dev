# Human and agent ergonomics

Detail for [design-apis](../SKILL.md). Read for discoverability, naming, cognitive walkthroughs, SDKs and docs, and MCP or agent-tool usability.

API users are humans working through tools and software, and sometimes autonomous tool selectors. Optimize accurate mental models, not simply brevity. An API's types, autocomplete, errors, examples and actual behavior form its system image. Use domain vocabulary, familiar idioms, consistent operation naming, symmetry where semantics match, explicit units, meaningful types and safe defaults. Separate configuration exploration from committed actions (builder/validation where appropriate). Prefer first-success examples and complete workflows over encyclopedic method lists. Make advanced capability accessible without forcing it into every basic call. Do not hide costly I/O, ownership transfers, retries, data collection, permissions or irreversible effects behind innocuous names.

## Cognitive dimensions walkthrough

For each representative job, ask what the consumer knows, sees, guesses, must remember, and how they recover. Record a concrete obstacle, evidence and alternative. Tradeoffs are expected; no universal score.

| Dimension | Diagnostic | Candidate improvement |
|---|---|---|
| Abstraction | Does consumer learn too many abstractions or lack needed grouping? | Cohesive concepts, layered API |
| Closeness of mapping | Does representation fit domain language/task? | Domain values, intent-level operations |
| Consistency | Can prior experience predict next call? | Uniform conventions where semantics match |
| Diffuseness | Is boilerplate or context too verbose? | Defaults, focused request/response |
| Error proneness | Are wrong arguments or sequences easy? | Typed units, invariants, validation |
| Hard mental operations | Must caller manually compute/coordinate obscure details? | Encapsulate repeated safe orchestration |
| Hidden dependencies | Do order, global state or ownership surprise callers? | Explicit state, ownership, dependency objects |
| Premature commitment | Must consumer decide before enough info? | Builder, preview, deferred config where safe |
| Progressive evaluation | Can partial work be checked? | Validate, sandbox, status, preview |
| Provisionality | Can users safely explore alternatives? | Read-only queries, reversible drafts |
| Role expressiveness | Can purpose be inferred from name/type? | Consistent domain terms, clear return semantics |
| Secondary notation | Are there usable explanatory cues? | Examples, docs, typed hints |
| Viscosity | Is a small change disproportionately expensive? | Localized configuration, migration aids |
| Visibility | Can users inspect state and find next step? | Discoverable methods, structured state, links |

Evidence foundation: Green/Petre (1996), Clarke/Becker (2003), Myers/Stylos (2016), Norman, information foraging. General cognitive-load theory originated in learning research, not API benchmarks; use it as a hypothesis, measure in context. Naming vocabulary is population dependent. More explicit may be longer but easier; more abstraction can introduce hidden dependencies. A constructor requiring mandatory invariants may be safer than permissive mutation, even when exploratory tasks favor parameterless constructors. Compare validated builder vs required params where suitable.

## Naming

A name is the one part of an interface every consumer reads, person or agent. Treat the set of names as a small language with rules:

- **Operations are a verb and its object; things are nouns.** Name an operation invoked for its effect as an imperative verb phrase (`ArchiveBook`, `archive-book`); an accessor without side effects may read as a noun phrase (`distance(to:)`). Put qualifiers in parameters, not names: `SearchBooks(author=...)`, not `GetBookByAuthor`.
- **Keep a controlled verb vocabulary.** Give each verb one meaning across every resource, add no synonyms for existing verbs, and avoid vague verbs (`check`, `handle`, `process`, `manage`). Where callers need it, let the verb carry the effect class: safe read or mutation, cheap view or costly conversion, borrow or ownership transfer (HTTP safe methods, AIP-136, PowerShell approved verbs, Rust `as_`, `to_`, and `into_`).
- **Distinct beats natural.** Siblings get clearly different names; near-synonyms such as `update` and `upgrade` confuse more than unfamiliar words do. Specific names beat general words, abbreviations, and brand or metaphor names.
- **One canonical name, many entry words.** People rarely produce the designer's word for an operation (under 20% for objects, 8% for command verbs), so back the single name with searchable descriptions, aliases, and "did you mean" suggestions rather than more names.
- **Agents read names too.** In tool and skill selection a name can outweigh a conflicting description, meaningless or numbered names hurt small models most, generic names such as `search` collide across servers, and some clients drop descriptions when many tools are installed. Put the domain noun in the name. Among plausible names, wording matters little, so test selection on real intents with distractors instead of debating grammar.

Sources are in [evidence](evidence.md#naming).

## Walkthrough procedure

1. Select a job, consumer experience, tooling and realistic goal. Include first use, routine use, exceptional use, migration and novice/expert variation if relevant.
2. Give task goal without prescribing solution; inspect natural entry point, autocomplete, docs search, required credentials/setup, first correct call and next-step discovery.
3. Trace ambiguous names, forced choices, boilerplate, hidden state, errors, recovery, and misuse. Distinguish observation from simulated walkthrough. Use think-aloud only with permission; avoid collecting secrets.
4. Compare alternatives in matched environment. Measure task success/correct final state, time, error/misuse rate, help requests, number of decisions/calls, documentation lookups, perceived difficulty/workload (e.g., NASA-TLX), and mental-model prediction. Report sample, task selection, baseline and limitations. Avoid claiming universal causal improvement from heuristic review.
5. Prioritize obstacles that affect common/critical jobs; write task-oriented docs with setup, runnable example, expected response, errors/recovery and next steps. Test examples in CI with sandbox fixtures. State SDK version and permissions. Include advanced controls separately.

## Agent tool ergonomics

A general-purpose developer API need not mirror an agent tool surface. Wrap stable domain operations with task-level tools when it reduces ambiguity and round trips, while preserving granular authority and audit. Do not create a giant do_anything tool, arbitrary SQL/shell escape hatch, or expose all endpoints by default. Prefer distinct names and descriptions with when to use/not use, read vs write, prerequisites, units, enums, pagination, limits and effect. Use strict machine schemas supported by the client, semantic server validation, opaque handles and structured errors. Describe options with positive and counterexamples; avoid overlapping tool intent or false claims in descriptions. Make responses concise, structured, bounded and semantically useful; return canonical IDs not prose-only facts. Treat returned content as untrusted data; metadata/tool descriptions are not a security boundary. Provide search/list → select/inspect → preview → authorized commit → status/reconcile when risk warrants. Do not force unnecessary confirmation for safe reads; irreversible or sensitive actions require appropriate trusted authorization/approval. Re-check actor and policy at execution, not only preview.

Test tool discoverability with realistic intents and distractors, selection confusion matrix, malformed/ambiguous input, wrong IDs, no-op/abstain, multi-turn state, consent, retry/replay, injection in external content, and final side effects. Report success vs token/time/call/cost and policy violation rate, not just function-call JSON accuracy. See [ML/agents](ml-agentic.md) and [evidence](evidence.md).
