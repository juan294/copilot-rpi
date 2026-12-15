# Copilot RPI compatibility

This page describes the files the blueprint renders and how to check whether a
client loads them. A rendered file or a passing static test is not a native
client result. Record the exact client and extension versions before marking a
profile qualified. See [native policy](native-policy.md) for permissions and
hook boundaries.

| Profile | Rendered files and argument/resource route | Permission mode and hook status | Discovery and recovery | Qualification |
| --- | --- | --- | --- | --- |
| `cli` | `.github/skills/rpi-*/SKILL.md` with adjacent `references/` and `scripts/`; agents and root/scoped instructions. Give the task or plan path in `/rpi-*` invocation. | Client permissions stay in force. Agent tool lists are declarative; research and audit roles specify `read, search`. Optional `.github/hooks/rpi-policy.json` is preview-only until `rpi-hook.py install --profile cli --activate`; the Git receipt pre-push hook is separate. | Start CLI at the repository root, list skills and invoke `/rpi-research`; inspect resource reads, tool calls and disk. If absent, check package profile/receipt, target `check`, client version and hook registration. | Primary support needs recorded native CLI probes. |
| `agent-host` | Same skills, adjacent resources, agents and instructions as `cli`; pass the task or path in the skill invocation. Agent Host does not load prompt wrappers. | VS Code's selected harness permission controls apply. Agent tool lists are declarative. This package has no `agent-host` native hook adapter or automatic hook activation; Git pre-push remains separately opt-in. | Select Copilot Agent Host in VS Code, inspect chat customization diagnostics, invoke `rpi-research` and inspect resources/handoff. Repair profile or discovery errors and rerun a positive and negative fixture. | Primary support needs recorded VS Code and Copilot build probes. |
| `vscode-local` (ending) | `.github/prompts/rpi-*.prompt.md` thin wrappers with `agent: agent`; bundled resources are under `.github/prompts/<name>/`. The invocation text supplies the task or path; the wrapper does not install a same-name skill. | Local agent permission and selected role tool controls apply. Optional `.github/hooks/rpi-policy-local.json` is preview-only until `rpi-hook.py install --profile vscode-local --activate`; native loading and denial remain unqualified. | Select Local in VS Code, inspect chat customization diagnostics and command picker, then inspect wrapper resource reads. Check profile/receipt and re-plan if the installed surface is wrong. | Optional profile needs its own native probes before a support claim. |
| Cloud agent | No cloud-specific package or default job. | Hosted permissions and setup are outside the local package; no cloud hook or job is activated here. | Use a separately authorized hosted setup and failure fixture; preserve the returned evidence. | Unqualified until a hosted fixture runs. |

For 2.0.0, VS Code 1.139.1 with GitHub Copilot Chat 0.67.0 ran the
`copilotcli` Agent Host provider in native sessions. Skill and resource loading,
a renamed-skill negative control, a restricted research role, delegation,
model inheritance and six independently scored workflow fixtures were observed.
The selected harness and skill inventory were not visually inspected in VS Code;
the owner accepted these native session results as the specific release evidence
substitution on 2026-09-29. This result does not qualify other client builds.

The 2.1.0 overlay text was natively qualified for the `cli` profile on Copilot CLI 1.0.88 only; `agent-host` and `vscode-local` were not probed. On 2026-11-15 the `overlay` probe (`tests/native/run_cli.py --profile overlay`, auto-selected model `gpt-6-luna`) passed on candidate `9b60344`: in both fixtures the native `skill` call for `rpi-research` succeeded and the agent opened `.rpi/project/rpi-research.md` by its path; the negative answer had no overlay marker, and the positive answer ended with it. Two earlier runs, on candidates `4da73e9` and `3026a6c`, failed because the positive answer lacked the overlay marker. The recorded tool calls of the second run show that the agent looked for the overlay with the `glob` tool and never opened it; the first run's tool calls were not recorded. The overlay section now tells the agent to open the file by its exact path. Copilot CLI 1.0.112 blocked that probe before inference because it removed the `--no-remote` flag the harness then required; the runner, the agent installer and the harness now choose `--sync-session=off` for such a client (see [native policy](native-policy.md)). These results do not qualify other client builds. Version 3.0.0 keeps the sentence that names the exact overlay path, but its workflow texts have no native client run yet.

Version 3.0.0 has no native client result. Static checks, the package tests and a 2.2.0 to 3.0.0 upgrade on synthetic projects ran locally in all three profiles on 2026-12-15. The earlier client results cover the older workflow texts only. Run the [native probes](../tests/native/README.md) with separate authority before you describe a profile as qualified for 3.0.0.

The direct-install artifact is the rendered `package_dir` directory. It
contains `.rpi/copilot-render.json`, a receipt listing each file, component
and SHA-256 hash, plus `.rpi/copilot/runtime/` with the standalone lifecycle
entrypoint.
Each skill `SKILL.md` record and prompt wrapper record also carries `authored_sha256`. Each workflow with an overlay section adds `procedure_sha256` and `authority_sha256`, which [project overlays](project-overlay.md) compare against. `plan --package` verifies those bytes and that the receipt profile
matches `--profile`. Keep the whole rendered directory together; a copied
skill directory or runtime script alone is not an install package. The
selected profile is also recorded in the target installation manifest at
`.rpi/copilot/manifest.json`. Switching a target from one profile to another
requires reviewed detach or explicit migration. The renderer does not install
both a skill and a wrapper with the same command name in one profile. Native
VS Code `/plan` and `/status` have
their own meanings; use `rpi-plan` and `rpi-status` for blueprint workflows.
Legacy `.github/chatmodes/` files are migration inputs, not current role
output. Copilot CLI and Agent Host use repository skills and agents; Agent Host
does not load prompt files. [GitHub documents CLI skills and instructions](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference),
and [VS Code documents Agent Host agent discovery](https://code.visualstudio.com/docs/agent-customization/custom-agents).

## Local harness end of life

The VS Code documentation (read 2026-12-15) says that prompt files run only in the Local harness, that they are deprecated, and that support ends by February 2027. Keep `vscode-local` only for an existing Local setup. To leave it, detach that profile and install `agent-host` from a reviewed plan. The skills keep the same names, and `.rpi/project/` overlays stay valid because their identity does not depend on the profile.

## Arguments, resources and models

Pass the task or plan path in the skill invocation, for example
`/rpi-implement docs/plans/example.md`. The skill reads its referenced files
from its own directory; copied standalone skill bodies without their bundled
`references/` and `scripts/` files are incomplete. Run a positive invocation
and a negative fixture with one referenced file removed before claiming native
resource loading. The research agent has a limited tool list and returns
cited findings; the parent writes any authorized artifact. Check an attempted
write to a disposable denied path on disk when testing tool restrictions.

Interactive workflows inherit the model and effort selected in the active
session. Installation does not select a model or start inference. The optional
scheduled runner requires an owner selected `--model` or `COPILOT_MODEL` and
reports missing selection as blocked. Its client flags must be checked against
the installed CLI before use.

## Recovery

If a skill or role is missing, confirm the selected harness and profile, run
`uv run --locked python templates/scripts/rpi-distribution.py validate --source .` in the
source checkout, and run the installed package's read-only `check` against the
target. Compare chat customization diagnostics with the rendered manifest.
For an owner-edited or legacy file, create a new lifecycle plan and review the
conflict; do not overwrite it by filename. See the [v2 migration guide](migrations/v2.md)
for commands. If a native test cannot run, record the missing client, auth or
extension prerequisite and leave that profile unqualified.
