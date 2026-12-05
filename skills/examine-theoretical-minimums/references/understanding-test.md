# Understanding Test

Use when someone asks whether they, or a teammate, actually understand a concept, a system, or work they did not author, rather than merely recognize it. Recognition (picking the right option, green CI) is the cheap verifier; regeneration on a novel instance, plus changed behavior, is the real one.

## Kernel

### Behavioral Verification of Understanding

- **Kernel:** understanding is a hidden internal state, observable only through its
  lossy, lagged, noisy projection onto action across _varied_ instances.
- **Transfer:** the only honest verifier of "I understand" is regeneration on a new
  instance with different surface features — and changed downstream behavior.
- **Break:** four confounds — akrasia (understood, didn't act), cargo-cult (acted
  without understanding), latency (surfaces later, or as restraint), tacit knowledge
  (shows only in action). One action is one coin toss; sample many.

## Template

```text
## The Claimed Understanding

## Cheap Verifier (recognition)
(can they pick the right answer when shown options?)

## Real Verifier (regeneration)
(a NOVEL instance, different surface features, that forces generation)

## Behavioral Signal
(what changed action over a varied trajectory would prove it)

## Confounds to Rule Out
(akrasia / cargo-cult / latency / tacit)

## Verdict: solver installed, or only a verifier?
```
