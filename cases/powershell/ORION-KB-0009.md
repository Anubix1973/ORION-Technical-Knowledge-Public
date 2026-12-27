<!-- orion-meta
{
  "id": "ORION-KB-0009",
  "category": "powershell",
  "reported": "2026-12-24",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "PowerShell",
    "variables",
    "case insensitive",
    "Get-FileHash",
    "wrapper"
  ]
}
-->
# PowerShell variable names differing only in case overwrite each other

## Problem
A validation wrapper passed a hexadecimal digest to `Get-FileHash` as a path after a second variable assignment silently replaced the intended executable path.

## Environment
Windows PowerShell; a one-shot laboratory wrapper around a harmless fixture. The exact shell patch release was not retained in the short report.

## Evidence
The variables `$p` and `$P` were intended to represent different values. The initial `Get-FileHash` failed with file-not-found after 0.911 s. There was no fixture start or fixture output. After only the wrapper identifiers were corrected, a separately authorized fixture completed and all eight evidence objects were verified.

## Explanation
PowerShell variable names are case-insensitive. Assigning to the capitalized name modified the same variable, so the failure happened in the wrapper before the underlying fixture could start.

## Response
Use distinct semantic names, such as `$InterpreterPath` and `$ExpectedDigest`, not different capitalization. Confirm the type/meaning of command arguments and report preparation failures separately from tests that actually ran. The corrected wrapper retained the original validation and fixture.

## Limits
This is ordinary PowerShell language behavior, not a defect in `Get-FileHash`. It does not imply that every failed wrapper invocation is safe to repeat: check whether its underlying action started.

## References
- [Microsoft Learn: about_Variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_variables)
- [Microsoft Learn: about_Case-Sensitivity](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_case-sensitivity)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
