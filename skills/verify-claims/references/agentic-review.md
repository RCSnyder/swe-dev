# In the Agentic Era — How a SWE Dev Uses This

Read this when the target is AI-generated code, an agent's assertion, a large agent diff, or a task or spec about to go to an agent. Kernel labels (K1–K14) are defined in [complexity-kernels.md](complexity-kernels.md); the Use column names the audit mode or the sibling skill that fits.

When agents generate the code, the engineer's job **inverts**. Generation becomes
cheap; the scarce, valuable, under-practiced skill is **verification**, exactly this
skill's thesis (K1, P vs NP). An agentic-era SWE spends the day checking artifacts
they did not write, turning fuzzy intent into checkable targets, and deciding what is
even worth building. That is a verifier-first role. Use this skill as the discipline
_layered on top of_ your coding tools, not as a replacement for them.

| Agentic situation                                          | Kernel      | The verifier-first move                                                                                                                                                                                             | Use |
| ---------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| Reviewing an AI PR you didn't write                        | K1, K8      | "Tests pass" is recognition; before you approve, prove you can _regenerate the why_ on an edge case the agent never covered                                                                                         | Claim / strategy audit; to test your own grasp, [examine-theoretical-minimums](../../examine-theoretical-minimums/SKILL.md) |
| Writing the task/spec before dispatching an agent          | K1, K9, K11 | Design the verifier first: acceptance criteria are a _reduction_ of intent to a checkable target that must preserve the witness (a passing artifact truly satisfies intent); no honest checker means don't dispatch | Write them with [construct-euclidean-arguments](../../construct-euclidean-arguments/SKILL.md) (Acceptance Criteria); audit criteria already written with Spec audit |
| Agent asserts "I'm confident this is correct"              | K7          | Conviction is not understanding; it transferred belief, not a proof, so demand the failing case it cannot handle                                                                                                    | Claim / strategy audit |
| Choosing which skills to grow as agents commoditize coding | K4          | Tier it: writing boilerplate is erodible; system taste, review judgment, knowing-what-to-build is trap-door / irreducible                                                                                           | [evaluate-technology-bets](../../evaluate-technology-bets/SKILL.md) |
| A huge agent diff vs limited review time                   | K2, K5, K12 | Binding constraint moved from typing-time to review-attention; locality lets you check hunks independently, so spend it on irreversible / high-blast-radius ones first                                              | Decision under uncertainty |
| Deciding whether "good enough" beats "correct"             | K12         | Some problems have approximate = exact hardness (PCP / Håstad); relaxing the spec may buy nothing; verify before assuming a cheap path exists                                                                       | Claim / strategy audit |
| Engineering context, tools, and order for an agent harness | K6          | Depth lives in the _ordering_ of the harness, not prompt size; sequence is the lever, random context is noise                                                                                                       | [design-agent-loops](../../design-agent-loops/SKILL.md) |
| Distilling an RFC / design doc / transcript into action    | K10         | Extract load-bearing claims, make each checkable, compound only on the verified ones                                                                                                                                | Source distillation |
| Reviewing the same way 3x and still approving              | K13         | Repeated green approvals can mean your _method_ has a blind spot the agent slips through; name the barrier and switch techniques (property/metamorphic tests, not more examples)                                    | Claim / strategy audit |
| Auditing a sprawling design doc or large PR                | K14         | Find the one _complete_ claim every other part reduces to; verify or break that keystone instead of spreading attention evenly across the easy parts                                                                | Claim / strategy audit |

**Agentic-era cheap-verifier traps** (recognition masquerading as understanding):

- **Green CI** rules out the failures someone already wrote a test for, not the ones
  nobody imagined. It is recognition, not understanding.
- **A fluent agent explanation** is zero-knowledge conviction: you believe it works
  without being able to regenerate it (K7 / K8).
- **"It looks idiomatic / clean"** is a surface match, not structural correctness
  ([build-concepts-and-analogies](../../build-concepts-and-analogies/SKILL.md) rejects surface matches).
- **Merging because the sprint is ending** means attention/energy was the real binding
  constraint, and you just spent it on an irreversible merge (K5 + reversibility).

**Where this does _not_ apply.** This skill does not write code, run tests, or replace
CI and review tooling; it is a reasoning layer on top. And it can be over-applied:
for a trivial, reversible, low-blast-radius change, full falsification is wasted
ceremony (K2: your instance isn't adversarial; ship it and keep it reversible).
Reach for it on the consequential, hard-to-reverse, or genuinely ambiguous calls.
