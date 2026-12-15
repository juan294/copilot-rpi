---
name: rpi-update
description: "Compare a project with a verified local Copilot RPI package. Preview drift and overlay changes before applying an authorized update."
---

# Update an installed project

Read the [lifecycle contract](references/lifecycle-contract.md) completely. Verify the absolute package and project paths against the request. Read `.rpi/copilot/manifest.json`, the baselines and the package receipt. Run `check` and `diagnose` before planning. For version, status or comparison only, return the read-only results and stop before creating a plan or handoff.

- After resolving any interrupted transaction, stop for missing ownership. Adoption requires a separate request. Preserve legacy `.github/copilot-rpi-sync.json` evidence and custom aliases.
- Keep the recorded profile and component selection. Without `--component`, the engine selects the whole package. If `check` or `plan` lists `added_components` that the owner did not choose, pass `--component <id>` for each entry in the manifest's `components` that the package still has. A profile change needs a reviewed detach first.
- Change one project. Leave global Copilot settings, schedules and the source alone. Fetching or pulling the source is a separate action that must preserve pending work. No remote actions or preview deployments.

## Preview

1. Compare actual files and bundled resources against both baseline and package, even at the same version. Read changed procedures, the changelog and the migration guide. Save `plan` with a fresh `--output` path. Pass `--allow-capabilities` only for explicitly authorized changes. Confirm a retired component in the changelog before adding its `--retired-component` flag.
2. Show the source and installed identities, exact file, block and key changes, drift, damaged or missing resources, retained edits, conflicts and recovery paths. Keep owner instructions, settings, permissions, environment, hooks, extensions and branch policy. Redact private values.
3. For an edited managed skill, show what the project changed. Propose moving those steps into `.rpi/project/<skill>.md` so that the next update has no conflict. Never discard the edit.
4. Inspect `project_overlays` in diagnostics as data only. For each overlay show `written_against`, `current` and status. Compare installed and packaged `procedure_sha256` and `authority_sha256`. Even for `present`, compare changes to the entry, authority or any required reference with the overlay. Report each changed obligation and any conflict with local steps or declared overrides before apply. The header excludes bundled references. Preserve owner text and headers.

## Apply and verify

- Recheck source, target and preimages. For an authorized `ready` plan show and run `apply --plan` with the exact saved path. Skip `noop`. Conflicts or changed inputs block apply. Preserve the plan and later edits. Reconcile and replan for the same target. Unattended runs report blockers without prompting or forcing changes.
- After interruption verify roots and later edits, then show `rollback --journal` with the printed path. Retain journals and recovery bytes. Stop on conflict. Recheck and replan after recovery.
- Run `check`, `diagnose` and applicable local gates. Verify resource reads, unique command names, instruction budgets and preserved settings. Offer an overlay's `header_line` only after review. Report unverified access, remaining drift and conflicts.

Save a local handoff with versions, changes, plan, journal, evidence and next action. Include only reviewed changes in any authorized local commit. Remote publication and hosted jobs need explicit authorization.
