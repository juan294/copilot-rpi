# Copilot catalog crosswalk to cc-rpi 3.0.1

The [machine-readable crosswalk](upstream-catalog-crosswalk.json) accounts for all 40 Copilot error IDs, 55 Copilot rule IDs, 63 active upstream errors, and 90 active upstream rules. The upstream source is cc-rpi commit `e0d2fe86e491e128d0141a611a86f627f00dd754`, the 3.0.1 candidate. Copilot IDs and cc-rpi IDs are independent; an equal meaning does not renumber Copilot's catalog.

Each local row records its title, upstream meaning match, disposition, and reason. Each upstream row records the reverse link. `adopted` means the meaning is already present; `adapted` means Copilot wording or authority changed; `deferred` means no equivalent observed Copilot catalog item has yet earned a new permanent ID. Deferred upstream items remain visible for future review, including tool, platform, and domain cases. They are not silently discarded or declared fixed. The retired cc-rpi rule IDs 45, 53, 67, 69 and 80 and error ID 41 are recorded separately and never reused here.

## Copilot decisions in this phase

- No Copilot error or rule ID is retired. The retirement ledger therefore remains empty for this version. Model improvement by itself is never evidence that a failure mode is fixed.
- Legacy Local prompt and chatmode cases retain their IDs through the optional compatibility profile. Native discovery and retirement need P2/P5 evidence.
- Rule 46 now inherits the interactive owner-selected model and effort. Scheduled jobs may record an owner-selected model; installation does not start inference.
- Rules 5, 9, 16, 29, 30, 33, 34, 45, and 53 use the local integration and remote authority contract. An authorized push is checked at its exact commit. A failed run is diagnosed locally; another remote action needs its own authorization.
- Rule 37 requires a disposition for every confirmed finding. A false positive needs evidence, and a strategic issue needs owner review. A recommendation remains a hypothesis under rule 55 and error 40.

## Future intake

A new upstream item requires a reviewed source identity and an explicit applicability decision. Add a new Copilot ID only for a distinct failure or rule that the product needs. Preserve existing IDs and add a versioned retirement ledger entry only after checking inbound references. The JSON crosswalk is the machine input for the upstream lock; the authored catalog files remain the local source of truth.

## Intake history

The lock pins one reviewed cc-rpi commit. Each intake has a decision file, and Git keeps the earlier crosswalk.

| Date | cc-rpi source | Decisions |
| --- | --- | --- |
| 2026-11-14 | `5920376`, reference files only | [Deferred behavior](decisions/2026-11-14-upstream-security-reference-intake.json) |
| 2026-11-15 | `cec458a`, 2.2.0 | [Component decisions](decisions/2026-11-15-cc-rpi-2.2-sync-intake.json). The catalog did not change. |
| 2026-12-15 | `e0d2fe8`, 3.0.1 candidate | [Component, catalog and link decisions](decisions/2026-12-15-cc-rpi-3.0.1-sync-intake.json) |

In the 3.0.1 intake cc-rpi merged rules 45 and 53 and error 41 into other entries. Copilot rule 28 now links to cc-rpi rule 55. Copilot rules 34 and 43 have new titles, because the old wording gave unsafe or incomplete advice. Every Copilot ID keeps its number.
