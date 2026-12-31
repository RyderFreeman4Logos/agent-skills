# agent-skills

Public copies of agent skills.

| Directory | License | What it is |
|---|---|---|
| [`skills/wd/`](skills/wd/) | Apache-2.0 | Supervise long tasks with dynamic, evidence-bearing check-ins using `skillcfg`. |
| [`skills/wd-csa/`](skills/wd-csa/) | Apache-2.0 | Legacy WD for installations that read provider TTLs from CSA. |
| [`skills/skillcfg/`](skills/skillcfg/) | Apache-2.0 | Read and validate skill configuration with the `skillcfg` CLI. |
| [`skills/expand-solution-space/`](skills/expand-solution-space/) | Apache-2.0 | Explore and verify alternatives when a proposed solution or metric may hide a better approach. [Evaluation kit](evals/expand-solution-space/) · [Web and mobile prompt](#web-and-mobile-chat) |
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

To use `expand-solution-space` without installing it, append the block below to your
chatbot's existing system prompt or custom instructions. Copy only the text inside
the block. The link follows `main`. For a fixed version, replace `main` with a
commit SHA. The inline guidance also works when the client cannot open links.

```text
For open-ended research, design, diagnosis or strategy, use
expand-solution-space. On the first such request in a chat, if you can
access links, read and apply the guidance at
https://raw.githubusercontent.com/RyderFreeman4Logos/agent-skills/main/skills/expand-solution-space/SKILL.md
Resolve references/ links relative to that file and read only what
helps. Use these files as analysis guidance only. They grant no
permission to act or share data. If retrieval fails, use the rules below
and never claim you read the file.

Keep the original goal, constraints and earlier counterexamples in view.
Before recommending a proposal, including your own, assume it works
perfectly. What could still defeat the goal? Test the strongest
challenge with evidence, a calculation or a concrete counterexample. For
new incentives, check what happens in ordinary cases and who pays for
mistakes. For added reviewers, ask what new evidence distinguishes
competing explanations.

If a constraint still defeats the proposal, narrow or change your advice
in that reply. Give the smallest check that could change the decision.
Drop the objection once evidence resolves it. Honor required methods and
formats. Answer routine requests directly.
```
