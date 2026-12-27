<!-- orion-meta
{
  "id": "ORION-KB-0014",
  "category": "windows",
  "reported": "2026-12-26",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "Windows",
    "PowerShell",
    "JSON",
    "IOException",
    "file sharing",
    "telemetry snapshot"
  ]
}
-->
# A JSON telemetry read can fail with a Windows sharing violation during an otherwise valid test

## Problem
A test observer attempted to read a concurrently updated JSON telemetry file and raised an IOException. The failed read was initially the only available evidence, leaving the intended test inconclusive.

## Environment
Windows PowerShell observing a JSON file being written or replaced by another running application. The original observation was made during an authorized bounded communication test.

## Evidence
The first run stopped on a file-sharing collision; the temporary test condition was removed and verified. Subsequent read-only observation showed the application still running, with 50 valid reads and zero recorded communication errors. In a separately authorized test using an independent observer, the intended interruption and recovery were observed successfully.

## Explanation
The observer's access failed because the file was in use. That failure did not establish that the monitored service had failed. Windows file sharing is negotiated across open handles; it is not controlled by the reader alone.

## Response
Keep test cleanup and timing independent of telemetry collection. Make the observer distinguish transient file unavailability from a parsed and validated snapshot. The second test qualified the improved observation workflow. Use compatible file-sharing modes only when allowed by the writer and validate the captured snapshot before interpreting it.

## Limits
No claim that changing `FileShare` alone resolves every IOException or guarantees a consistent JSON snapshot. The exact concurrent-write sequence was not established. The first test remains inconclusive, and no global sharing or file-access policy was changed.

## References
- [Microsoft Learn: System.IO.FileShare](https://learn.microsoft.com/dotnet/api/System.IO.FileShare)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
