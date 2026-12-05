# Worked Examples

<!-- toc:start -->
## Contents

- [1. Scope a request: "Make checkout feel faster"](#1-scope-a-request-make-checkout-feel-faster)
- [2. Prove before claiming: explicit state machine](#2-prove-before-claiming-explicit-state-machine)
- [3. Settle a disagreement: "Eventual consistency is fine for the cart"](#3-settle-a-disagreement-eventual-consistency-is-fine-for-the-cart)
- [4. Acceptance criteria before handing work to an agent](#4-acceptance-criteria-before-handing-work-to-an-agent)
<!-- toc:end -->

Calibration examples for [construct-euclidean-arguments](../SKILL.md). The systems and numbers are illustrative; in real use, every given and every status comes from the conversation or from evidence you inspected.

## 1. Scope a request: "Make checkout feel faster"

Input: a one-line ticket from a product manager.

```text
Constructing: Scope a request. Scope: a vague performance ticket; moderate stakes (revenue path).

## Enunciation
Problem (to do): reduce the time a buyer perceives between "Place order" and a usable confirmation page.

## Definitions
| Term | Operational definition | Source |
|---|---|---|
| checkout | the flow from cart review to the confirmation page | proposed |
| feel faster | lower p75 time from "Place order" click to confirmation page interactive, measured in the browser | proposed: confirm |

## Postulates
| # | Statement | Kind | Status | Risk if false |
|---|---|---|---|---|
| 1 | Conversion must not drop | implied: confirm | open | a faster but leakier checkout |
| 2 | Mobile web is in scope | implied: confirm | open | the work misses most traffic |
| 3 | Payment provider latency is outside our control | assumption | needs verification | the main cost is untouchable |

## Sought
p75 click-to-interactive lower than today's baseline, for these givens, with conversion within its normal weekly range.
Out of scope: native apps, cart page, payment provider changes.

## Construction
Measurement first: the ticket names no baseline, so the browser timing for this interval must exist before any change can be shown to help.

## Acceptance Criteria
| Criterion | Verifier | Failure it catches |
|---|---|---|
| p75 click-to-interactive below baseline | browser timing over one week | optimizing a server metric users do not feel |
| conversion within normal range | weekly conversion comparison | speed bought with abandoned orders |

## Open Questions
1. Does "feel faster" mean this interval, or the whole checkout? (changes the work)
2. Is mobile web in scope? (changes the measurement)
```

What the construction exposed: the request was a problem with a missing baseline and two implied asks that would each change the plan.

## 2. Prove before claiming: explicit state machine

Theorem: for the billing workflow, replacing scattered status booleans with an explicit state machine removes the invalid combination "paid and cancelled" without changing public API behavior.

```text
P1. The current code permits paid=true with cancelled=true. [Evidence: billing/status.py sets the flags independently]
P2. "Paid and cancelled" violates the invariant "a cancelled order is never charged". [Definition]
P3. The state machine has no state that is both Paid and Cancelled, and every transition is listed. [CN10: construction]
P4. Therefore the new design cannot represent the invalid combination. [P3, P2, CN3]
P5. Public responses are produced from the same serializer fields as before. [Evidence: serializer unchanged; contract tests pass]
Therefore the theorem holds for the combinations and responses examined. [CN2, CN12]

Attack: data already stored with both flags set has no state to map to (case split, CN9).
Repair: the theorem now covers new writes; a migration must map existing rows, and that mapping is a separate proposition with its own verifier.
```

## 3. Settle a disagreement: "Eventual consistency is fine for the cart"

```text
Constructing: Settle a disagreement. Scope: two engineers disagree on the cart store's consistency model.

Definitional: "consistent" means "read-your-writes within a session" to A and "no stale reads anywhere" to B. Resolution: name both; the product only needs the first.
Postulate: A grants that a stale cart for a few seconds is harmless; B does not, because of flash sales. Owner of the choice: the product manager for checkout.
Inferential: B argues "stale reads exist, so oversells will happen". That does not follow: oversell prevention lives in the inventory reservation at checkout, not in the cart read. [CN7]
Evidential: how long replicas lag at peak is a fact. Settle it with replica lag from the last flash sale.

What remains: whether read-your-writes holds during failover. That is one evidential question and one postulate for the owner.
```

## 4. Acceptance criteria before handing work to an agent

Input: "I'm letting an agent build the CSV import overnight. What should I write down so I can tell in the morning whether it built what I meant?"

```text
## Intent
Admins upload a CSV of users; valid rows become accounts, invalid rows are reported, nothing partial is left behind.

## Definitions
valid row: has email, unique within the file and the database, and a known role.
nothing partial: either all valid rows commit or none do, per upload.

## Postulates The Work Must Not Assume
- Files are UTF-8 (some exports are UTF-16).
- Files are small enough to load into memory.

## Criteria
| # | Criterion | Verifier | Failure it catches | Can it be gamed? |
|---|---|---|---|---|
| 1 | Invalid rows are reported with line numbers and never create accounts | fixture with 3 invalid rows among 10 | silent skips | tests written by the agent could share its mistake; use a fixture you wrote |
| 2 | A failure mid-file leaves no accounts | fault injected at row 6 | partial imports | the agent's tests only cover happy paths |
| 3 | A UTF-16 file with a byte-order mark imports correctly | a real UTF-16 export | encoding assumption | a check with different surface features than the tests |

## Review Plan
Run criterion 2 first: it is the irreversible failure.
```
