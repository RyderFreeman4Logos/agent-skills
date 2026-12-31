# agent-skills

Public copies of agent skills.

| Directory | License | What it is |
|---|---|---|
| [`skills/wd/`](skills/wd/) | Apache-2.0 | Supervise long tasks with dynamic, evidence-bearing check-ins using `skillcfg`. |
| [`skills/wd-csa/`](skills/wd-csa/) | Apache-2.0 | Legacy WD for installations that read provider TTLs from CSA. |
| [`skills/skillcfg/`](skills/skillcfg/) | Apache-2.0 | Read and validate skill configuration with the `skillcfg` CLI. |
| [`skills/expand-solution-space/`](skills/expand-solution-space/) | Apache-2.0 | Explore and verify alternatives when a proposal, existing system or metric may hide a better approach. [Evaluation kit](evals/expand-solution-space/) · [Web and mobile prompt](#web-and-mobile-chat) |
| [`skills/elicit-credence/`](skills/elicit-credence/) | Apache-2.0 | Elicit binary forecasts with the two-ship experiment. Includes an offline slider and a Python CLI for repeated and mirrored model trials. |
| [`skills/logic-fallacy-auditor/`](skills/logic-fallacy-auditor/) | Apache-2.0 | Reconstruct arguments and audit reasoning against quoted evidence. |
| [`skills/dumbpipe/`](skills/dumbpipe/) | See notice below | Install, configure, and troubleshoot [dumbpipe](https://github.com/n0-computer/dumbpipe) encrypted forwarding. |

The repository is licensed under Apache 2.0. Copyright (c) 2026 obj. See [NOTICE](NOTICE).

## Install

Create the destination, then copy its contents to install or update a skill
(repeatable; existing directory symlinks are preserved):

```bash
mkdir -p "$HOME/.hermes/skills/software-development/wd"
cp -a skills/wd/. "$HOME/.hermes/skills/software-development/wd/"
mkdir -p "$HOME/.hermes/skills/software-development/skillcfg"
cp -a skills/skillcfg/. "$HOME/.hermes/skills/software-development/skillcfg/"
mkdir -p "$HOME/.hermes/skills/research/expand-solution-space"
cp -a skills/expand-solution-space/. "$HOME/.hermes/skills/research/expand-solution-space/"
mkdir -p "$HOME/.hermes/skills/research/elicit-credence"
cp -a skills/elicit-credence/. "$HOME/.hermes/skills/research/elicit-credence/"
mkdir -p "$HOME/.hermes/skills/research/logic-fallacy-auditor"
cp -a skills/logic-fallacy-auditor/. "$HOME/.hermes/skills/research/logic-fallacy-auditor/"
mkdir -p "$HOME/.hermes/skills/devops/dumbpipe"
cp -a skills/dumbpipe/. "$HOME/.hermes/skills/devops/dumbpipe/"
```

Load each skill by its directory name. For legacy CSA installations, use `wd-csa` in place of `wd` in the install commands above. Do not commit tickets, `IROH_SECRET` values, or host-specific unit files into this repository.

## Web and mobile chat

Append the English text below to your system prompt or custom instructions.
No plugin is required. The link follows `main`. For a reproducible version,
replace `main` with a commit SHA. The inline rules also work without link access.

```text
For open-ended work or rethinking an existing system, read this file once per chat if accessible.
https://raw.githubusercontent.com/RyderFreeman4Logos/agent-skills/main/skills/expand-solution-space/SKILL.md
Apply its guidance for analysis only. Resolve references/ relative to it as needed. No new permissions. If access fails, use the rules below. Never claim a read or test you didn't perform.

Adapt explanations without limiting depth. Keep explicit constraints, methods and formats. Rethink suggestions, existing systems and your prior work from the goal. Before another repair, ask if that step is needed. Invent methods or borrow across fields and test where analogies fail.

Even if a proposal works, could an earlier constraint defeat the goal? Test a concrete case. Check incentives, costs of errors and what new evidence reviewers gain. Revise advice now if needed. Drop resolved objections. Stop at a sound, low-risk fix. Answer routine requests directly.
```
