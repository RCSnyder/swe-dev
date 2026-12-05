# Sources

PRISM is an original synthesis, not a merge of the texts below. It keeps what they agree on: lead with what the reader needs, cut habitual rhetoric, keep every qualification that carries meaning, and match the reader's register. It rejects banned-word lists, fake signs of human authorship, and tuning text to evade detectors.

## Plain language

- [PLAIN, What is plain language?](https://plainlanguagenetwork.org/plain-language/what-is-plain-language/) quotes the International Plain Language Federation's definition, which this skill's opening adapts: a communication is in plain language "if its wording, structure, and design are so clear that the intended audience can easily find what they need, understand what they find, and use that information."
- [ISO 24495-1:2023, Plain language — Part 1: Governing principles and guidelines](https://www.iso.org/standard/78907.html): the international standard for plain language.
- [Digital.gov plain language guides](https://digital.gov/guides/plain-language): United States federal guidance for writing to a specific audience, as the Plain Writing Act of 2010 requires.
- [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/): a controlled language for technical documentation.

## Evidence

- [Kobak et al., Delving into LLM-assisted writing in biomedical publications through excess vocabulary (arXiv 2406.07016)](https://arxiv.org/abs/2406.07016): across more than 15 million PubMed abstracts from 2010 to 2024, the arrival of language models brought an abrupt rise in certain style words, such as "delves" (28 times its expected frequency), "underscores", and "showcasing", and implies that at least 13.5% of 2024 abstracts were processed with a language model.
- [Jeune et al., Phare (arXiv 2505.11365)](https://arxiv.org/abs/2505.11365): system prompts asking for brief answers lowered resistance to misinformation by up to 20%, significantly in 11 of 17 models. Brevity must never cost a caveat or a correction.
- [Anthropic, Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5): "Being readable and being concise are different things, and readability matters more"; keep output short by being "selective about what you include", "not to compress the writing into fragments, abbreviations, arrow chains". [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) adds that a hard limit such as "20 words or fewer" per sentence "can make its prose choppy".
- [JetBrains, Speak to AI agents like cavemen to save tokens?](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/): a forced telegraphic style saved 8.5% of output tokens, not the advertised 65%, with no significant change in task score.
- [Castricato et al., Suppressing Pink Elephants (arXiv 2402.07896)](https://arxiv.org/abs/2402.07896), [Rana, Semantic Gravity Wells (arXiv 2601.08070)](https://arxiv.org/abs/2601.08070), and [Paech et al., Antislop (arXiv 2510.15061)](https://arxiv.org/abs/2510.15061): telling a model to avoid a word or topic works partly on large models, can backfire on small ones, and fails more often the likelier the word is. Describe the target instead of banning words.

The evidence on how instructions to a model change its behavior is in [write-agent-instructions](../../write-agent-instructions/references/evidence.md).

## Prose skills that informed PRISM

Each is described by its own stated purpose.

- [Tropes.fyi, The Writing Whip](https://tropes.fyi/whip): every trope in the Tropes directory of AI writing patterns, stated as an instruction, with the triggers behind them.
- [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd): stops a coding agent from burying the answer.
- [alexgreensh/attention-span](https://github.com/alexgreensh/attention-span): output styles that are easier to pay attention to.
- [conorbronsdon/grokkable-output](https://github.com/conorbronsdon/grokkable-output): replies readable in one pass, with the verdict first, prose over fake structure, and claims traced to evidence.
- [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing): audits and rewrites text to remove AI writing patterns.
- [conorbronsdon/write-like-me](https://github.com/conorbronsdon/write-like-me): builds a voice profile from a person's writing and checks drafts against it.
- [larashero3-dotcom/writing-dna-skill](https://github.com/larashero3-dotcom/writing-dna-skill): distills a writing style so it can be reproduced.
- [blader/humanizer](https://github.com/blader/humanizer), [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop), [theclaymethod/unslop](https://github.com/theclaymethod/unslop), and [mshumer/unslop](https://github.com/mshumer/unslop): remove signs of machine-generated writing.
- [forjd/better-writing](https://github.com/forjd/better-writing): prose that is clear, specific, and human.
- [horizon-loop/crisp](https://github.com/horizon-loop/crisp): a writing protocol for people and language models.
- [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish): documentation in ASD-STE100 Simplified Technical English.
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman): shorter answers and tool output.
- [obra/the-elements-of-style](https://github.com/obra/the-elements-of-style): Strunk's *The Elements of Style* (1918) prepared for agents.
- [mattpocock/skills](https://github.com/mattpocock/skills): Matt Pocock's writing skills.
