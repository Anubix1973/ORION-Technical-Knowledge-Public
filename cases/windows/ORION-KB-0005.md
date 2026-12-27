<!-- orion-meta
{
  "id": "ORION-KB-0005",
  "category": "windows",
  "reported": "2026-12-24",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "Windows SDK",
    "NTFS",
    "case sensitivity",
    "header files",
    "dependency inventory"
  ]
}
-->
# Windows SDK inventory: file location and filename spelling are different checks

## Problem
Two read-only SDK inventories rejected expected headers: one assumed an incorrect include subdirectory, another matched directory-entry spellings literally and reported a header as changed.

## Environment
Windows SDK 10.0.26100.0 on Windows x64; static file inventory and digest comparisons, not a compilation.

## Evidence
The first inventory failed to find `shared/ipexport.h` in 940 ms. A targeted inventory found a single `um/ipexport.h`; the corrected preflight completed in 590 ms. In a separate inventory of 2,885 files, nine header paths had different capitalization from the prior expected spelling, including `AclAPI.h` versus `aclapi.h`; their full-content digests matched, and all 20 expected headers matched.

## Explanation
The first failure was a wrong location assumption. The later case-insensitive spelling evidence supports the explanation of the second failure, but does not retroactively establish the exact state at the earlier stop. Windows path lookup and the stored spelling of a directory entry are separate properties; some directories can be case-sensitive.

## Response
The validated response was to inventory within the intended SDK version/root, distinguish missing, ambiguous and differently spelled entries, and compare actual content and identity. The corrected preflight passed. Do not select an arbitrary matching file from another SDK installation or assume case-insensitivity for all directories.

## Limits
The observed SDK layout is version-specific; the official header reference identifies the header, not its on-disk SDK subdirectory. A matching digest does not establish a file's provenance. No SDK files or directory case policies were changed.

## References
- [Microsoft Learn: ipexport.h header](https://learn.microsoft.com/en-us/windows/win32/api/ipexport/)
- [Microsoft Learn: Windows filesystem case sensitivity](https://learn.microsoft.com/en-us/windows/wsl/case-sensitivity)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
