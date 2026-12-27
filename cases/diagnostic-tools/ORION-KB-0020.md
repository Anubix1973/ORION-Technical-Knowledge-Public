<!-- orion-meta
{
  "id": "ORION-KB-0020",
  "category": "diagnostic-tools",
  "reported": "2026-12-24",
  "updated": "2026-12-27",
  "status": "observed",
  "keywords": [
    "MSVC",
    "Windows SDK",
    "UCRT",
    "wchar.h",
    "COFF",
    "COMDAT",
    "selectany"
  ]
}
-->
# An SDK header can introduce an unexpected external definition into a COFF object

## Problem
A compile-only COFF object contained an external data definition not written explicitly in the translation unit. A restrictive object validator rejected the artifact despite the compiler producing it.

## Environment
Windows x64, MSVC 14.52 and Windows SDK 10.0.26100.0; static inspection of the resulting AMD64 object and installed SDK header.

## Evidence
The 5,453-byte object contained `_Avx2WmemEnabledWeakValue`, a four-byte BSS COMDAT, and a corresponding alternatename directive. A later read-only review located the matching x64 branch in the installed UCRT `wchar.h` at lines 206–215, with `__declspec(selectany)` and `#pragma comment(linker, ...)`. The header's full-content digest matched the previous static measurement.

## Explanation
The installed header supplied the data definition and matching linker directive. Microsoft documents `selectany` for COMDAT data definitions and `comment(linker, ...)` for placing linker options in an object. The matching installed source and object provide provenance evidence for this symbol, not for unrelated process activity.

## Response
Inspect the exact SDK header/version and object symbol/section records before blaming the compiler or the source authored by the application developer. Preserve the rejected object and the distinction between compile success and artifact acceptance. The subsequent work used narrower data-only references; the original object was not accepted or linked.

## Limits
Not a standalone reproducer across compiler or SDK versions and not a recommendation to manipulate headers or object files. The cited documentation explains the general language mechanisms; the exact internal symbol is a version-specific observation, not a public API contract.

## References
- [Microsoft Learn: selectany](https://learn.microsoft.com/en-us/cpp/cpp/selectany?view=msvc-170)
- [Microsoft Learn: comment pragma](https://learn.microsoft.com/en-us/cpp/preprocessor/comment-c-cpp)
- [Microsoft Learn: PE/COFF format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format/)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
