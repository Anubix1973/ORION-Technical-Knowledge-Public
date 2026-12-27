<!-- orion-meta
{
  "id": "ORION-KB-0003",
  "category": "windows",
  "reported": "2026-12-23",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "Windows Event Log",
    "event 1074",
    "localization",
    "restart",
    "Italian"
  ]
}
-->
# Localized Windows restart event text can reject a valid reboot

## Problem
A reboot-validation tool rejected a normal restart because the recorded shutdown-type text did not match its small set of accepted strings.

## Environment
Windows 11 x64 with an Italian-language event log, and a laboratory parser for saved event data.

## Evidence
The observed User32 event 1074 used the Italian value `Riavvia`, not `Riavvio`. The original parser rejected the recorded value. The corrected laboratory suite passed 33/33 tests; a subsequently authorized ordinary Windows restart was recognized using the new boot context and event sequence.

## Explanation
The parser assumed a particular translation. Event 1074 describes initiation of a shutdown or restart; it is not itself proof that the next boot completed. The localized value was observed on this installation, not established for every Italian Windows version.

## Response
The narrow correction recognized the additional exact localized value and retained independent boot-context and timing checks. Preserve the original event record and distinguish the request to restart from evidence that the restart actually occurred. For new parsers, prefer stable event fields where available; do not broaden substring matching to accept arbitrary localized descriptions.

## Limits
Only the tested language and ordinary restart were assessed. This was not a loss-of-power test; neither event text nor a later boot proves that an earlier application cleanup completed.

## References
- [Microsoft Learn: troubleshooting unexpected reboots using system event logs](https://learn.microsoft.com/en-us/troubleshoot/windows-server/performance/troubleshoot-unexpected-reboots-system-event-logs)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
