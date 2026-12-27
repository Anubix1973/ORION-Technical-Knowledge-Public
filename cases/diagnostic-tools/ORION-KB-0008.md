<!-- orion-meta
{
  "id": "ORION-KB-0008",
  "category": "diagnostic-tools",
  "reported": "2026-12-24",
  "updated": "2026-12-27",
  "status": "observed",
  "keywords": [
    "MSVC",
    "COFF",
    ".chks64",
    "section metadata",
    "checksum"
  ]
}
-->
# Observed MSVC .chks64 section layout is not proof of checksum validity

## Problem
An unfamiliar nonempty `.chks64` section prevented a narrow COFF inspection tool from interpreting otherwise expected data.

## Environment
Archived AMD64 COFF objects produced by MSVC 14.52 on Windows; three compile-only historical artifacts, neither linked nor executed.

## Evidence
The observed section had flags `0xA00` and a payload length consistent with eight bytes per section. The entry corresponding to the checksum section itself was zero. Across the three artifacts 219 ABI data values and their data sections agreed. A later structural model check passed 28/28 relevant tests; the original overall compilation-validation stops were retained.

## Explanation
The observations support a structural description of the sampled payload. They do not establish the checksum algorithm, what bytes it covers, whether its entries are valid, or a public specification for `.chks64`.

## Response
Preserve the unknown section's raw bytes and separately measure full-object digests. Report structural consistency as such; continue independent interpretation of the intended data. Treat opaque metadata as unverified, not as evidence of authenticity.

## Limits
No independent checksum algorithm or validation was demonstrated. The data values were not evidence of runtime behavior or linking safety. This note does not recommend accepting an unknown section in a security policy. The official PE/COFF documentation below provides format context, not a `.chks64` specification.

## References
- [Microsoft Learn: PE/COFF format (general context)](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format/)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
