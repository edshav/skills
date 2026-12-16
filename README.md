# skills

A collection of reusable instruction modules ("skills") for AI coding agents — each one a self-contained directory with a `SKILL.md` ([SKILL format](https://agentskills.io/specification)) plus any supporting code or docs.

Each skill is harness- and LLM-agnostic. Drop the folder into your agent's skills directory (e.g. `~/.claude/skills/` for Claude Code, `~/.agents/skills/` for Codex, or the equivalent for your tool), or paste the body of `SKILL.md` into your agent's instruction surface (Cursor rules, Aider conventions, custom GPT system prompt, raw API `system` message, …). See each skill's README for the full per-tool install matrix.

## Skills in this repo

| Skill                                         | What it does                                                                                                                                                                                                                                                                            |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`mutation-analyzer`](mutation-analyzer/)     | Turns the agent into an investigative staff engineer for **mutation-oriented** code analysis — "if I change X, what breaks, where does it silently corrupt, and where does it loudly fail?" Persists structured, code-grounded knowledge files under a `wiki/code-analysis/` directory. |
| [`generate-tasks-json`](generate-tasks-json/) | Bulk-creates well-structured GitHub issues from a single JSON file, plus the **planning methodology** (contract-as-seam decomposition, two-level hierarchy, one Feature + two contract sides by default) that the agent applies when drafting that JSON.                                |
| [`reader-test`](reader-test/)                 | Finds the errors in a spec, plan or estimate that its **own author cannot see**, by handing the file to readers who have nothing but the file — one reader per lens (executor, numbers, source fidelity, internal consistency, money/data risk), each forbidden the others' territory. |
| [`lanes`](lanes/)                             | Runs a multi-PR effort as one **coordinator** session that writes no code plus parallel **lane** sessions in their own worktrees: a plan file with the PR map and function-level lane cut, a brief template, and the state that would die with a session kept in files. |
| [`harness-audit`](harness-audit/)             | Audits a project's agent harness (Claude Code, Codex, Cursor or similar) against a catalogue of agentic-engineering ideas ("what can run without me next?"), answers its audit questions with evidence from the repo, and proposes **at most 7** ranked changes, read-only until you pick. |
| [`find-skills`](find-skills/)                 | Discovers and installs agent skills from the open skills ecosystem (`npx skills`, [skills.sh](https://skills.sh/)). A verbatim copy of [vercel-labs/skills](https://github.com/vercel-labs/skills/tree/main/skills/find-skills), MIT; ships without evals.                              |
| [`receiving-code-review`](receiving-code-review/) | Makes the agent verify review feedback against the code before applying it, and push back with technical reasoning instead of performative agreement. A verbatim copy of [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/receiving-code-review), MIT; ships without evals. |

Each skill ships with a generic `evals/evals.json` probing the rules it enforces — customize the placeholders to refer to real entities in your codebase and run with the eval harness of your choice, or with `python3 -I scripts/run-evals.py <skill>` (needs the `claude` CLI; two model calls per eval, so run it by hand when a rule changes, not in CI).

## Layout

Each skill is its own self-contained directory.

Start with each skill's `README.md` for the overview, then `SKILL.md` for the actual prompt body.

## Installation

`reader-test` Claude Code plugin:

```
/plugin install reader-test --marketplace edshav/skills
```

`lanes` Claude Code plugin:

```
/plugin install lanes --marketplace edshav/skills
```

`harness-audit` Claude Code plugin:

```
/plugin install harness-audit --marketplace edshav/skills
```

Telegram MCP plugin (read-only access to your own Telegram account, see [edshav/telegram-ai](https://github.com/edshav/telegram-ai)):

```
/plugin install telegram --marketplace edshav/skills
```

djinni plugin (scrapes a djinni.co job search into one Markdown file and analyses the postings, invoked as `/djinni:scrape <URL>`, see [edshav/djinni-scraper](https://github.com/edshav/djinni-scraper)):

```
/plugin install djinni --marketplace edshav/skills
```

timelog plugin (hours from your Claude Code sessions per project directory, confirmed by you into a CSV you keep locally, invoked as `/timelog:timelog`, see [edshav/timelog](https://github.com/edshav/timelog)):

```
/plugin install timelog --marketplace edshav/skills
```

`generate-tasks-json` and `mutation-analyzer` ship as separate opt-in plugins:

```
/plugin install generate-tasks-json --marketplace edshav/skills
/plugin install mutation-analyzer --marketplace edshav/skills
```

`find-skills` plugin (copied from [vercel-labs/skills](https://github.com/vercel-labs/skills), MIT):

```
/plugin install find-skills --marketplace edshav/skills
```

`receiving-code-review` plugin (copied from [obra/superpowers](https://github.com/obra/superpowers), MIT):

```
/plugin install receiving-code-review --marketplace edshav/skills
```

Two common modes per skill, regardless of harness:

- **Native SKILL install** (Claude Code, Codex, other SKILL-aware harnesses): copy the skill folder into the agent's skills directory — per-project (e.g. `<your-repo>/.claude/skills/<skill-name>/`, `<your-repo>/.agents/skills/<skill-name>/`) or user-global (e.g. `~/.claude/skills/<skill-name>/`, `~/.agents/skills/<skill-name>/`).
- **Instruction-surface install** (Cursor, Aider, Copilot, Gemini CLI, custom GPTs, raw API): paste the body of `SKILL.md` into the agent's instruction surface — see each skill's README for the per-tool path.

Most SKILL-aware harnesses auto-load skills on session start; trigger phrases declared in the frontmatter route automatically. In tools without auto-trigger metadata, invoke the skill explicitly (each skill's README documents its trigger phrases and explicit mode prefixes where applicable).

## Contributing

Open an issue or PR. New skills welcome — see [`mutation-analyzer`](mutation-analyzer/) and [`generate-tasks-json`](generate-tasks-json/) for the file layout to imitate. Every skill directory carries `SKILL.md`, `README.md`, `evals/evals.json` and `LICENSE`; keep all four in sync when a rule changes.

## License

[MIT](./LICENSE). Each skill also carries its own LICENSE.
