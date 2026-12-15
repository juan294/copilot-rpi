---
name: rpi-debug
description: Reproduce, isolate, explain, repair and verify a non-obvious bug.
---

# Debug a non-obvious bug

Read the project instructions and any existing error catalog first. Then follow this loop:

1. Reproduce the failure with exact inputs, command, candidate and expected versus actual result. If that is impossible, state the observed limit.
2. Isolate the smallest failing case. Use `git bisect` when a known good revision makes it cheaper than a manual search.
3. State one root-cause hypothesis and the observation that would refute it. Test it before you edit the proposed fix. If an earlier check was flawed, derive its conclusions again.
4. Write a failing regression test for the confirmed mechanism. Fix the cause, then rerun the original reproduction and the surrounding tests.
5. Record the result and any unresolved case in the project handoff. An unrelated passing check does not prove that the reported failure is gone.

Keep the work local through independent review, `rpi-quality-review` and the applicable verification gate. Publication needs the project's explicit authority.
