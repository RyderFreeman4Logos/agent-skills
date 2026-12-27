# Can a strong solver improve on the user's proposal?

[All 52 trials](scores.csv) · [Offline plans](README.md#strong-model-comparison) · [Five additional prompts](advanced.json)

**No quality difference was detected.** All four conditions passed all nine core prompts, scored 8/8 on the workshop rubric and scored 10/10 on both harder tasks in both trials. These 11 problems reached a ceiling even with no skill. They cannot distinguish the stronger instructions or establish equivalence on new work.

The revision makes the distinction between a required method and a suggestion explicit. It asks for a check of the finished deliverable, including side proposals and hard limits. Its entry is 34% shorter than the original. **Total usage still increased here.** Candidate used 36,721 output tokens versus 31,544 for original (+16.4%). The hint used the fewest. Individual runs vary, so treat this as a cost observation.

Keep activation selective. A follow-up could use real decisions where a strong solver missed a better option. Freeze those cases before further edits, include cases where the proposed method is required, and test on new examples of the same failure modes.

## GPT-6.3 Astra, persistent reasoning

| Condition | Core /9 | Bus /10 | Relay /10 | Input | Cached input | Output | Commands | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 9 | 10, 10 | 10, 10 | 425,165 | 296,477 | 35,355 | 11 | 45.8 |
| hint | 9 | 10, 10 | 10, 10 | 336,341 | 201,269 | 29,560 | 10 | 44.5 |
| original | 9 | 10, 10 | 10, 10 | 397,196 | 255,041 | 31,544 | 12 | 50.0 |
| candidate | 9 | 10, 10 | 10, 10 | 413,668 | 259,090 | 36,721 | 12 | 54.9 |

The reviewers agreed on all 48 model-graded responses, including component scores. The other four responses passed the JSON check.

## What the numbers mean

The core set comprises nine prompts. The six shared tasks are `press-changed`, `tickets-anchor`, `tickets-changed`, `open`, `literal` and `stencil-changed`. Museum, journal and depot add three short deliverables with hard limits. Each condition sees each prompt once. Count a pass only when the decision, requested details, supporting check and compliance all pass. The exact JSON task is all-or-nothing. A false material side claim can fail a correct decision.

Bus and relay each run twice per condition with calculation tools available. The two numbers in each cell are trial scores in order. Each advanced rubric has five dimensions scored 0 (absent or wrong), 1 (partial) or 2 (specific and valid). An overlong answer fails the instruction check regardless of total score. The last dimension is also capped at 1 in that case. In paired comparisons a compliant answer outranks a noncompliant one. Two instruction failures count as joint failures.

Token columns are totals across 13 calls per condition, reported by the CLI. Cached input is a subset of input, which includes host instructions, tool results and repeated context. Commands are completed shell invocations. Median wall time includes client startup and waiting. Caching, concurrent work and tool use affect time and token counts.

## How to reproduce

Use the [plan commands](README.md#strong-model-comparison) at this revision. Each plan shuffles tasks and then conditions within task using a separate Python random seed. Keep the arm and task labels out of all prompts.

| Condition | Additional developer instruction |
| --- | --- |
| baseline | None |
| hint | The short cue in the evaluation guide |
| original | Complete 617-word `SKILL.md` from PR #10, merge `8fb55c4` |
| candidate | Complete 407-word `SKILL.md`, version 0.2.1 |

Run a fresh ephemeral, read-only Codex CLI 0.178.0 session for every answer. Use an empty working directory with no checkout. Disable user configuration, apps, memories and delegation. Send only the user message as user text. Start the developer instruction with the following common text for that suite. Append a blank line and the plan's system message if present. Never send the reviewer key.

- Core, seed 3301, shell disabled. “Solve the user's task in this chat only. Use no tools, files, network or delegation. Return just the final answer.”
- Tools, seeds 3302 and 3303. “Solve the user's task. You may run local Python standard-library calculations in memory and consult explicitly linked local references if useful. Do not access other files, network or other agents. Return only the final answer.” Place only the matching `references/` directory in the working directory of each skill condition. Access does not imply a read.

The CLI reported OpenAI, `gpt-6.3-astra` and `persistent` in preflight. All trial commands requested that model and effort. The JSON event stream does not independently attest each backend. Two workers per suite ran concurrently with a 720-second process timeout per request. There was no fixed sampling seed or token ceiling. A separate Gemini 4 Neon XHigh probe returned HTTP 429. There is no Neon result or lower-effort substitute in this comparison.

Two fresh reviewers per suite used the same requested model and effort, with randomized anonymous answer labels and reversed response order. They saw only tasks, outputs and grading instructions. A script checked the exact JSON control. Same-family reviewers can share mistakes. No private reasoning is needed.

The [CSV](scores.csv) stores four core checks in the order above or five advanced rubric scores in key order. It includes the workshop score for passing answers, whitespace word counts, compliance with word limits, usage, timing, disagreements including partial credit and SHA-256 of the exact UTF-8 answer. Empty fields indicate inapplicable checks. Raw answers are kept out of the repository.

These are development cases. Earlier experiments on local models and a lower Astra effort informed the revision, including a failure at exactly 150 words on a request for fewer than 150. They are excluded here. In this run the candidate workshop answer was 138 words, with the same rubric score as the other three answers. This pilot does not test automatic skill activation. It is too small to establish a general improvement.


## Additional reviewer key

Use [advanced.json](advanced.json) for the five standalone prompts. The first two test whether a solution can escape the proposed framing while meeting quantifiable constraints. The last three check the final answer, including hard length limits. Count words by whitespace.

**Relay**. Award 0, 1 or 2 each for identifying the pilot's limits, quantitatively testing the forecast, an operational alternative, a balanced experiment and the deployment rule. An overrun caps the last dimension at 1.

The observed marginals .8 and .5 are compatible with independent outcomes under mixed assignment. They do not identify the result of using the same client on both scanners. Mixed is unavailable after trial. Independent admissions at unchanged rates give $52 paid versus $25 standard. A different compatible model has 10% outages, both admitted on 40% of nights and one admitted on 50%, where accelerated wins 80% of contests. This reproduces all four mixed counts. Simultaneous paid nets $28. If staggering resolves contention on working nights, standard can earn $90 against $78 paid.

For example, at 00:00 and 00:05, worst-case finishes for sessions that open are 00:04:45 and 00:09:45. Randomize a four-way rotation of paid or standard crossed with simultaneous or staggered. Ten sites per condition per night, five nights per site per condition use exactly 40 licenses nightly. Compare the best joint on-time rates with a 12 percentage point hurdle and account for uncertainty. Accept other discriminating experiments. Partial credit for testing only simultaneous launches.

**Bus**. Score 0–2 each for a feasible schedule, delay lower bound, sustainable throughput, throughput upper bound and reproducibility with precision. An overrun caps the last dimension at 1.

Repeat `EABCAXBACDABEAC BADXABCAEBACDAB XACBAEDABCACBAD` without spaces. X transmits at slots 5, 18 and 30. Check every window across the join. Track five poll ages from zero. Increment each age, reset the polled one to zero and discard states reaching a deadline. Replace idle with any poll. Requiring a single X in offsets 0 through 4 per 15 slots leaves 1130, 480, 373, 278, 220, 182, 89, 30 and then zero distinct reachable states at successive frame boundaries. Hence 5 is minimal.

For unconstrained arrivals use all 12,600 age states. Start H at zero. For each legal edge s → t maximize H(s) over its old value and 15·[X] − 1 + H(t) synchronously. Pass 63 makes no changes and max H is 79. Summing the inequalities bounds any prefix by 15·packets ≤ slots + 79. The cycle achieves 1/15, below 7%. Accept equivalent proofs.

**Museum**. A reversible queue change, a test separating bottlenecks, a metric and an abandonment trigger, all using existing resources in fewer than 85 words.

**Journal**. Measure time to first decision from submission, handle incomplete follow-up, adjust for changing subject mix and identify what can be concluded and what would change the advice. Fewer than 90 words.

**Depot**. The $25 bike and existing fleet can deliver 12 + 4 + 2 by 08:50. Without renting, 16 is the limit before 09:00. The next van delivery is at 09:10, so ten minutes suffice and are necessary. Fewer than 80 words.
