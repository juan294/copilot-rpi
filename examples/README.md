# Examples

The walkthroughs use Copilot project skills in a local session. Names, dates and results describe fictional projects. They are not qualification evidence for a client.

## Artifacts

- [Research with source references](research-document.md)
- [Historical multi-phase plan](implementation-plan.md) and its [first phase](implementation-plan-phases/phase-1.md)
- [Pseudocode for state changes and failure paths](pseudocode-examples.md)
- [Regression test](error-log.md) and [decision in a phase review](success-log.md)

Treat the historical plan as a review exercise. The master calls a fixed bucket a sliding window (`implementation-plan.md:15`, `implementation-plan.md:34-37`). The first phase disagrees on whether to block at or above the limit (`implementation-plan-phases/phase-1.md:12`, `implementation-plan-phases/phase-1.md:31`). Resolve these before implementing. Record shared decisions once and add the consumer sweep and recovery checks.

## Walkthroughs

- [Start a new API](workflows/bootstrap-new-project.md) with `/rpi-bootstrap`.
- [Add a login limit](workflows/add-new-feature.md) using one inline phase.
- [Refactor authentication](workflows/refactor-existing-code.md) in two independently reviewable changes.

Use one `## Phase 1` section in the master when there is a single increment with one acceptance boundary. For example, a name limit on a form needs the owning validator, a request at the limit, one over it, a check that saved names remain readable and the exact command to run them. Keep the same evidence and recovery requirements in either layout. Separate phase files help when the inputs or acceptance decisions differ.
