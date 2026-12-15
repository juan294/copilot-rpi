---
name: rpi-status
description: "Report concise project orientation and read-only Copilot RPI installation diagnostics, including instruction size, model evidence, drift and hook state."
---

# Report project status

Report project orientation and installation health, then stop. This workflow never repairs files, changes settings, enables schedules or publishes work.

## Project overlay

Open `.rpi/project/rpi-status.md` directly by that path (a file search or glob can skip the hidden `.rpi` directory). If it exists, read it completely before you start, together with the controlling instructions. It adds this project's procedure and checks and can make this workflow stricter. It cannot grant push, tag, merge, deployment or publication authority. It cannot relax a gate: a rule that blocks or permits a release, publication, merge, deployment or phase acceptance, or a safety or authorization rule. It can change other procedure detail only under a `## Declared overrides` heading that quotes the stock rule, gives the reason and names the owner decision. Name the overlay you read, and any declared override you applied, in the handoff.

## Resume from current evidence

Inspect only the requested checkouts, defaulting to this one. Read the controlling instructions, current handoff, notes and active inline or linked phase. Use read-only Git operations to verify the actual path, branch or detached state, base, tip, recent commits and staged, unstaged and untracked changes. Preserve unrelated work. If the plan is missing, check the integration checkout and report any mismatch.

For each objective give the worktree, branch and tip, pending changes, owner, approval boundary, last matching check and next available step. Label unknown ownership. After a restart or compaction compare tested inputs, environment and candidate with current state. Mark stale or incomplete proof and name the check to repeat. Reuse a complete matching receipt. Where tasks overlap identify the overlap and the integration owner. Never start a worker, merge or rerun a gate here.

For existing CI distinguish missing, unavailable, pending and completed checks on the exact branch and SHA. Never infer production from a branch name or trigger a job.

## Diagnose the installation

Run the read-only `diagnose` operation:

```bash
python3 "$engine_dir/rpi-distribution.py" diagnose --target "$project_dir"
```

The project holds the ownership manifest and baselines under `.rpi/copilot/`, not the engine. Set `engine_dir` to the rendered package's `.rpi/copilot/runtime/` or to a verified blueprint checkout's `templates/scripts/`. If neither exists, report that diagnostics are unavailable and name the missing path. The command prints JSON and exits 0. Problems are data in the report.

Report these as separate facts:

- Expected versus present skill, agent, prompt and instruction paths, with duplicate names, missing resources, edited files and drift.
- The AGENTS.md chain and the size of managed root text. Identify client instruction limits as configured or unverified.
- The client, version and profile, and which skills that client actually lists. A file on disk does not prove that the client loaded it.
- Requested model versus the observed session model when evidence exists. Missing metadata leaves the model unknown.
- Hooks configured, trusted and observed to run. A configured hook is not enforcement. Missing telemetry is unobserved, never zero violations.
- Git state, documented topology, missing verification prerequisites and the candidate bound to any earlier result.

`project_overlays` has one item per `.rpi/project/*.md` file and never prints its text. An empty list is normal.

| Status | Report |
| --- | --- |
| `present` | The header matches. Report any `reason`, for example a malformed override. |
| `stale` | The procedure or authority changed after the review. Review the overlay, then use `header_line`. |
| `review` | An old header, edited copy or incomplete record needs a person to compare it. |
| `unavailable` | The installed workflow is missing. Run `rpi-update`. |
| `inert` | The installed workflow has no overlay section, so the overlay has no effect. Give the `fix`. |
| `invalid` | Give the `reason` and the `fix`. |

Present the orientation, limitations and concrete next steps. Never read credentials or print private instructions, full settings or raw events.
