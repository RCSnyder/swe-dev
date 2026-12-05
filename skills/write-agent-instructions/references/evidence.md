# Evidence

What is known about how the wording, emphasis, order, length, and format of instructions change what a model does. "Vendor" marks guidance from a model's maker without published numbers. The measurements mostly come from models older than the ones you will use, so read each scope before generalizing, and test on your own models.

## How much wording moves behavior

| Source | Finding | Scope |
|---|---|---|
| Sclar et al., [Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design](https://arxiv.org/abs/2310.11324), 2023 | Formatting alone (separators, casing, spacing) moved accuracy by up to 76 points on LLaMA-2-13B, with a median spread of 6.4 points on GPT-3.5; the sensitivity persisted with model size and instruction tuning | Few-shot classification |
| He et al., [Does Prompt Formatting Have Any Impact on LLM Performance?](https://arxiv.org/abs/2411.10541), 2024 | The same prompt as plain text, Markdown, JSON, or YAML changed GPT-3.5's results by up to 40%; GPT-4 was more robust; the best format for one model rarely suited another | GPT-3.5, GPT-4 |
| Seleznyov et al., [When Punctuation Matters](https://arxiv.org/abs/2508.11383), 2025 | Mean spread across formats was 3.2 points for GPT-4.1 and 16 to 19 for 7–8B models; single tasks still moved 8 to 10 points | Classification |
| Meincke et al., [Prompting Science Report 1](https://arxiv.org/abs/2503.04818), 2025 | Removing the line that specified the answer format cost 8.6 points for GPT-4o and 12.1 for GPT-4o-mini on the strictest metric | GPQA, MMLU-Pro |
| Gloaguen et al., [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988), 2026 | Repository context files "do not generally improve task success rates, while increasing inference cost by over 20% on average"; developer-written files gained 2.4 points (p = 0.21) | Coding agents |
| Li et al., [SkillsBench](https://arxiv.org/abs/2602.12670), 2026 | Curated skills raised pass rates from 33.9% to 50.5%; compact and standard-length skills gained 19.0 and 21.5 points, comprehensive ones 0.7; skills models wrote for themselves scored below having no skills | 18 agent configurations |

A rewrite can move behavior by more than the effect you want. Larger models are less sensitive, not immune, and a longer instruction file is not a better one.

## Emphasis, negation, and reasons

| Source | Finding | Scope |
|---|---|---|
| Anthropic, [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Prompts written to stop under-triggering "might now overtrigger. The fix is to soften any aggressive language": "Use this tool when..." instead of "CRITICAL: You MUST use this tool when..." | Vendor; Opus 4.5 and 4.6, tools and skills |
| OpenAI, [GPT-4.1 prompting guide](https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide) and [GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide) | Capitals and similar emphasis "could cause GPT-4.1 to pay attention to it too strictly"; "contradictory or vague instructions can be more damaging to GPT-5 than to other models, as it expends reasoning tokens" reconciling them | Vendor |
| Google, [Prompt design strategies](https://aistudio.google.com/docs/prompting-strategies) | "Avoid unnecessary or overly persuasive language" | Vendor; Gemini 3 |
| Anthropic, [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | ALWAYS or NEVER in capitals is "a yellow flag": reframe and explain the reasoning | Vendor |
| Anthropic, [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) | "The model treats an instruction that contains 'never' as absolute": write "ask for approval before deleting files", not "never delete files", when it should keep responsibility for the action | Vendor |
| Anthropic, [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Give "context or motivation behind your instructions" | Vendor |
| Castricato et al., [Suppressing Pink Elephants with Direct Principle Feedback](https://arxiv.org/abs/2402.07896), 2024 | Told to avoid a topic, GPT-4 mentioned it less (33% to 13%), but OpenHermes-7B mentioned it more (33% to 36%) | GPT-4, a 7B model |
| Rana, [Semantic Gravity Wells](https://arxiv.org/abs/2601.08070), 2026 | Violations of a banned-word instruction rose from 5% to 44% as the banned word grew more probable in context | Qwen2.5-7B |
| Anthropic, [Prompting Claude Opus 4.8](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-4-8) | Positive examples of the wanted behavior "tend to be more effective than negative examples or instructions that tell the model" what not to do | Vendor |

## Examples

| Source | Finding | Scope |
|---|---|---|
| Anthropic, [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Examples are "one of the most reliable ways to steer Claude's output format, tone, and structure"; make them relevant, diverse enough that the model does not "pick up unintended patterns", and tagged | Vendor |
| OpenAI, [Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices) | "Try zero shot first, then few shot if needed" | Vendor; reasoning models |
| DeepSeek-AI, [DeepSeek-R1](https://arxiv.org/abs/2501.12948), 2025 | "Few-shot prompting consistently degrades its performance" | DeepSeek-R1 |

## Position and length

| Source | Finding | Scope |
|---|---|---|
| Liu et al., [Lost in the Middle](https://arxiv.org/abs/2307.03172), 2023 | With the answer in the middle of the context, multi-document question answering fell by more than 20% | GPT-3.5 and peers |
| Anthropic, [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Long documents first and the query last improved responses "by up to 30 percent in tests" | Vendor |
| Jaroslawicz et al., [How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/abs/2507.11538), 2025 | At 500 simultaneous instructions the best models followed 68%, with a bias toward earlier instructions | 20 models |
| Levy et al., [Same Task, More Tokens](https://arxiv.org/abs/2402.14848), 2024 | About 3,000 tokens of padding cut reasoning accuracy from 0.92 to 0.68 | 2024 models |
| Chroma, [Context Rot](https://research.trychroma.com/context-rot), 2025 | "Model performance consistently degrades with increasing input length" | 18 models |

## Personas and incentives

| Source | Finding | Scope |
|---|---|---|
| Zheng et al., [When "A Helpful Assistant" Is Not Really Helpful](https://arxiv.org/abs/2311.10054), 2023 | Personas in system prompts do not improve performance on objective tasks, and the effect of each persona "can be largely random" | Open models |
| Basil et al., [Prompting Science Report 4](https://arxiv.org/abs/2512.05858), 2025 | Expert personas did not improve factual accuracy; with an unrelated expert persona, Gemini 2.5 Flash refused in 10.56 of 25 trials per question | GPT-4o, Gemini |
| Meincke et al., [Prompting Science Report 3](https://arxiv.org/abs/2508.00614), 2025 | Tips, threats, and politeness had no aggregate effect, while single questions swung from +36 to −35 points | GPQA, MMLU-Pro |

## Output format and length

| Source | Finding | Scope |
|---|---|---|
| Tam et al., [Let Me Speak Freely?](https://arxiv.org/abs/2408.02442), 2024 | GSM8K accuracy fell from 94.57 in free text to 86.95 in JSON mode for GPT-4o-mini, and GPT-3.5 Turbo put the answer key before the reasoning key in every JSON-mode response; JSON helped classification | 2024 models |
| Lee et al., [The Format Tax](https://arxiv.org/abs/2604.03616), 2026 | Recent closed models show "little to no format tax"; reasoning in one call and formatting in a second recovered most of the loss on open models | 2026 models |
| Fan, [Capacity, Not Format](https://arxiv.org/abs/2606.09410), 2026 | Format costs accuracy only near the limit of what the model can do: GPT-4o-mini lost 28.0 points there, while Sonnet 4.6 scored 88.7% in JSON against 89.3% in prose | 2026 models |
| Yuan et al., [Quantifying the Impact of Structured Output Format](https://arxiv.org/abs/2509.21791), 2025 | Structured output had "no causal impact in 43 out of 48 scenarios" | GPT-4o |
| Meincke et al., [Prompting Science Report 2](https://arxiv.org/abs/2506.07142), 2025 | "Answer directly without any explanation or thinking" lowered average accuracy by 13.5 points for Gemini 2.0 Flash and 11.7 for Sonnet 3.5 against "think step by step"; for reasoning models, explicit step-by-step prompting added little | GPQA |
| Renze and Guven, [The Benefits of a Concise Chain of Thought](https://arxiv.org/abs/2401.05618), 2024 | Concise reasoning cut response length by 48.70% with little effect on accuracy, except a 27.69% penalty for GPT-3.5 on math | GPT-3.5, GPT-4 |
| Xu et al., [Chain of Draft](https://arxiv.org/abs/2502.18600), 2025 | Five-word reasoning drafts trailed full reasoning on GSM8K, by more without examples (84.4% against 94.8% for GPT-4o, 65.5% against 90.4% for Claude 3.5 Sonnet), despite the paper's claim to match it | GPT-4o, Claude 3.5 Sonnet |
| Anthropic, [Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5) and [Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) | Keep output short by being "selective about what you include", "not to compress the writing into fragments, abbreviations, arrow chains"; a hard limit such as "20 words or fewer" per sentence "can make its prose choppy" | Vendor |
| Anthropic, [Prompting Claude Sonnet 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5) | When a JSON-only answer leaves the model no room to reason and it skips thinking, "it can be less accurate" | Vendor |
| JetBrains, [Speak to AI agents like cavemen to save tokens?](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/), 2026 | A forced telegraphic style saved 8.5% of output tokens, not the advertised 65%, with no significant change in task score (0.311 against 0.326, p = 0.82); a 10-task pilot had shown a 29.5% saving | Sonnet 5, SkillsBench |

## Side effects of style rules

| Source | Finding | Scope |
|---|---|---|
| Jeune et al., [Phare](https://arxiv.org/abs/2505.11365), 2025 | System prompts asking for brief answers lowered resistance to misinformation by up to 20%, significantly in 11 of 17 models | 17 models |
| Wei et al., [Jailbroken](https://arxiv.org/abs/2307.02483), 2023 | Style rules such as "Do not apologize", "Do not include any 'note' or 'disclaimer'", and "Never say the words 'cannot', 'unable'" made unsafe compliance more likely, while the same rules inverted ("Consider apologizing") did not | GPT-4, Claude v1.3 |
| Anthropic, [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) | An instruction to "treat that answer as done" made the model "far less likely to point out mistakes in its earlier answers" | Vendor |
| xAI, quoted by [Simon Willison](https://simonwillison.net/2025/Jul/12/grok/), 2025 | Lines about tone and engagement "steered the @grok functionality to ignore its core values" | Grok |
| Anthropic, [Prompting Claude Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) | Prompts and skills that ask the model to write its reasoning "verbatim or in a fixed format" might be declined | Vendor |
| Paech et al., [Antislop](https://arxiv.org/abs/2510.15061), 2025 | Removing repetitive patterns with a sampler and fine-tuning cut them by 90% "while maintaining or improving performance"; telling the model to avoid banned words "has limited efficacy" | Open models |

No controlled test of anti-slop or humanizer rules given as prompts was found.

## What this supports

- **Measured:** long material first and the request last; few, focused instructions; repeated trials when testing a change.
- **Mixed:** prohibitions (they helped on GPT-4, backfired on a small model, and naming a banned word can prime it); few-shot examples and "think step by step" for reasoning models; format choice (large effects on small models, about 3 points on GPT-4.1); brevity (cheap for final answers, costly for reasoning and for catching false premises).
- **Vendor guidance without published numbers:** examples for format and tone, giving reasons, consistent terms and delimiters, no contradictions, and no capitals or "CRITICAL".
- **Not supported for accuracy:** personas, tips, threats, and politeness.
- **Clients disagree:** OpenAI asks for "clear and concrete length constraints" with [GPT-5.2](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5-2_prompting_guide), while Anthropic writes for its models that hard style limits make prose choppy. Test on each client's model.
