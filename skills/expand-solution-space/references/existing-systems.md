# Rethink a working system

A working process makes the next patch easy to imagine. To decide whether that patch is worth making, follow a real case beyond the point where the system reports success.

## Find the decision behind the work

- Identify the person who uses the result. What changed for them last time? What do they still have to notice, decide or repeat? Mark where the evidence ends.
- Read the history of recurring repairs, manual workarounds, false alarms and delays. Separate work that was built from work that was deployed, trusted and used.
- Recover why an unusual step exists. It may protect against a failure that no longer appears in the logs. Trace each important constraint to its source, including who chose the input, timing, trigger and unit of work.
- Suppose the proposed fix worked perfectly tomorrow. Follow a real example through the next handoff. What would still limit the outcome?

## Look beyond another repair

| Option | Question that could change the decision |
|---|---|
| Stop or shrink | What would anyone miss if this stopped? Would handling just the exceptions suffice? |
| Ask or reuse | Does an authorized person, existing export, built-in feature or adjacent system already supply the fact? |
| Move the work | Can the source prevent the error or supply the answer before the decision is due? |
| Change the unit or trigger | Would a different unit, event or owner eliminate repeated inference or reconciliation? |
| Finish | Would enabling or explaining an existing capability solve the problem? |
| Keep or repair | What would a replacement lose, including hard-won exceptions, reliability and the ability to roll back? |

When the same symptom recurs, check whether the cause also recurs. For open-ended input, consider passing through an authoritative value, checking a well-defined subset or referring ambiguous cases for a decision. Verify coverage, timing and exceptions before recommending removal. A temporary repair may still be needed to restore service.

## Make the comparison concrete

Measure time, missed deadlines, cost, errors and maintenance where the result is used. Exclude sunk costs. Include migration, reversibility and harms to others. A synthetic example can disprove a guarantee. Estimate frequency from real cases where available, and consider severity separately.

Run the cheapest decisive check on an authorized artifact or disposable copy. If use or frequency is unknown, say which observation would favor each option. Recommend the change most worth doing, even if it is just completing existing work. When the current plan is sound, say so and keep the checks proportional.

## Example — missing parcel weights

A warehouse wants an earlier report of parcels missing weights. Trace one delayed parcel. If the printer already received a measured weight that the import discarded, carry the value through and report only unresolved cases. Check an order split into two parcels. Copying the order total onto each label would empty the report while charging for the same weight twice. If the scale first captures weight after the deadline, recovering that field alone cannot prevent the delay.
