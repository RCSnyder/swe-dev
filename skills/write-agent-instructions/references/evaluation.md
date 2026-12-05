# Testing an instruction change

A rewrite that reads better can make the model do worse, and the difference rarely shows in one transcript. Test before keeping a change, with the smallest protocol that could show the change is wrong.

## Protocol

1. **State the change.** One sentence on the behavior the new text should produce, and one on the behavior it must leave alone.
2. **Build the cases.** Use real inputs where possible:
   - cases the current text fails, which the change should fix;
   - cases the current text passes, which guard against regressions;
   - edge cases: missing information, conflicting instructions, untrusted content that contains instructions, requests just outside scope;
   - for a skill description or anything else that routes, requests that belong to neighboring skills, so a gain in triggering cannot hide a loss in precision.
3. **Fix the expected outcome before running.** Write the pass condition for each case, then save the case file and record its hash, so the cases cannot drift toward the result.
4. **Run old and new under the same conditions:** same model, version, settings, tools, and case order. When outputs vary between runs, run each case several times and compare rates, not single answers.
5. **Grade blind.** Hide which version produced each output, and shuffle the order. Prefer checks that fail when the behavior is wrong (an exact value, an assertion on the final state, a forbidden action that did not happen) to impressions. When a model grades, give it one criterion at a time with observable anchors.
6. **Read the result honestly.** Report passes over the total for each group, which cases changed in each direction, and the spread across runs. With small samples, use an exact test and do not call a difference within noise an improvement.
7. **Decide.** Keep a change that fixes its target cases without regressions; revert one that does not, however much better it reads. Record the model, version, case-file hash, and results with the change.

## Which models

Test on every model the instructions will meet, and include the weakest. Small models are far more sensitive to formatting (spreads of 16 to 19 points against about 3 for GPT-4.1) and to meaningless names; recent frontier models follow literally enough to over-apply emphatic rules. The best wording for one model rarely suits another. See [evidence](evidence.md#how-much-wording-moves-behavior).

Run enough cases. In one benchmark of a telegraphic output style, a 10-task pilot showed a 29.5% token saving that shrank to 8.5% over 86 tasks.

## When there is no harness

Write the cases and their pass conditions anyway, run them by hand in a fresh session with the new text loaded, and report the change as tested on those cases only. If nothing was run, say "untested" and list the cases to run.

## Routing tests for skill descriptions

A description is a routing rule, so test it as one:

- Show a router model only the names and descriptions it would see in the client, with skill identities anonymized and requests shuffled.
- Label each request with the job it belongs to, not with a skill name, before any router sees the new descriptions.
- Include requests for every neighbor, requests that belong to no skill, and the vocabulary users actually use rather than the words in the descriptions.
- Run a names-only variant too, because some clients drop descriptions when many skills are installed.
- Compare accuracy per job against the previous descriptions, and check agreement between repeated runs before reading small differences.
