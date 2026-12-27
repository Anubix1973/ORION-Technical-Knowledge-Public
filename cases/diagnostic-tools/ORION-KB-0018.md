<!-- orion-meta
{
  "id": "ORION-KB-0018",
  "category": "diagnostic-tools",
  "reported": "2026-12-23",
  "updated": "2026-12-27",
  "status": "reproduced",
  "keywords": [
    "diagnostics",
    "timeout",
    "structured logging",
    "exception chaining",
    "worker progress"
  ]
}
-->
# Terminal failure reports can hide partial progress and the original exception

## Problem
Two laboratory investigations exposed related diagnostic failures: a timeout returned no partial operation counts, and a failed process-construction attempt was reported only as a later structural error. In each, a terminal outcome alone obscured the information needed for diagnosis.

## Environment
Python parent/worker fixtures, simulated operations, and a separately observed Windows process-construction failure. The affected application and its private logs are not included.

## Evidence
In the timeout replay, progressive reporting retained 160 operation entries, 144 returns and 16 unmatched entries at the deadline. The diagnostic model suite had 342 distinct passing cases and 373 executions. In the later construction failure, the recorded journal ended without the original exception; a targeted isolated suite reproduced the loss with injected exceptions and all three corrected diagnostics passed.

## Explanation
In the first case, summary-only reporting discarded in-flight observations when the summary was not produced. In the second, wrapping the failure into a generic outcome lost the original exception. The original native construction failure's primary cause remains unknown; the injected errors were not identified as its cause.

## Response
Record bounded progress as it occurs, correlating entry and return observations without equating unmatched entries with successful operations. Retain the primary exception separately from cleanup or reporting failures. The historical corrections were tested in laboratory replay; in Python, exception chaining is a standard way to retain causal context. Redact sensitive details before retaining or exporting diagnostics.

## Limits
Does not imply knowledge of the fate of unmatched operations after a deadline, establish the cause of the native failure, or validate logger durability under every crash. An incomplete report is not promoted to successful completion. The native construction failure was not rerun after the diagnostic change.

## References
- [Python documentation: built-in exceptions and exception context](https://docs.python.org/3.13/library/exceptions.html)
- [Python tutorial: errors and exceptions](https://docs.python.org/3.13/tutorial/errors.html)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
