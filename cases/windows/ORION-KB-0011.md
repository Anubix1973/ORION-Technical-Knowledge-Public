<!-- orion-meta
{
  "id": "ORION-KB-0011",
  "category": "windows",
  "reported": "2026-12-24",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "Win32",
    "CompareObjectHandles",
    "KernelBase.dll",
    "ctypes",
    "DLL exports",
    "FFI"
  ]
}
-->
# CompareObjectHandles: static ABI checks do not prove the DLL exports a function

## Problem
A Python Win32 wrapper passed static structure and offset checks but failed during its first native initialization when resolving `CompareObjectHandles`.

## Environment
Windows 11 x64, CPython ctypes, with a harmless process-lifecycle fixture.

## Evidence
The first run reported `AttributeError: function 'CompareObjectHandles' not found` when binding from `Kernel32.dll`. No fixture mode completed. Microsoft documents `Kernelbase.dll` for this API. The corrected candidate audited 33 explicitly declared APIs across 44 occurrences; 13 targeted laboratory regressions and the subsequent three native fixture modes passed.

## Explanation
Static layout agreement does not establish the availability of an exported symbol at runtime. The wrapper bound the function against the wrong DLL for the observed system; the Microsoft requirements table identifies the appropriate DLL.

## Response
Bind the function from its documented library and retain the correct argument and return types. Audit the declared API-to-DLL mapping independently of layout checks, and treat unresolved exports as initialization errors rather than silently trying unrelated libraries.

## Limits
Verified only for the tested Windows environment and inert fixtures. This does not establish identical exports or forwarding behavior for every Windows build, nor qualify any unrelated native API use.

## References
- [Microsoft Learn: CompareObjectHandles (requirements/DLL)](https://learn.microsoft.com/en-us/windows/win32/api/handleapi/nf-handleapi-compareobjecthandles)
- [Python documentation: ctypes](https://docs.python.org/3.13/library/ctypes.html)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
