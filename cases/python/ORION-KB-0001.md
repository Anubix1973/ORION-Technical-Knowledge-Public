<!-- orion-meta
{
  "id": "ORION-KB-0001",
  "category": "python",
  "reported": "2026-12-27",
  "updated": "2026-12-27",
  "status": "observed",
  "keywords": ["CPython", "Windows", "os.lstat", "os.fstat", "st_ctime_ns", "st_birthtime", "ChangeTime", "file metadata"]
}
-->
# Windows CPython: path and descriptor views can disagree on st_ctime_ns

## Problem
Comparing metadata from a path and an open file descriptor can report a timestamp mismatch even when both refer to the same file. A file-integrity diagnostic can therefore misinterpret the discrepancy.

## Environment
Native Windows 11 x64, CPython 3.13.17 x64. Read-only observation of a regular Windows executable.

## Evidence
File identity was cross-checked. Modification and birth timestamps agreed between the views; 28 samples (16 path-side and 12 descriptor-side) were internally consistent for the relevant timestamps. The path-side `lstat(path).st_ctime_ns` equalled the birth time, whereas the descriptor-side `fstat(fd).st_ctime_ns` differed by 269110583869600 ns.

The date in the catalog is the date the observation was publicly reported.

## Explanation
The versioned CPython source shows a compatibility substitution in `win32_xstat` and a ChangeTime assignment in `_Py_attribute_data_to_stat`. That difference is consistent with the observed values. This case is an additional observation in a different release from the original issue reporter's.

## Response
In the LAB diagnostic comparison, the path and descriptor views were kept separate instead of widening a numeric tolerance. This describes the diagnostic design response, not an upstream CPython fix.

## Limits
This is not a run of the minimal reproducer in the referenced issue. No conclusions are drawn about newer releases, backports, other file systems or universal equivalence of file metadata. Identity must not be inferred from timestamps alone.

## References
- [CPython issue #157671 — public discussion and original reproduction](https://github.com/python/cpython/issues/157671)
- [Anubix1973's observation in that discussion](https://github.com/python/cpython/issues/157671#issuecomment-8114242415)
- [CPython v3.13.17: win32_xstat](https://github.com/python/cpython/blob/v3.13.17/Modules/posixmodule.c#L2218-L2228)
- [CPython v3.13.17: _Py_attribute_data_to_stat](https://github.com/python/cpython/blob/v3.13.17/Python/fileutils.c#L1134-L1145)

Based on the public report and its cited measurements; drafting assisted by AI.
