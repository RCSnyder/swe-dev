# The Elements Method

Detail for [construct-euclidean-arguments](../SKILL.md). Read on first use, or when a step needs the full apparatus. Sources are in [sources.md](sources.md).

## The apparatus

Euclid opens Book I with three kinds of starting points and then builds every proposition from them. Each has an engineering counterpart.

| Euclid | Root meaning | What it does in the Elements | Engineering reading |
|---|---|---|---|
| Definitions (*horoi*) | boundary, limit | Fix what each term refers to before it is used | Operational definitions; together they draw the boundary of the scope |
| Postulates (*aitēmata*) | request, demand | What the reader is asked to grant, such as drawing a line between two points | Explicit asks, implied asks, constraints, and assumptions the argument is allowed to use |
| Common notions | shared ideas | Rules that hold in every argument, such as "things equal to the same thing are equal to each other" | Inference rules shared by every engineering argument: CN1–CN12 in the skill |
| Propositions | — | Problems (constructions) and theorems (claims), each proved from what came before | Things to do and things to show, in dependency order |
| Lemmas | — | Auxiliary propositions proved to serve a larger one | Intermediate results and proof obligations found during analysis |

Two consequences matter most in practice:

- **A definition is a boundary.** When a request is vague, the fastest way to scope it is to define its load-bearing terms. Each definition includes some cases and excludes others; the excluded cases are the out-of-scope list.
- **A postulate is a request.** Implied requirements are literally postulates: things the requester assumes you will grant without saying so. Stating them as postulates and asking the owner to confirm them is how hidden assumptions surface.

## Problems and theorems

Euclid closes a construction with "which had to be done" (*hoper edei poiēsai*, Latin *quod erat faciendum*, Q.E.F.) and a theorem with "which was to be demonstrated" (*hoper edei deixai*, Q.E.D.). The distinction is the first scoping question for any request:

- **Problem: something to do.** "Build a CSV import that rejects malformed rows." Success is a construction that satisfies the specification. It needs acceptance criteria.
- **Theorem: something to show.** "The new retry policy cannot double-charge a customer." Success is a proof that holds under stated postulates. It needs a dependency chain and an attack.

Many requests mix the two ("build X so that Y can never happen"). Split them: the construction is a problem; the guarantee is a theorem the construction must satisfy.

## The six parts of a proposition

Each proposition in the Elements follows the same six parts. Use them as the skeleton of a scoped request or a proof.

| Part | In the Elements | In engineering work |
|---|---|---|
| Enunciation | States the result in general terms | The request or claim, bounded: who, what, under which conditions |
| Setting-out | Gives the figure and labels the particular objects | The givens: the actual code, data, systems, budget, people, and deadlines |
| Specification | Restates the enunciation in terms of the particular figure | Exactly what is sought for these givens, and what is out of scope |
| Construction | Extends the figure to make the proof possible | What must be built, instrumented, or added first, including auxiliary work not named in the request |
| Proof | Derives the result step by step | The chain of propositions, each with its warrant |
| Conclusion | Connects the proof back to the enunciation in general terms | What was done or shown, bounded to the proof; what remains open |

The construction step deserves attention. Greek geometers routinely drew auxiliary lines that the problem never mentioned but the proof could not do without. In engineering, the auxiliary lines are the measurements, fixtures, feature flags, invariants, or test harnesses that a request never mentions but that its success depends on. Name them during scoping, not after the work stalls.

## Analysis and synthesis

Pappus describes two directions of work:

- **Analysis** assumes what is sought and works back through what it would require until it reaches something already admitted. Pappus distinguishes theoretical analysis, which seeks the truth of a theorem, from problematical analysis, which seeks a way to carry out a construction.
- **Synthesis** reverses the path: it starts from what is admitted and proves, step by step, the thing sought.

Two cautions carry straight into engineering:

1. **Analysis finds necessary conditions, not sufficient ones.** Working backward from "no double charge" tells you what would have to be true; it does not show those conditions are enough. Only the forward proof does. Check each backward step for reversibility before the synthesis relies on it.
2. **Analysis can refute.** If working backward reaches something false or impossible, the thing sought is false or impossible as stated. Report that and repair the enunciation rather than forcing a construction.

## Decoding a request

For scoping, read the request four times, once for each layer:

1. **Explicit asks:** what the words say.
2. **Implied asks:** what the requester assumes will also hold (no regression elsewhere, existing users unaffected, same cost, same deadline). Mark each `implied: confirm`.
3. **Hidden assumptions:** facts the request takes for granted about the system, the users, or the data. Mark each with a status.
4. **Undefined terms:** words doing load-bearing work without a definition ("fast", "secure", "real time", "multi-tenant", "done").

Then look for contradictions between layers (an implied "no extra cost" against an explicit "real time everywhere"). A contradiction is an open question for the owner, never a choice to make silently.

## Settling a disagreement

Most technical disagreements are several disagreements at once. Separate them, because each kind is resolved differently:

| Kind | Symptom | Resolution |
|---|---|---|
| Definitional | The same word means different things to each side | Agree on a definition, or use two names |
| Postulate | Each side grants a different assumption, value, or risk tolerance | Make both explicit; the owner of the decision chooses which to grant |
| Inferential | A step does not follow from what both sides grant | Check the step against the common notions |
| Evidential | The sides disagree about a fact | Name the evidence or experiment that would settle it |

A disagreement map that sorts the claims into these four kinds usually shrinks the dispute to one or two real questions.

## Limits of the method

- The method exposes structure; it does not supply missing facts. A perfectly structured argument from a false postulate is still wrong.
- Not every request deserves the full apparatus. For a small, reversible task, a one-line enunciation, the load-bearing definitions, and the acceptance criteria are enough.
- Formal proof is the exception in engineering. Most propositions rest on evidence, so label their status honestly instead of dressing evidence up as deduction.
