<!-- orion-meta
{
  "id": "ORION-KB-0019",
  "category": "diagnostic-tools",
  "reported": "2026-12-25",
  "updated": "2026-12-27",
  "status": "reproduced",
  "keywords": [
    "ctypes",
    "ABI",
    "sizeof",
    "alignment",
    "WCHAR",
    "CATALOG_INFO"
  ]
}
-->
# Equal structure sizeof can conceal an incorrect ctypes array length

## Problem
A static foreign-function interface check compared structure sizes, yet an incorrect array length produced the same total `sizeof` as the expected layout due to trailing padding.

## Environment
Python ctypes and an x64 Windows ABI model. A separate preceding native ABI comparison used Windows SDK 10.0.26100.0, MSVC 14.52 and CPython 3.13.17 x64.

## Evidence
The separate native ABI reference compared 107 compiled C and Python values successfully. In the later static `CATALOG_INFO` model, the expected layout size was 524 bytes, including an array expected to hold 260 two-byte wide characters. A declaration using 259 elements could produce the same total size. The first check suite recorded 9/10; the corrected static suite passed 11/11. Independent review rejected 258 and 259 elements and accepted 260.

## Explanation
Tail padding can round distinct field extents to the same aligned structure size. Therefore total size alone can miss an incorrect array field declaration. The C reference and static array example are distinct qualification stages, not one native catalog-API execution.

## Response
The corrected model checked the field element type, element count, array byte extent, alignment and offsets, as well as total size. Use an independent C-header ABI reference on the intended architecture wherever feasible. Microsoft documents `CATALOG_INFO` using `WCHAR wszCatalogFile[MAX_PATH]`.

## Limits
The 259/260 regression was reproduced in a static model and independently reviewed; the actual catalog API was not invoked. No native signature verification, trust or offline behavior is established. The 107/107 native result belongs only to its own earlier binding/reference set.

## References
- [Microsoft Learn: CATALOG_INFO declaration](https://learn.microsoft.com/en-us/windows/win32/api/mscat/ns-mscat-catalog_info)
- [Python documentation: ctypes arrays, structures, alignment and sizeof](https://docs.python.org/3.13/library/ctypes.html)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
