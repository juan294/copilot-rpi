---
name: rpi-adopt
description: "Reconcile an existing project with Copilot RPI while preserving owner policy. Compare the same project check before and after migration."
---

# Adopt RPI in an existing project

Read the [lifecycle contract](references/lifecycle-contract.md) completely. Verify the requested project root and the rendered package. Change only the authorized project. For a version or status question run read-only `check` and `diagnose`, report the comparison and stop before writing anything.

## Establish the baseline

1. Read the AGENTS.md chain, `.github/copilot-instructions.md`, scoped instructions, skills, agents, prompts, chatmodes, hooks, settings, schedules, legacy `.github/copilot-rpi-sync.json`, the ownership manifest and baseline bytes. Inspect the stack, README, CI, branch and deployment policy, local services, agent-facing tools and project knowledge. Reuse verified information. Divide independent reads only when useful and reconcile all results.
2. Run the project's ordinary safe local check before edits. Record the command, directory, nonsecret prerequisites, candidate, exit and failures. If unavailable, explain the gap and its effect on acceptance.
3. Choose the client profile from the actual client. Save `docs/plans/YYYY-MM-DD-rpi-adoption.md` with preserved items, proposed migrations, optional features, blocked items and reasons. Include the profile, selected components, command names, recovery and verification.

## Reconcile ownership

- Run `plan --action install` for the selected profile and components. Inspect each file, block and key, instruction budgets, conflicts, hashes and recovery paths. Use `--allow-capabilities` only for individually authorized native changes.
- A legacy sync record, matching path or familiar heading cannot prove ownership. Use `--legacy-source` with the actual blueprint checkout and `--legacy-base` with a verified full commit from it. The engine needs both. Retire only exact managed `.prompt.md` and `.chatmode.md` copies with recovery. Preserve custom aliases, changed files and files without proven baselines.
- Keep shared project facts in AGENTS.md. Preserve existing API, migration, test and deployment instructions and their `applyTo` globs. Move project steps out of edited workflow copies into `.rpi/project/<skill>.md`. Keep custom policy, permissions, environment, hooks, project skills and curated knowledge. Keep raw evidence local.
- Use the contract's `apply --plan` command only for the exact authorized `ready` plan. Preserve conflicts and newer edits. After interruption use the contract's journal recovery before replanning.

## Verify the result

Adapt the [release playbook](references/e2e-pro-playbook.md). Require Wave A. Select Wave B for unattended or destructive behavior or other documented risk. The stock profile exempts documentation-, template- and prose-only releases. When selected, run one `rpi-explore-release` round per authorized immutable candidate. Select Waves C-H by risk and explain exclusions. Keep stricter gates. Never create preview deployments.

Repeat the baseline check in the same conditions. Report existing failures and regressions separately. Run all applicable local gates, `check` and `diagnose`. In the selected client list the skills, invoke one and confirm that it reads a bundled resource. Verify unique command names, settings and recovery. Record unavailable proof.

Save the adoption handoff with preserved, migrated, skipped and blocked items, evidence, journal and next action. Commit only reviewed local changes within scope. Stop before publication or any unrequested audit.
