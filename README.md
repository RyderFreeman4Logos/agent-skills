# agent-skills

Public copies of agent skills.

| Directory | License | What it is |
|---|---|---|
| [`wd/`](wd/) | Apache-2.0 | Existing WD copy; prefer the portable `skills/wd/` version below. |
| [`skills/wd/`](skills/wd/) | Apache-2.0 | Supervise long tasks with dynamic, evidence-bearing check-ins using `skillcfg`. |
| [`skills/skillcfg/`](skills/skillcfg/) | Apache-2.0 | Read and validate skill configuration with the `skillcfg` CLI. |
| [`skills/expand-solution-space/`](skills/expand-solution-space/) | Apache-2.0 | Explore and verify alternatives when a proposed solution or metric may hide a better approach. [Evaluation kit](evals/expand-solution-space/) |
| [`skills/elicit-credence/`](skills/elicit-credence/) | Apache-2.0 | Elicit binary forecasts with the two-ship experiment. Includes an offline slider and a Python CLI for repeated and mirrored model trials. |
| [`dumbpipe/`](dumbpipe/) | See notice below | Install, configure, and troubleshoot [dumbpipe](https://github.com/n0-computer/dumbpipe) encrypted forwarding. |

The repository, including `wd/`, is Apache License 2.0. Copyright (c) 2026 obj. See [NOTICE](NOTICE).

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
mkdir -p "$HOME/.hermes/skills/devops/dumbpipe"
cp -a dumbpipe/. "$HOME/.hermes/skills/devops/dumbpipe/"
```

The installed skill name is `dumbpipe`, not `dumupipe`. Load `wd`, `skillcfg`, `expand-solution-space`, `elicit-credence`, or `dumbpipe` from the agent that consumes these files. Do not commit tickets, `IROH_SECRET` values, or host-specific unit files into this repository.
