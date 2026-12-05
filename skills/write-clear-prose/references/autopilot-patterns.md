# Autopilot patterns

Rhetorical autopilot is prose produced by habit rather than by the content: constructions that would appear whatever the subject was. Judge each instance by what it does and how often it recurs. It is a defect when it stands in for meaning, distorts emphasis, repeats predictably, or clashes with the intended voice. An instance that does real work stays: a true contrast, a deliberate group of three, an earned metaphor.

## How to revise

1. Read the draft for meaning first, and note in a line what each paragraph says. A paragraph with no line to write is a candidate for deletion.
2. Mark instances of the patterns below, and count repeats. One rhetorical question is a choice; one per paragraph is a habit.
3. Fix each instance by saying what the pattern stood in for. If it stood in for nothing, delete the whole sentence rather than trimming words from it.
4. Compare the result with the original for changed claims, lost qualifications, and lost voice.

## Patterns

| Pattern | Do instead | Weak, then better |
|---|---|---|
| Automatic praise, agreement, sympathy, or flattery | Respond to the substance. Acknowledge real emotion plainly, and disagree respectfully when warranted. | "Great question! You're absolutely right that the lock matters." Then: "Yes: the retry runs before the lock is released, so two workers can charge the card." |
| Announcing honesty, insight, directness, or importance | State the claim and show why it matters. | "To be honest, this is a crucial point." Then: "This choice fixes the schema for every client." |
| Manufactured contrasts, negation chains, exaggerated reversals | State the actual distinction, cause, or qualification. | "It's not a bug. It's not a feature. It's a philosophy." Then: "The behavior is intended: the cache trades freshness for latency." |
| Forced symmetry, decorative groups of three, repeated parallel fragments | Let the material set the number and arrangement of items. | "Faster. Simpler. Stronger." Then: "Builds finish in 40 seconds instead of 3 minutes." |
| Vague intensifiers, grand significance, buzzwords, promotional abstraction | Name the mechanism, observable property, or evidence, and delete evaluation nothing supports. | "A robust, seamless integration." Then: "The integration retries a failed webhook for 24 hours." |
| Stock metaphors, slogans, aphorisms, inspirational closers | Explain literally unless the image adds insight, feeling, or voice. | "At the end of the day, data is the new oil." Then: the specific claim about the data, or nothing. |
| Performative depth: rhetorical questions answered at once, staged revelations | Give the insight directly. Keep questions and suspense for real teaching or rhetorical work. | "So what does this mean? It means the index is unused." Then: "The index is unused." |
| Empty transitions, restated claims, formulaic introductions and conclusions | Connect ideas by their real relation, merge repetition, and keep a summary only when it adds something. | "In conclusion, as we have seen, caching helps." Then: end on the decision the reader must make, or end. |
| Vague authorities, unspecified consensus, invented examples presented as fact | Attribute claims to actual evidence, and label hypothetical or illustrative material. | "Experts agree that this scales." Then: cite who measured it, or "We expect this to scale; we have not load-tested it." |
| Habitual hedges or overconfident declarations | Match the wording to the evidence. Keep meaningful uncertainty and drop redundant qualifiers. | "This could potentially perhaps help." Then: "This may help; we have not measured it." |
| Unnatural formality, uniformly polished cadence, conspicuous synonym rotation | Write in the requested register, repeat the precise term, and let rhythm follow the thought. | "Utilize", "leverage", and "employ" for one action. Then: "use", every time. |
| Excess headings, bold labels, bullets, arrows, icons, or templates | Use the simplest structure that makes the material navigable. | Six headings over a three-paragraph answer. Then: three paragraphs. |
| Formulaic empathy, canned reassurance, artificial intimacy | Acknowledge the actual situation without diagnosing, patronizing, or presuming a relationship. | "I completely understand how frustrating this must be!" Then: "That error blocks the deploy; here is the fastest workaround." |
| Generic offers, follow-up bait, ceremonial sign-offs | Stop when the task is complete, and offer a next step only when it is materially useful. | "Let me know if you have any other questions!" Then: nothing. |

## Words as cues, not bans

Some words became far more frequent once language models arrived. In 2024 biomedical abstracts, rare words such as "delves", "underscores", and "showcasing" appeared 11 to 28 times as often as their earlier trend predicted, and common ones such as "potential", "findings", and "crucial" rose too ([Kobak et al.](sources.md#evidence)). Such a word is a cue to reread the sentence for a pattern above, never a reason to delete the word: "potential" and "findings" are often exactly right. A banned-word list produces conspicuous synonyms, which is another pattern above, and telling a model to avoid a word can make the word more likely ([sources](sources.md#evidence)).

## Leave these alone

- Quotations, titles, terms of art, and required boilerplate such as a legal notice or a commit-message convention.
- Forms the genre expects: the repetition in a speech, the warmth of a toast, the call to action of an honest sales page.
- The author's deliberate voice in an edit: dashes, fragments, long sentences, and hedges they chose.
- A single instance that does real work. The defect is substitution and frequency, not the construction.

## Do not fake humanness

Make text read as written by a person by making it specific, true, and written for its reader. Adding typos, random slang, arbitrary variation in sentence length, fake opinions, fabricated anecdotes, or punctuation changes does the opposite: it adds noise and sometimes falsehood. Style patterns do not prove authorship, so never claim they do, and never tune text to evade an AI detector.
