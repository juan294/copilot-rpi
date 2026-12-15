# Read the release state

Keep one list of obligations from the actual trigger graph, protections and project procedure. For each transition record the producer, prerequisites, repository, expected event, workflow ID, full ref, commit, deadline and next owner. Include required checks outside Actions. Compare the live target and existing activity before starting competing work. If the required release PR has no producer, report the missing handoff immediately. Waiting cannot create it.

## Inspect GitHub Actions

Verify the host, read access and target first. Check `gh api --help` for pagination support. In Bash set `repo` to the canonical owner/name, `sha` to the full lowercase event commit and `skill` to the directory that holds this workflow's `references/` and `scripts/`. Pass each expected `WORKFLOW_ID:EVENT:HEAD_REF` as a separate positional argument, for example `set -- '10:push:main' '21:push:main'`. Derive these independently of the response. Group requests by commit. Check PR head and merge commits separately when required.

```bash
pages=$(gh api --paginate --slurp "repos/$repo/actions/runs?head_sha=$sha&per_page=100") &&
printf '%s\n' "$pages" | python3 "$skill/scripts/rpi-runs.py" "$repo" "$sha" "$@"
```

A failed request leaves the state unknown. The offline reader exits 2 for invalid inputs or an inconsistent inventory, 1 for a missing or unsuccessful match and 0 for successful returned matches. Check the service result cap, truncation and access before using any result. If necessary partition by workflow and time and reconcile the complete inventory. Do not treat a successful query or an empty result as release evidence.

The reader compares the short head ref. Duplicate keys leave the result unknown. If two obligations share one key, separate them with the full source and event evidence before evaluating either. Verify ref type, source repository, tag target, PR identity, check suite and required jobs separately. Names can be absent or repeated. Inspect earlier attempts separately and preserve each outcome, URL and log. A later success cannot erase an earlier failure. Confirm supersession against the actual replacement and project policy. Verify required provider checks independently.

## Decide the next read

- With complete discovery and no match, trace the missing event back to its producer, trigger filters and prerequisites. Give the responsible owner the repository, commit, expected event, URL if available and failure. Leave routing changes to its owner.
- With progress, record the active job, last log change and deadline. Justify one next observation within that deadline. With no progress, inspect existing logs, queue, runner availability and dependencies before extending any wait.
- On failure, skip or cancellation, withhold the dependent operation. Separate a cancelled local tool from a hosted cancellation. Check concurrency and supersession evidence before classifying it. Use `rpi-fix-ci` for local repair. Never trigger a rerun or repush to diagnose.
- When every obligation passes, recheck candidate, target, prerequisites and permission for the next operation. If identity changes, discard stale evidence and rebuild the affected inventory. Resume only missing authorized effects.

## Close an explained exit 1

The reader keeps returning 1 while any matching run lacks success. Two cases need a decision from evidence. Never edit the saved inventory or narrow the obligations to change the result.

- **Cancelled and replaced.** Confirm that the newer run has the same workflow, event, ref and commit, that it succeeded, and that concurrency settings or the cancellation record explain the earlier stop. Record both run IDs and URLs in the handoff. The replacement then satisfies that obligation. A failed run needs diagnosis even when a later run passed.
- **No head ref.** GitHub returns a null branch when the source branch or fork no longer exists. Open the run and identify its source. If it belongs to another source, record the reason and evaluate the remaining runs. If you cannot identify it, leave the obligation open and give the run URL to its owner.

Report the accepted evidence with the exit code. Every other nonzero result blocks the dependent operation.
