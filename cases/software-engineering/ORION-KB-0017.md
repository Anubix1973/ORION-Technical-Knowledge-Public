<!-- orion-meta
{
  "id": "ORION-KB-0017",
  "category": "software-engineering",
  "reported": "2026-12-22",
  "updated": "2026-12-27",
  "status": "reproduced",
  "keywords": [
    "Python",
    "concurrency",
    "stale state",
    "cooldown",
    "multiple processes",
    "regression"
  ]
}
-->
# A per-instance cooldown can become stale when another process updates shared state

## Problem
A second instance of a scheduler-like component accepted work during a shared cooldown even though the first instance had already recorded completion of a prior request.

## Environment
Isolated Python model with a virtual clock and a shared test record; additional two-process Linux fixtures. No production operation was involved.

## Evidence
An independent test reproduced the failure despite 270 earlier passing cases. A second instance initialized at virtual time zero accepted a request at t=16 although the shared cooldown expired at t=316. After the correction it rejected the early request and accepted at t=316. The revised suite contained 289 distinct passing cases, including 19 new regressions; the critical timing was also exercised with two Linux processes.

## Explanation
The second instance relied on an earlier local view instead of the current shared record at the point it decided whether to admit work.

## Response
Re-evaluate shared scheduling state inside the same synchronization boundary as the admission decision. Test two already-initialized instances, concurrent initialization, the precise deadline, and unavailable or inconsistent shared state. The original fixture and failure were retained.

## Limits
These are model/Linux fixture results, not proof of crash-safe distributed locking or Windows filesystem semantics. Shared clock assumptions, durability and failure recovery must be qualified separately. The test timestamps are virtual.

## References
- [Python documentation: multiprocessing synchronization and sharing state (background)](https://docs.python.org/3.13/library/multiprocessing.html)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
