---
name: rpi-detach
description: "Remove unchanged managed components from a specified project. Explain every retention and preserve project knowledge and recovery."
---

# Detach a project

Read the [lifecycle contract](references/lifecycle-contract.md) completely. Verify the requested project, recorded profile and rendered package. For a status or version question run read-only `check` and `diagnose`, report the comparison and stop before planning.

## Inventory before removal

1. Run read-only `check` first. Recover interrupted work through the contract and check again. Inspect `.rpi/copilot/manifest.json`, baselines, registrations and legacy evidence. If ownership is absent, preserve all files and stop. Never infer ownership from a name, heading or version.
2. Run `detach` with a fresh `--output` path. Preview the actual diff, recovery location and every retained item with its path, block or key and reason. If a retained skill depends on a resource marked for removal, show both paths and resolve the dependency with the owner before applying.
3. Remove only proven unchanged owned files, blocks and individual settings entries. Keep owner settings files, permissions, environment, custom instructions, skills, aliases, overlays and edits. Preserve AGENTS.md content outside managed text.
4. Keep research, plans, decisions, handoffs, reports and logs. Keep a cc-rpi installation in the same project. Schedules need separate authority. Never delete whole trees.

## Deactivate optional controls

Detach does not own the pre-tool hook, the pre-push gate or their runtime copies. When `.rpi/copilot/runtime/rpi-hook.install.json` or `.rpi/copilot/runtime/rpi-prepush.install.json` records an activation, show and run the matching command from the package runtime before apply:

```bash
python3 "$package_dir/.rpi/copilot/runtime/rpi-hook.py" install --target "$project_dir" --profile "$recorded_profile" --deactivate
python3 "$package_dir/.rpi/copilot/runtime/rpi-prepush.py" install --target "$project_dir" --deactivate
```

Each command removes only unchanged recorded files. Report any file it preserves.

## Apply and confirm

Recheck roots and hashes. Use `apply --plan` only for the exact authorized `ready` plan. Preserve conflicts and later edits. After interruption follow the contract's journal recovery before replanning. Keep the recovery receipts and the required baseline bytes outside the removed tree until verification and any recovery finish.

Verify remaining content, settings, command registrations and the project's normal local check. Confirm that a second detach plan needs no further removal. Report each removed or retained item, reason, conflicts, verification, plan, journal and any reviewed local commit. Never claim completion with unresolved conflicts. Do not start `rpi-adopt` unless the owner asks. Keep work local.
