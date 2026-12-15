# Guide to Copilot RPI

Copilot RPI gives a project a repeatable Research, Plan, Implement and Validate workflow. Research documents what exists. Planning defines phases that can be tested. Implementation changes one accepted phase at a time. Validation checks the result against the request and the plan.

## Why the phases matter

A wrong research claim can become a wrong plan and then many lines of code. Review the research and the plan closely, because they carry decisions into later work. Keep them in versioned `docs/research/` and `docs/plans/`.

```text
Research: What exists? -> Plan: What changes? -> Implement: Make the change
         -> Validate: Did the requested behavior and the checks hold?
```

## Install in a project

Clone the blueprint and follow the [setup checklist](templates/setup-checklist.md). Render a package for the selected Copilot profile into an empty staging directory. Review the lifecycle `plan` before `apply` and run `check` afterward. The installer tracks owned bytes under `.rpi/copilot/` and preserves project guidance, customized files and unrelated `.rpi/manifest.json` data.

For a 2.x installation or an adapted copy of this blueprint, read the [3.0 migration guide](docs/migrations/v3.md). For a prompt-based v1 installation, start with the [v2 guide](docs/migrations/v2.md).

Copilot CLI and VS Code Copilot Agent Host use project skills in `.github/skills/`, specialist roles in `.github/agents/`, and repository and scoped instructions. The `vscode-local` profile generates prompt wrappers for the Local harness only. The VS Code documentation marks prompt files as deprecated, so choose another profile for a new project. Check actual discovery in the selected client, because a file on disk does not prove that it was loaded. The [compatibility matrix](docs/compatibility.md) lists each profile and recovery path.

## Run the four phases

| Skill | Input and result |
| --- | --- |
| `/rpi-research` | Give a codebase question. It writes a factual, cited research artifact and recommends no fix. |
| `/rpi-plan` | Give the accepted research and the intended change. It writes scope, phases and measurable acceptance criteria. |
| `/rpi-implement` | Give the approved plan path and the authorized phases. Each phase goes through implementation, independent review, repair, `rpi-quality-review` and the full local gate. |
| `/rpi-validate` | Give the plan path or the request. It returns a behavior verdict and a standards verdict for each phase. |

The agent pauses at each phase boundary unless the request already authorized continuation. A continuation still requires that phase's review, verification and handoff. Interactive skills inherit the model and effort selected in the current session.

A small change can use one inline `## Phase 1` in the master plan. A larger change links one file per phase. Both layouts keep the same evidence and recovery requirements. See the [walkthroughs](examples/README.md#walkthroughs) and [the four phases](methodology/four-phases.md) for the detail.

Native `/plan`, `/review` and `/research` are client commands with their own behavior. Use the `rpi-` names for this blueprint.

## Other workflows

| Skill | Use |
| --- | --- |
| `rpi-bootstrap`, `rpi-adopt`, `rpi-update`, `rpi-detach` | Plan and reconcile project installation while preserving owner files. |
| `rpi-brainstorm`, `rpi-assess`, `rpi-tool-design` | Refine vague goals, evaluate alternatives or design agent-facing tools. |
| `rpi-debug`, `rpi-fix-ci`, `rpi-quality-review` | Investigate defects, diagnose exact-commit CI failures or simplify changed code. |
| `rpi-pre-launch`, `rpi-remediate` | Audit the launch domains and disposition every confirmed finding. |
| `rpi-update-docs`, `rpi-explore-release`, `rpi-release` | Prepare documentation, exploratory evidence and an authorized publication. |
| `rpi-triage`, `rpi-status`, `rpi-describe-pr` | Read operational reports, orient a session or draft a change description. |

`rpi-describe-pr` saves a local draft. `rpi-triage` stops at a read-only briefing. Neither one publishes or repairs anything without authorized scope. The canonical skill bodies are in `templates/skills/`, and resources that several skills share are in `templates/references/`.

## Instructions and authority

| Layer | When to use it | Location |
| --- | --- | --- |
| Root guidance | Short project facts and universal rules for every task | `AGENTS.md` and `.github/copilot-instructions.md` |
| Scoped guidance | Tests, API, migrations, deployment, local resources or selected stack paths | `.github/instructions/*.instructions.md` with `applyTo` |
| Project procedure | A project's own steps and checks in one workflow | `.rpi/project/<skill>.md` |
| Catalogs | The exact error or rule for a task | `patterns/agent-errors.md`, `patterns/quick-reference.md` |

The blueprint provides 6 instruction templates for the scoped topics. The 55 operational rules in [the quick reference](patterns/quick-reference.md) are read when a task matches their scope. Review each `applyTo` glob against the target paths.

A [project overlay](docs/project-overlay.md) can make a workflow stricter. It cannot grant push, tag, merge, deployment or publication authority, or relax a gate.

Research, planning and audit agents in `.github/agents/` declare their tool scopes. A read-only role returns findings to a parent that writes the authorized artifact. Verify the tool boundary in the selected client, because a prose instruction does not prove that a write was prevented.

Publication, paid inference, cloud jobs and remote mutations need the owner's authorization. Local verification precedes an authorized integration push. Then compare the expected CI runs with the exact pushed commit. Native hooks and the pre-push receipt gate are separate opt-in controls. See [native policy](docs/native-policy.md).

## Verify and recover

The local blueprint gate is `bash scripts/verify-local.sh`. It stores a receipt for the tested candidate in `.rpi/local/copilot/`. Failed, interrupted or stale receipts do not count as success. Native client tests are recorded separately in [tests/native](tests/native/README.md).

If a lifecycle plan reports a conflict, preserve the owner bytes and inspect the source and base evidence. A stale plan needs a new preview. If apply stops before it finishes, run `rollback` with the printed journal path, then plan again. Rollback refuses to overwrite newer owner edits.

## Pre-launch and release evidence

The sequence is `rpi-pre-launch`, `rpi-remediate`, `rpi-update-docs`, then `rpi-release` on the fixed candidate.

- `rpi-pre-launch` covers architecture, frontend, backend, performance, operations, security, QA and UX. A project with agent-facing tools adds the Agent Surface domain. The [audit report contract](templates/references/audit-report.md) defines the findings and sections.
- `rpi-remediate` compares the report with the original reviewer returns, checks each repair against the behavior it might break, and records every disposition. An owner can accept a known S3 or S4 issue with its reason. S1 and S2 findings block the release.
- The [release playbook](templates/e2e-pro-playbook-template.md) binds required checks to the exact artifact. Wave A runs for every release. `rpi-explore-release` and the structural waves run when the project's release profile selects them.

Tagging and publication follow the accepted evidence and the owner's release authorization.

## Project layout and adaptation

A default `cli` or `agent-host` install can contain these files. Examples, hooks and schedulers appear only when you select them:

```text
your-project/
  AGENTS.md
  .github/copilot-instructions.md
  .github/skills/rpi-*/SKILL.md
  .github/agents/rpi-*.agent.md
  .github/instructions/*.instructions.md
  .rpi/copilot/manifest.json
  .rpi/copilot/baselines/
  .rpi/project/rpi-*.md        (optional, owned by the project)
  docs/research/
  docs/plans/
```

The [setup checklist](templates/setup-checklist.md) covers web applications, libraries, command-line tools, monorepos, Python projects and documentation sites. Use the [scheduled-job guide](methodology/scheduled-agents.md) only after the runner is qualified and the owner has selected a model, credentials and schedule. Cloud agent delegation is a separate hosted profile and is not part of a local install.

## Reference map

The catalog has 40 documented errors and 55 rules with scope/stack tags.

| Topic | Source |
| --- | --- |
| Reading order for the methodology | [methodology](methodology/README.md) |
| Context and handoffs | [context engineering](methodology/context-engineering.md) |
| Phase procedure | [four phases](methodology/four-phases.md) |
| Agent roles and bounded parallel work | [agent design](methodology/agent-design.md) |
| Plan notation and test design | [pseudocode](methodology/pseudocode-notation.md), [testing](methodology/testing.md) |
| CI ownership | [push accountability](methodology/push-accountability.md) |
| Error and rule catalogs | [agent errors](patterns/agent-errors.md), [quick reference](patterns/quick-reference.md) |
| Native profiles and controls | [compatibility](docs/compatibility.md), [native policy](docs/native-policy.md) |
| Upstream intake | [pinned cc-rpi source and dispositions](docs/upstream-sync.md) |

The methodology adapts [HumanLayer's RPI and ACE-FCA work](https://humanlayer.dev/) to GitHub Copilot's repository skills, agents and instructions.
