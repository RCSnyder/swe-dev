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
