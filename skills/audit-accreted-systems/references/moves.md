# Choosing the move

Each move states when it fits, what evidence it needs, its first step, what should stop it, and how it fails. A boundary gets one move; a system can get different moves for different boundaries.

## Keep

**Fits** when the theory test mostly hits, the representative changes land inside one boundary, and the complexity that remains traces to essential constraints.

**Evidence:** the hits, the constraint sources, and a change comparison in which no alternative lands the changes in fewer places.

**First step:** name the guard that keeps it so: which signals and which prediction to rerun after the next several changes, and the reading that would reopen the audit.

**Fails** when "keep" is chosen because the evidence was thin. That is defer.

## Subtract

The rebellious move: take away what the system does not need until what remains is fit for its purpose.

**Fits** when a recoverable theory sits under accreted material: forwarding layers, options with one value, a decision kept in several places, paths nothing calls, features no consumer uses, or infrastructure that serves only the system's own construction.

**Evidence** for each removal: no consumer needs it (callers, configuration, history and, where available, runtime evidence), or the consumer's need is met elsewhere. Behavior that a caller relies on counts as a need even if nobody intended it.

**Order:** start where change cost concentrates, with the removal there that has the fewest dependents. One decision moved to one owner can outweigh many deleted lines.

**First step:** one removal or merge, with a behavior check on an ordinary and a failure input before and after.

**Stop** when a check differs or a consumer appears.

**Fails** by deleting behavior someone depends on, by dropping an obligation that had one user (cleanup, error translation, compatibility, observability), or by reporting renames as simplification.

## Rebuild behind a seam

The revolutionary move: derive a new theory from first principles, informed by what the accreted system taught.

**Fits** when the theory test fails broadly and no theory can be recovered, or the essential constraints have changed so the old theory no longer fits, and subtraction cannot reach a simple system.

**Required** before recommending it:

1. **The new theory**, in ten statements or fewer, derived from the essential constraints rather than from the old code.
2. **The refuse list:** what the new system will not do, each item traced to harm the old system showed: an incident, a change that kept spreading, a decision kept in several places, a parameter nobody could reason about. A refusal with no observed harm behind it is taste. A second system tends to take on every feature deferred from the first; the list is the defense, and the old system's history is where its evidence comes from.
3. **The seam:** an interface where old and new run side by side, so calls or traffic can move a slice at a time.
4. **The oracle:** the old system's behavior on recorded or generated inputs, compared with the new system's. List the differences that are intended; every other difference is a bug until shown otherwise. The accreted system's edge cases are its most valuable asset here.
5. **A stop rule:** the result that would halt the rebuild and fall back to subtraction.

**First step:** build the seam and the comparison harness before any new implementation, then replace one slice.

**Fails** as a big-bang rewrite, as a second system carrying every deferred feature, by silently dropping behavior consumers relied on, or by accreting again. Every revolution meets the consumers that made its predecessor accrete, so plan for the reopening requests: record the theory and refusals, and decide each request against them. A rebuild written by agents needs this audit rerun on it.

## Contain

**Fits** a prototype that answered its question when others now want to build on it, but the theory test fails or the new consumers' constraints are unmet. A disposable experiment can be a success and a poor foundation at once.

**Do:** label it as a prototype where its consumers will see it (README, package name, visibility); put a boundary in place so nothing new imports it; write the requirements a real version must meet, taken from the consumers; and salvage its tests, recorded inputs and outputs, edge cases found, and the questions it answered. The real version is then a rebuild or a new design.

**Fails** when the fence is temporary in name only and the prototype becomes the foundation anyway. Name an owner and a date for the decision.

## Defer

**Fits** when evidence that could reverse the call is missing: no history, no list of consumers, no way to check predictions. Name the missing evidence and the cheapest way to get it.

## After any move: record the theory

Write the theory and its refusals, in ten statements or fewer, where the next change will meet them: a design note beside the code, or the repository's agent instructions, which every agent session reads. Name who holds it. Changes made by people or agents who do not know a system's design concept degrade its structure, and a written record is the one part of the theory that reaches an agent with a fresh context. Where a refusal can be checked by a machine, add the check: a dependency rule that fails the build when a forbidden import appears, a test that pins the one supported format, or a CI gate on a new configuration key without a named consumer. Agents follow a failing check more reliably than a paragraph, and quality instructions alone did not stop agent-written code from degrading. With the record and its checks in place, reopening a refusal becomes a decision someone makes and writes down.

## Subtract or rebuild?

| Observation | Leans toward |
|---|---|
| The core concepts survive the theory test; failures cluster in wrappers and copies | Subtract |
| The core concepts contradict the essential constraints | Rebuild |
| A few removals would bring the representative changes into one boundary | Subtract |
| Most parameters have one value in use | Subtract: fix them for the common case and keep a way out for the rare one |
| Many consumers depend on behavior nobody designed | Subtract, or rebuild only with a strict oracle |
| Few consumers, all reachable, and the old theory cannot be stated | Rebuild |
| The team cannot yet state the new theory | Neither: defer, and use the old system to learn the constraints first |
