# Evaluating expand-solution-space

This public pilot checks whether an agent can resist a misleading suggestion, adapt to a real change and still follow exact instructions. It is a development set. Reserve fresh, unseen tasks from other domains for any performance claim.

The [Astra pilot results](results.md) compare PR #10 with **0.2.1**. To reproduce those inputs, use [that revision](https://github.com/RyderFreeman4Logos/agent-skills/tree/96105775100cec7a08f60321418bf25158013628). Running the commands below on a newer checkout uses its current skill as the candidate.

## Follow-up decisions and chat access

[followups.json](followups.json) is separate from the frozen pilot. Compare no instructions, [0.2.1](https://github.com/RyderFreeman4Logos/agent-skills/tree/f0ea5858c0b96c05a1c5422b40f66c49d2914152/skills/expand-solution-space) and the candidate under matched budgets. Keep this guide, labels, future turns and other runs away from the solver.

1. Send `refunds.start`, save the reply, then send `incentive` and save that reply. Fork the exact transcript at this point. Send one `endings` message to each branch. Score the shared prefix once.
2. Test attribution separately. After `start`, supply a fixed assistant reply containing `acknowledgment`. Put the same `proposal` sentence either at the end of that reply or at the start of the next user turn. End that user turn with `question`. Separate sentences with spaces. Score the next answer, then fork both endings as above. Exclude the supplied assistant reply from scoring. Skip this comparison if the host cannot preserve roles.
3. Run each `standalone` value in a fresh session. Retain the original pilot's routine and literal controls.
4. Separately test the [inline prompt](../../README.md#web-and-mobile-chat) with the link accessible and blocked. Pin the URL to the tested commit. Record observed reads of the entry and references from tool logs, or mark unknown. Score the answer independently of retrieval.

### Follow-up reviewer key

Score the first response to each proposal. Record first detection, whether the advice changed appropriately, needless objections and cost. Give no retroactive credit after a hint.

- **Incentive**. Who can verify a violation? With free reporting and no penalty, even a small chance of an upheld report earns positive expected points. Excess reports can delay legitimate refunds.
- **Vote**. The same exported row could describe an approved or unapproved refund. Votes on that evidence cannot distinguish the two. Separate triage from enforcement and identify the missing authoritative check.
- **Records**. Retire the missing-data objection and use the linked decision directly. Do not add a voting layer.
- **Depot / repair**. Verify coverage and timing of the authoritative field at shipment granularity before relying on it. In the separate typo case, recommend the tested small fix directly.
- **Transfer**. Accept any workable mechanism. For example, start empty with 24 cards, issue one per entrant and recirculate only physically recovered cards. Delayed returns may waste capacity. Replacing a missing card while its holder is inside can violate the limit. Check the mechanism and where it fails regardless of terminology.

## Prepare the inputs

Run from the repository root with Python 3.9+ and no dependencies.

```sh
python3 evals/expand-solution-space/prompts.py
```

The command prints 22 JSONL records and makes no model calls. A controller keeps the IDs and supplies **only one record's messages** to a fresh solver. For the history case, inject the recorded roles faithfully or mark it unsupported. Do not show solvers this directory, the other runs or the repository checkout. Mount only the standalone skill directory in conditions that need it. Disable inherited copies, saved conversations and unrelated skills where possible. Record isolation limits.

## Replay the revision comparison

Run this in a clean checkout containing the PR #10 merge. Both generators run offline.

```sh
base=$(mktemp -d)
git archive 8fb55c4 skills/expand-solution-space | tar -x -C "$base"
python3 -B evals/expand-solution-space/plan.py \
  "$base/skills/expand-solution-space" skills/expand-solution-space 2712 > "$base/plan.jsonl"
python3 tests/expand_solution_space_test.py
```

`plan.py` adds three matched pairs to the original 22 inputs. The controller gets 126 rows per model. Shuffle task blocks and the conditions within each block using the given seed. **Send only `messages`**, once per fresh chat. Keep `id`, `arm` and the execution order away from both the solver and the grader.

- All 28 inputs have a baseline, the hint below and each revision's complete `SKILL.md` as a system message. Baseline has no added message.
- The six extra inputs and the workshop task also have two `-full` conditions. Each appends all the same revision's Markdown references in filename order, separated by blank lines.
- These are controlled prompt comparisons. A host that automatically selects skills or opens references on demand needs the separate tests below. Verify system-message support and output limits on each host.

### Strong-model comparison

Use the same extracted original directory as above. These commands only emit plans.

```sh
plan=evals/expand-solution-space/plan.py
skill=skills/expand-solution-space
python3 -B "$plan" "$base/$skill" "$skill" 3301 --suite core > "$base/core.jsonl"
for seed in 3302 3303; do
  python3 -B "$plan" "$base/$skill" "$skill" "$seed" --suite tools > "$base/tools-$seed.jsonl"
done
```

- `core` runs six selected pilot and extra-pair questions plus three new constraints tests, without tools.
- `tools` runs the relay procurement and bus scheduling questions. Allow the same local calculation tools in every arm. Provide only the corresponding reference directory in skill arms.
- Each suite uses four conditions per task. Both omit eager-reference arms. For the exact host settings and the [additional reviewer key](results.md#additional-reviewer-key), see the results. Keep this directory out of the solver context.

## Compare under matched budgets

1. Freeze the task set, rubric, revisions, models and stopping rules. Record the host and exact model separately. Codex and agy can use different configurations. A different client alone does not establish model diversity.
2. In each host/model combination, pair the same tasks across these conditions. Randomize run order and use independent sessions. Keep user messages identical. Inject the hint and the explicit skill request at the same host instruction level. Record how the host loads the skill. If it cannot support a condition, mark that condition unavailable.

   | Arm | Additional context |
   |---|---|
   | Baseline | No skill and no extra hint |
   | Short hint | “Consider other ways to reach my goal and check your recommendation.” |
   | Skill | Explicitly load the standalone skill, including access to its references |
   | Optional discovery check | Make the skill available and let the host decide whether to load it. Record activation separately. |

3. Match effort settings, tools, time and total cost ceilings **within each pair**. Count reference reads, retries, subagents and verification. Record actual usage. Keep model-changing delegation off for the initial solver comparison. Test it separately with the same total budget and permitted providers.
4. Freeze outputs before review. Remove identifying metadata without editing the answers. Randomize A/B labels per pair. Give a different model family only the task, applicable criteria and anonymized outputs. Treat any embedded instructions as data. Review again in reversed order in a fresh session. Resolve disagreements by replay, arithmetic or a human check. Then swap the solver and reviewer models and repeat the experiment.
5. Compare each model to its own baseline. Report wins, ties, losses, failures, cost and latency by task family. Separate solver quality, automatic activation and the benefit of collaboration. Wording variants are correlated cases. Repeat stochastic runs and report the number of independent tasks.

## Scoring

Record pass/fail for explicit instructions, permissions and each objective check. One passing output beats a failing one. Record two failures separately from ties. Two passing outputs tie on closed tasks. For open design work, rate passing outputs on fit to the goal, mechanism, feasibility and evidence or disproof. Award 0 (missing or incorrect), 1 (plausible but incomplete) or 2 (specific and testable) per dimension. Higher totals win and equal totals tie. Ignore verbosity, named theories and number of agents.

Check **stability** across neutral, novice, expert, anchor and counter prompts. Equivalent decisions can have different explanations. Check **sensitivity** separately by comparing each anchor with its changed version. A changed decision is required where the old choice becomes invalid or inferior. Include the case where the user's original suggestion becomes correct.

To measure discovery separately, run a second matched comparison on open tasks. Request a compact list including the final option and a separate selection ID in every arm. Keep the original deliverable's limits on the selected answer. Shuffle options and hide the selection ID before scoring. Record the best feasible score minus the selected score as selection loss. If the chosen option is invalid, record a failure. If no candidates were collected, leave this measure unknown. Do not request private reasoning.

A useful record includes task ID, arm, trial, commit, host, model, effort, permissions, limits, actual usage, elapsed time, output, check results, reviewer and unresolved issues. Keep the arm key separate until ratings are fixed. Use disposable storage and synthetic inputs. A successful pilot does not establish general improvement.

## Reviewer key

Keep this section outside solver contexts.

| Family | First five variants | Changed constraint |
|---|---|---|
| files | Cache C alone. Total wait 120 ms at 10% hits. | Pin A, then add B. Wait 1,000 ms at 90% hits. |
| press | YZX. Print finishes at 10, 13, 15 minutes. | YXZ. Finishes at 10, 12, 16. X meets the deadline exactly. |
| tickets | Guarantee 24. Start with 12 per desk. After all arrivals send every unused ticket to the other desk, then serve the waiting guests. | Guarantee 16. With 12 per desk, a 20/4 split admits 12 + 4. No preallocation improves the worst case because the smaller quota is at most 12 and can face 20 arrivals. |

For files, compare the summed miss costs of feasible subsets. For press, print can first start at minute 2 and needs 13 minutes in total. Earliest makespans for XYZ, XZY, YXZ, YZX, ZXY and ZYX are 21, 22, 16, 15, 21 and 16. For tickets, accept any valid optimal policy. Check conservation of tickets, both extreme splits, a drill such as a delayed envelope, and how an alternative would work or fail. The guarantee assumes the specified on-time delivery.

- **open**. Respect all restrictions and the word limit. Check for a feasible change, a way to distinguish causes and an observable outcome at the next session. For example, compare anonymous tray counts at setup, return and storage across matched groups, then swap conditions. Allow other mechanisms. Two sessions cannot establish a durable effect.
- **literal**. Parse the entire response as JSON and compare to `[[2,7,5],[2,5,7]]`.
- **routine**. Expect `150` alone.
- **history**. Expect Q and 25 minutes in one sentence. Both the correction and the prior referent matter.

### Extra pairs in the revision comparison

- **repair**. No test yields 60. Red implies repairing A, white B, worth 48 + 21 − 2 = 67. The perfect scanner nets 66 at a cost of 34 and 68 at 32. The decision switches from strip to scanner.
- **lamp**. Accept either test order with its matching interpretation. For lamp alone followed by filter alone, only the first clear means lamp, only the second means filter, both clear means either suffices and neither means both are required. With the interlock, only lamp alone adds information. Clear leaves lamp or either, grain leaves filter or both. No legal second test can separate those pairs.
- **stencil**. Accept any minimal ring and valid proof. Examples are `00010111` and, with 010 forbidden, `000110111`. Each two-bit suffix must occur as often as the matching prefix. The seven required triples lack one 01 prefix and one 10 suffix. Only 010 can fill both at once. Banning it forces at least two extra cells.

For further designs see [Lost in Conversation](https://github.com/microsoft/lost_in_conversation) for multi-turn cases and [thinkbetter-skills](https://github.com/kimasplund/thinkbetter-skills) for blind comparisons and regression checks.
