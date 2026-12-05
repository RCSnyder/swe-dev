# References

Sources for the repo-wide rules in [AGENTS.md](AGENTS.md). Research behind a single skill's method lives in that skill's `references/` folder.

## One package for every client

- [Agent Plugins 1.0 specification](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md): the root `plugin.json` that Codex, VS Code, and Copilot CLI read.
- [Agent Plugins 1.0 in VS Code, Copilot CLI, and the Copilot app](https://blog.github.com/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app/): client support for that manifest.
- [VS Code agent plugin reference](https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference): install links and plugin layout in VS Code.
- [Codex plugin packaging](https://developers.openai.com/plugins/build/plugins) and [Codex plugin marketplaces](https://learn.chatgpt.com/docs/plugins): how Codex finds and installs the plugin.
- [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents): subagents are standalone TOML files, not plugin content, so a plugin cannot ship them portably.
- [Claude Code plugins reference](https://code.claude.com/docs/en/plugins-reference) and [plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces): `.claude-plugin/plugin.json` and `marketplace.json`.
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents): subagent names cannot contain colons, another reason to ship skills.
- [Agent Skills specification](https://agentskills.io/specification): the `SKILL.md` format every client reads, including the name and description rules.

## Skills instead of agents

- [When Single-Agent with Skills Replace Multi-Agent Systems and When They Fail (arXiv 2601.04748)](https://arxiv.org/abs/2601.04748)
- [A strong single-agent baseline for multi-agent workflows (arXiv 2601.12307)](https://arxiv.org/abs/2601.12307)
- [Towards a Science of Scaling Agent Systems (arXiv 2512.08296)](https://arxiv.org/abs/2512.08296)
- [Why Do Multi-Agent LLM Systems Fail? (arXiv 2503.13657)](https://arxiv.org/abs/2503.13657)
- [Cognition, Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Vercel, AGENTS.md outperforms skills in our agent evals](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals): skills that are never triggered do nothing, so descriptions must name their triggers.

## One job per skill, with clear boundaries

- [Anthropic, Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): third-person descriptions that say what and when, `SKILL.md` under 500 lines, references one level deep.
- [Anthropic, Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills): progressive disclosure, loading reference files only when needed.
- [More Skills, Worse Agents? Skill Shadowing (arXiv 2605.24050)](https://arxiv.org/abs/2605.24050): overlapping skills pull requests away from the right one.
- [The Scaling Laws of Skills in LLM Agent Systems (arXiv 2605.16508)](https://arxiv.org/abs/2605.16508): selection gets harder as a library grows.
- [SkillsBench (arXiv 2602.12670)](https://arxiv.org/abs/2602.12670): curated, focused skills help; exhaustive bundles help less.

## Names

No study compares gerund, imperative, and noun-phrase skill names head to head. The evidence shows that agents read names, that a name can outweigh its description, and that a name helps when it is meaningful, distinct from its siblings, and consistent with the rest of the set. API naming convention settles the form: an operation someone invokes is an imperative verb and its object, with verbs from a small vocabulary in which each verb has one meaning. The [verb table](AGENTS.md#verbs) is that vocabulary, and [design-apis](skills/design-apis/references/ergonomics.md#naming) applies the same rules to interfaces in general.

What agents do with names:

- [From Internal Evidence to Behavioral Commitment in Embodied Skill Selection (arXiv 2612.00018)](https://arxiv.org/abs/2612.00018): when the right skill and a close sibling swapped names, small vision-language models followed the right name two to four times more often than the right description.
- [Claude Code skills](https://code.claude.com/docs/en/skills) and [Codex skills](https://developers.openai.com/codex/skills): with many skills installed, Claude Code keeps every name but drops descriptions to fit its listing budget, and Codex shortens descriptions first. A name has to carry its job alone.
- [Which Metadata Matters for LLM Tool Selection in MCP? (arXiv 2610.14334)](https://arxiv.org/abs/2610.14334): among plausible names, wording rarely changed selection (6 of 29 estimates), including a verb-object against a noun-phrase variant.
- [Don't Adapt Small Language Models for Tools; Adapt Tool Schemas to the Models (arXiv 2510.07248)](https://arxiv.org/abs/2510.07248) and [ToolSandbox (arXiv 2408.04682)](https://arxiv.org/abs/2408.04682): meaningless names cut small models' accuracy sharply and barely moved frontier models.
- [Microsoft Research, Tool-space interference in the MCP era](https://www.microsoft.com/en-us/research/blog/tool-space-interference-in-the-mcp-era-designing-for-agent-compatibility-at-scale/): generic names such as `search` collide across servers.

What the vendors recommend:

- [Anthropic, Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): gerunds preferred, action-oriented names such as `process-pdfs` acceptable, vague names and inconsistent patterns to avoid. No evaluation is cited.
- [OpenAI skill-creator](https://github.com/openai/skills/blob/49f948f/skills/.system/skill-creator/SKILL.md): "Prefer short, verb-led phrases that describe the action."
- Neither [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95b) nor [openai/skills](https://github.com/openai/skills/tree/49f948f) names a skill with a gerund: 0 of 62 names at those commits.

How API design names operations:

- [Swift API Design Guidelines](https://www.swift.org/documentation/api-design-guidelines/): operations with side effects read as imperative verb phrases (`x.sort()`); `-ing` names a variant without side effects (`strippingNewlines()`) or a capability (`ProgressReporting`).
- [Google AIP-190](https://google.aip.dev/190) and [AIP-136](https://google.aip.dev/136): method names are `VerbNoun` from "a simple, consistent, and small vocabulary", with the same term for the same concept and different names for different concepts.
- [PowerShell approved verbs](https://learn.microsoft.com/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands): Verb-Noun names from an approved list, never a synonym of an approved verb and never a form such as `Getting`, so users can predict what a command does.
- [Joshua Bloch, How to Design a Good API and Why it Matters](https://research.google.com/pubs/archive/32713.pdf): names should explain themselves, the same word should mean the same thing throughout, and a thing that is hard to name is usually badly designed.
- [Command Line Interface Guidelines](https://clig.dev/): use the same verbs across different objects, and avoid ambiguous or similarly named commands.
- [On the Naming of Methods: A Survey of Professional Developers (arXiv 2102.13555)](https://arxiv.org/abs/2102.13555): 85% of more than 1,100 developers agree that a method name should contain a verb.
- [Høst and Østvold, Debugging Method Names (2009)](http://publ.nr.no/rask/old/hoest_oestvold_ecoop2009.pdf): readers predict behavior from the verb, so a verb that misdescribes the method is a naming bug, and near-synonyms such as `create` and `new` should be merged unless their uses differ.

How people find a name:

- [Furnas et al., The vocabulary problem in human-system communication (1987)](https://doi.org/10.1145/32206.32212), with the data in [Statistical Semantics (1983)](https://archive.org/details/bstj62-6-1753): two people chose the same word for the same thing less than 20% of the time (8% for command verbs), and the best single name succeeded only 16–36% of the time. Recognizing many words works, which is the job of a description's `Use when` triggers.
- [Fu and Pirolli, SNIF-ACT (2007)](https://research.google.com/pubs/archive/25938.pdf): people choose the label whose words overlap their goal, judged against the competing labels (information scent).
- [Green and Blackwell, Cognitive Dimensions of Information Artefacts (1998)](https://www.cl.cam.ac.uk/~afb21/CognitiveDimensions/CDtutorial.pdf): role-expressiveness (purpose readily inferred) and consistency (similar meanings in similar forms), with the caveat that mnemonic labels matter more than consistency.
- [Landauer et al., Natural command names and initial learning (1983)](https://doi.org/10.1145/358150.358157): natural names made little difference, but giving operations that need different syntax different names greatly reduced difficulty.
- [Grudin and Barnard, The Cognitive Demands of Learning and Representing Command Names for Text Editing (1984)](https://doi.org/10.1177/001872088402600404): specific command names were clearly best and unrelated letter strings worst, with abbreviations and the other sets in between.

## Skill text

A skill is a program written in natural language: rewording it changes what the model does, and more of it is not better. These sources carry the repository rule; the evidence behind each writing practice is in [write-agent-instructions](skills/write-agent-instructions/references/evidence.md).

- [Sclar et al., Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design (arXiv 2310.11324)](https://arxiv.org/abs/2310.11324) and [Seleznyov et al., When Punctuation Matters (arXiv 2508.11383)](https://arxiv.org/abs/2508.11383): formatting alone moved accuracy by up to 76 points on a small model, and by 8 to 10 points on single tasks for GPT-4.1 and DeepSeek-V3.
- [SkillsBench (arXiv 2602.12670)](https://arxiv.org/abs/2602.12670): compact skills gained 19 to 21.5 points, comprehensive ones 0.7, and skills that models wrote for themselves scored below having no skills.
- [Gloaguen et al., Evaluating AGENTS.md (arXiv 2602.11988)](https://arxiv.org/abs/2602.11988): repository context files did not generally improve task success, and they raised inference cost by over 20%.
- [Jeune et al., Phare (arXiv 2505.11365)](https://arxiv.org/abs/2505.11365): instructions to answer briefly weakened resistance to misinformation in 11 of 17 models, so a style rule must never cost a caveat or a correction.

## Isolated review

- [Claude Code skills](https://code.claude.com/docs/en/skills): `context: fork`, `argument-hint`, and `disable-model-invocation`.
- [VS Code agent skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference): the same frontmatter in VS Code.
- [Codex skills](https://developers.openai.com/codex/skills): `agents/openai.yaml` and its implicit-invocation policy.
- [Who Verifies the Builder? (arXiv 2610.28667)](https://arxiv.org/abs/2610.28667): checking work in a context separate from the one that produced it.
- [RETRACE, independent patch verification (arXiv 2608.08950)](https://arxiv.org/abs/2608.08950): independent verification of generated patches.
- [Spine, inline execution versus delegation (arXiv 2610.37224)](https://arxiv.org/abs/2610.37224): when delegating to a fresh context pays off and when inline work is better.
