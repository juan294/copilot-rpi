---
name: rpi-quality-review
description: Review and fix recently changed code for reuse, quality and efficiency while preserving behavior.
---

# Review changed code

This is the simplify step of the RPI workflows. Read the complete current diff, its tests and the project instructions. For committed work compare with the intended base. Check three concerns separately:

- **Reuse.** Find existing helpers before you accept duplicate logic.
- **Quality.** Look for redundant state, parameter sprawl, copy-paste, leaky abstractions and unnecessary complexity.
- **Efficiency.** Look for avoidable repeated work. Never trade correctness, security or user experience for a metric.

Fix confirmed findings in the authorized scope and keep behavior the same. Run focused tests after each repair and the complete applicable local gate on the final candidate. Record each finding and its disposition. This step does not replace the independent review that a workflow requires.
