# Lifecycle contract

This contract covers install, update, check, diagnose, detach and recovery for one explicit project. Invoking a lifecycle skill grants no permission for another project, a Copilot user profile, hosted jobs, paid inference or a remote service.

## Ownership

`.rpi/copilot/manifest.json` records each owned file, block and settings key. `.rpi/copilot/baselines/` holds the exact bytes that were installed. Plans and recovery journals stay in `.rpi/local/copilot/`.

- A filename, heading, old sync timestamp or `.github/copilot-rpi-sync.json` is a hint. Only a manifest entry or an exact match with a verified historical revision proves ownership.
- Unknown and edited content stays. An upstream change updates an unchanged owned item. A local edit stays local. Overlapping edits are a conflict until a person resolves them.
- `.rpi/project/` belongs to the project. No lifecycle command reads or changes it, except that `diagnose` reports header status.
- A cc-rpi installation in the same project has its own `.rpi/manifest.json`. Do not read it as Copilot ownership and do not replace it.

## Commands

Resolve `package_dir`, `project_dir` and a fresh `plan_file` to verified absolute paths. The package is a rendered profile of the blueprint. The engine needs Python 3.11+ and no packages.

```bash
engine="$package_dir/.rpi/copilot/runtime/rpi-distribution.py"
python3 "$engine" check --package "$package_dir" --target "$project_dir" --profile "$profile"
python3 "$engine" diagnose --target "$project_dir"
python3 "$engine" plan --action update --package "$package_dir" --target "$project_dir" --profile "$profile" --output "$plan_file"
python3 "$engine" apply --plan "$plan_file"
python3 "$engine" detach --package "$package_dir" --target "$project_dir" --profile "$profile" --output "$plan_file"
python3 "$engine" rollback --journal "$journal_file"
```

`profile` is `cli`, `agent-host` or `vscode-local`. For an existing installation use the profile in its manifest. Use `plan --action install` for a first installation. `plan` and `detach` write only the plan file. `apply` runs both kinds of plan. `check` and `diagnose` change nothing.

| Status | Meaning |
| --- | --- |
| `healthy` | `check` found no difference from the package. |
| `noop` | The plan changes nothing. Skip `apply`. |
| `ready` | The plan can be applied after review and authorization. |
| `action-needed` | `check` found a difference. Run the printed command. |
| `conflict` | Nothing can be applied. Resolve each named item, then run the printed command. |

## Plan and apply

Show the source version, components, each changed path, retained items, conflicts and the recovery location. Apply the exact reviewed plan. If the source, target or a relevant file changed after planning, the engine refuses the plan. Create a new one.

When a newer package retires a recorded component, `plan`, `detach` and `check` stop and name it. Confirm the retirement in the package changelog, then run the printed command with `--retired-component <id>`. Unchanged files are removed and edited files stay.

Conflicting input never needs manual deletion of unknown files. Keep the owner's bytes, resolve the named file and plan again.

Without `--component`, `plan` and `check` select the whole package. `added_components` lists what that adds to the recorded selection. To keep a partial installation, pass `--component <id>` once for each entry in the manifest's `components`. The engine names an entry that the package no longer has and prints a command that reviews its retirement.

## Recovery

An interrupted apply leaves a journal with the original bytes and prints its path. `plan`, `apply`, `detach` and `check` stop until it is resolved. Run `rollback` with that path. It refuses to overwrite a newer edit. After recovery create a fresh plan.

## Verify

Run `check` after apply. Confirm unique command names, the resource files that each skill names, instruction size, preserved settings and the project's normal local check. A file on disk does not prove that Copilot CLI or VS Code loaded it. Report the client version, the evidence, each conflict and each check that did not run.
