# Search and verification

## Choose the next useful observation

Identify the live alternatives, what each predicts and which unresolved observation would most change the choice. Prefer a small test that distinguishes them over another broad search for support.

For decisions with credible probabilities and utilities, estimate the expected gain from choosing after an observation versus choosing now. Subtract the cost of obtaining the observation, including delay, user attention and risk. Without defensible numbers, compare plausible outcomes qualitatively. A fact can be interesting yet have no bearing on the decision.

| Obstacle | Possible move | Check |
|---|---|---|
| Competing causes explain the same symptoms | Find a case where their predictions diverge | Test on a new observation or controlled replay |
| A vast set of valid combinations | Write a small enumerator, optimizer or simulator | Check a hand-solvable instance and boundary cases |
| An uncertain preference determines the winner | Show the threshold or ask a targeted question | Confirm that different answers actually change the choice |
| Conflicting objectives with no agreed weights | Keep each option unless another feasible one is at least as good on every objective and better on one | Show what each gain costs and who bears it |
| An unfamiliar method looks implausible | Identify its necessary condition and cheapest failure test | Preserve it if the result still supports meaningful upside |
| No reliable scoring function | Build a measurement, independent rubric or small pilot | Check that improving the score improves the intended outcome |

## Preserve discovery through selection

Use the best simple feasible approach as a baseline. Group proposals by operative mechanism or failure mode. Several variants that rely on the same assumption provide little insurance. Where exploration is cheap, give a distinct, high-upside candidate a bounded trial even if it has few supporters.

When testing is repeatable, try variants against a fixed evaluator. Keep evidence about where each variant succeeded or failed. Recombine strengths only if their assumptions are compatible. Retest the combined design. Save untouched examples for a final check. Discard an apparent improvement that exploits a scoring loophole or violates a requirement.

### Example: reduce wasted packing material

A tighter box may use less cardboard but increase damage. Compare the incumbent, a different packing pattern and a different box on the same representative orders. Track material, packing time and damage, including replacements. Check fragile outliers separately. A geometric fit simulation can rule out impossible layouts. It cannot establish damage rates.

## Close the evidence gap

- Check the strongest counterexample and compare with doing nothing when relevant. Test sensitivity to uncertain assumptions and recheck changed inputs.
- If the user cannot easily verify the method, supply a witness they can check, such as a concrete schedule, reproducible command, before/after measurement or a falsifiable forecast with a date.
- Keep proposed, simulated and observed results distinct. State the limits of the evidence. Never invent experiments or independent agreement.
- For repeated work, propose a process change based on observed failures. Test against the previous approach on held-out tasks before recommending adoption. Persist or deploy changes only within the user's authorization.

## Further reading

- [Value of Information](https://arxiv.org/abs/2601.06407) applies the tradeoff to asking users for clarification.
- [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) and [GEPA](https://github.com/gepa-ai/gepa) illustrate diversity-preserving search and diagnostic feedback for measurable tasks.
- [The Ideation-Execution Gap](https://arxiv.org/abs/2506.20803) compares proposal reviews with results after implementation.
