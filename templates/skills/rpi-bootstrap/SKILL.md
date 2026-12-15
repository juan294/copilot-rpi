---
name: rpi-bootstrap
description: "Set up an empty project from observed needs. Use rpi-adopt for existing code or owner configuration."
---

# Set up a new project

Read the [lifecycle contract](references/lifecycle-contract.md) completely. Verify the absolute project root and the rendered package from the request. Work on the project only. Leave global Copilot settings and user profiles alone.

For a version or status question, use read-only `check` and `diagnose`, report the comparison and stop before planning. Inspect existing files first. Route existing code, owner configuration or a previous detach to `rpi-adopt` only with adoption authority.

## Select the smallest setup

1. Confirm purpose, users, stack, package manager, checks, Git topology, deployment constraints and any local services. Record agent-facing tools (MCP or WebMCP) as present, planned or absent. Ask only for a material missing decision.
2. Choose one client profile. Use `cli` for Copilot CLI and `agent-host` for Copilot Agent Host in VS Code. Choose `vscode-local` only for a project that still depends on the deprecated Local harness.
3. Select the workflows and the path instructions that the project needs. Include the API, migration, Supabase, deployment and resource instructions only for matching work, and check each `applyTo` glob against real paths. Keep universal rules in AGENTS.md.
4. Run `plan --action install`. Inspect file, block and key changes, budgets, conflicts, hashes and recovery paths. Use `--allow-capabilities` only for individually authorized native changes. Keep model defaults, hooks and schedules unchanged.

## Apply and verify

- Use the contract's `apply --plan` command only for the exact authorized `ready` plan. Preserve conflicts and newer edits. After interruption use the contract's journal recovery before replanning.
- Record project facts in AGENTS.md outside managed text. Prepare README, checks, service ownership and applicable hooks. Version curated research, plans, decisions and handoffs under project conventions. Keep raw evidence local and ignore operational reports on public repositories.
- Adapt the [release playbook](references/e2e-pro-playbook.md). Require Wave A. Select Wave B for unattended or destructive behavior or other documented risk. The stock profile exempts documentation-, template- and prose-only releases. When selected, run one `rpi-explore-release` round per authorized immutable candidate. Select Waves C-H by risk and explain exclusions. Keep stricter gates. Never create preview deployments.
- Run `check`, `diagnose` and applicable local gates. Then start the selected client at the repository root and request `/rpi-status` with “Report installation health. Also read the installed rpi-research references/research-contract.md and give its path and one requirement. Make no changes.” Check the actual reads. Report missing access or unavailable native proof.

Save the setup handoff with selected and skipped components, constraints, evidence, conflicts, journal and next step. Keep work local. Stop before planning features or publishing.
