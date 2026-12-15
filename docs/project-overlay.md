# Project overlays

A project overlay adds one project's steps and checks to one workflow skill. The project owns the file, so a Copilot RPI update never conflicts with it. Keep local procedure here instead of editing a managed skill.

An overlay cannot grant permission, and nothing proves that an agent read it.

## Location and ownership

Track one file per workflow in `.rpi/project/`, for example `.rpi/project/rpi-release.md`. The same file serves the `cli`, `agent-host` and `vscode-local` profiles. Plan, apply, check, detach and rollback never read, write or delete anything in that directory, and no package destination can name it.

The 16 workflow skills read an overlay: `rpi-assess`, `rpi-brainstorm`, `rpi-describe-pr`, `rpi-explore-release`, `rpi-fix-ci`, `rpi-implement`, `rpi-plan`, `rpi-pre-launch`, `rpi-release`, `rpi-remediate`, `rpi-research`, `rpi-status`, `rpi-tool-design`, `rpi-triage`, `rpi-update-docs` and `rpi-validate`. Each one opens the file by its exact path because a file search can skip the hidden `.rpi` directory. The four lifecycle skills, `rpi-debug` and `rpi-quality-review` read no overlay.

## Write an overlay

1. Put the procedure in the named file. It can be as short as this example.

   ```markdown
   # Project overlay for rpi-release

   ## Procedure

   Compare the local version badge with the release notes before preparing a candidate.
   ```

2. Run `diagnose`. The file is `invalid` until it has a header.
3. Review the installed skill, then insert the printed `header_line` as the first line.

An exception to a procedural detail goes under `## Declared overrides`. Write each one as five consecutive lines in this order:

```text
- Stock rule: "<exact quoted sentence from the stock skill>"
  Override: <what the project does instead>
  Reason: <why>
  Source: <commit or document that held the text>
  Owner decision: <YYYY-MM-DD, where recorded>
```

Leave the section out when there are no exceptions. A choice that the stock skill already permits, such as whether the release profile selects Wave B, belongs in `## Procedure`.

## Diagnose

```bash
python3 "$package_dir/.rpi/copilot/runtime/rpi-distribution.py" diagnose \
  --target "$project_dir"
```

The command is read-only, prints JSON and always exits 0. Problems are data in the report. It never prints overlay text. `installation` reports the manifest, profile, version and drift. `project_overlays` has one item per `.rpi/project/*.md` file, and an empty list is normal. The first status that applies is reported:

| Status | Meaning and recovery |
| --- | --- |
| `invalid` | The path, name, type, encoding, size or first line is wrong. Follow `fix`. File names are lowercase, files are UTF-8 and at most 64 KiB, and links are not followed. |
| `unavailable` | The installed copy for the profile is missing. Run `rpi-update`. |
| `inert` | The installed copy has no overlay section, so the agent ignores the file. Follow the printed fix: run `rpi-update`, or first restore the original when the copy was edited. |
| `review` | A person must compare the overlay with the skill: the installed copy was edited, the installation has no skill hashes or ownership record, the header is an old short one, or an override record is incomplete. |
| `stale` | The stock procedure or authority changed after the review. Review the overlay, then use `header_line`. |
| `present` | The header matches the installed skill. |

`overrides` counts complete records. `override_format` is `absent`, `recognized`, `mixed` or `unknown`. Read a `mixed` or `unknown` section yourself: zero complete records does not prove that the file has no exceptions. Fenced examples do not count.

## What the header covers

`written-against` is `v2-` and a SHA-256 over the skill name, the procedure and the authority rules. The procedure is the authored `SKILL.md` with its metadata. The authority rules are the path, read and gate text of the overlay section. The value is the same in all profiles.

The header does not cover bundled references. During an update, compare each changed reference with the local steps of every workflow that uses it, even when the status is `present`. For example, a new owner approval requirement in `references/handoff.md` can change what `rpi-implement` must record while its header stays the same.

Versions 2.1 and 2.2 used the first 12 characters of the authored skill hash. That header stays valid for a 2.1 or 2.2 installation. After the update to 3.0.0 each overlay needs one review. See the [3.0 migration guide](migrations/v3.md).

## What an overlay can and cannot do

An overlay can add checks and make the procedure stricter. It cannot authorize a push, tag, merge, deployment or publication. It cannot relax a gate: release, merge, verification, phase acceptance, safety, data, cleanup or authorization requirements.

A source commit shows where text came from. It is not an owner decision. Check the recorded decision before you accept an override.

`diagnose` checks structure only. Push protection stays with the optional receipt gate and hook in [native policy](native-policy.md). Review overlays like any other change to the project's procedure.
