<!-- orion-meta
{
  "id": "ORION-KB-0013",
  "category": "networking",
  "reported": "2026-12-26",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "HTTP client",
    "startup",
    "reconnect",
    "transient transport error",
    "retry semantics"
  ]
}
-->
# A successful reconnect during normal operation does not qualify disconnected startup

## Problem
A long-running client already recovered from temporary service unavailability during normal operation, but its startup path could exit before reaching that existing recovery loop. Adding a separate restart watchdog would not directly address that difference.

## Environment
An authorized Windows-based HTTP-client deployment and a separate isolated Python 3.13 test environment. Product, endpoints, topology, security policy and implementation identifiers are omitted.

## Evidence
Across 21 archived daily logs, 113 communication restorations were recorded (111 in the newer release), with a median 42.7 s and maximum 224.9 s. These were communication recoveries, not independently proven outages. A controlled 45-second interruption during normal operation recovered in the same process, 91.3 s after the first error. The startup-specific change passed five isolated tests; a separately authorized disconnected startup then recovered in the same process, 102.7 s after the first error.

## Explanation
The ordinary and startup paths treated temporary transport failures differently. A failure before an application operation is attempted is not equivalent to a failure after an operation may have been submitted.

## Response
The minimal startup correction reused the existing waiting/recovery behavior for the preliminary transport phase while maintaining separate terminal handling for rejected or uncertain application operations. Normal operation was left unchanged. This distinction was tested with temporary transport failures and terminal simulated responses; the two real recovery scenarios were checked separately. No additional watchdog was needed for these specific scenarios.

## Limits
Does not qualify arbitrary network outages, deadlocks, process crashes, or power loss. A timeout does not establish that a remote application operation was never applied. Do not copy the deployment's retry behavior blindly or automatically retry non-idempotent operations without the relevant guarantees. Failure classes beyond the tested startup path were not exercised on the real service.

## References
- [RFC 9110: HTTP Semantics, idempotent methods and retries (section 9.2.2)](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
