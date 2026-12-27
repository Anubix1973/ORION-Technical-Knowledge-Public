<!-- orion-meta
{
  "id": "ORION-KB-0023",
  "category": "software-engineering",
  "reported": "2026-12-23",
  "updated": "2026-12-27",
  "status": "reproduced",
  "keywords": [
    "test fixture",
    "regression",
    "fault injection",
    "boundary",
    "test oracle",
    "concurrency"
  ]
}
-->
# A test can inject a fault at the wrong boundary even when its assertion is correct

## Problem
A laboratory regression expected an operation to have reached a lifecycle boundary before injecting an expired condition. The assertion failed because the fixture inferred that the boundary had been reached from an indirect signal.

## Environment
Python model and IPC fixtures in an isolated laboratory, with separate review by a second investigator.

## Evidence
The first targeted run passed 15/16 cases. Its injection condition used the absence of a marker, but did not independently verify the intended post-completion boundary. After the fixture was amended to verify that boundary explicitly, 16/16 passed in 78.083 s; the adapter was byte-identical and only the test and its manifest changed. In a separate later concurrency review, a previously passing 35-case suite was independently reproduced as 34/35 because of an actual model race; a corrected targeted suite passed 28/28.

## Explanation
The first test did not establish that its prerequisite event had occurred, so the originally reported early failure could not be attributed to the intended condition. The second failure was a separately established implementation race, not a stale test.

## Response
Keep the original failed run. Verify a fault-injection seam with a direct observation before asserting its consequences. Change only the test when evidence shows that its premise is wrong, and only the implementation when a genuine defect is established. Track distinct tests and execution counts separately.

## Limits
This is evidence about the named laboratory fixtures, not a claim that failed tests should be dismissed or that an unchanged application has passed all earlier tests. The exact original early-stop sequence was not fully captured.

## References
- [Python documentation: unittest assertions and test results](https://docs.python.org/3.13/library/unittest.html)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
