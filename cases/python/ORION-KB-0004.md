<!-- orion-meta
{
  "id": "ORION-KB-0004",
  "category": "python",
  "reported": "2026-12-24",
  "updated": "2026-12-27",
  "status": "observed",
  "keywords": [
    "CPython",
    "Windows",
    "os.lstat",
    "os.fstat",
    "st_mode",
    "executable bits"
  ]
}
-->
# Windows CPython can synthesize different executable mode bits for path and descriptor views

## Problem
An integrity diagnostic compared `lstat(path).st_mode` directly with `fstat(fd).st_mode` and rejected a regular executable.

## Environment
Native Windows 11 x64 on NTFS, CPython 3.13.17 x64. Read-only observations of regular `.exe` files.

## Evidence
The path view returned decimal 33279 (`0o100777`) and the descriptor view 33206 (`0o100666`), differing by `0o111`. A later read-only observation of another Windows executable returned the same pair; 16 path-side and 12 descriptor-side samples were internally consistent for the relevant mode values. The latter observation also checked file identity.

## Explanation
The versioned CPython source adds execute bits based on the filename suffix in the Windows path-stat handling for `.exe`, `.bat`, `.cmd` and `.com`. Descriptor stat obtains its ordinary mode from file attributes, without that filename-based addition. This explains why the observed values are compatible with one file. It is not proof of the complete historical cause of the first rejected sample.

## Response
A version-specific comparison was designed to check each view against its own expected mode while retaining identity and content checks, rather than ignoring execute bits globally. The related laboratory suite passed 65/65 tests, including earlier regressions; the later observation was consistent with the distinction. This is a diagnostic-design response, not an upstream CPython patch.

## Limits
Not a standalone reproducer across all suffixes, Windows versions, filesystems, reparse points, or Python releases. These synthetic POSIX-like bits are not an evaluation of effective Windows access rights. This case is distinct from the timestamp finding in ORION-KB-0001.

## References
- [CPython v3.13.17: path-side executable suffix handling](https://github.com/python/cpython/blob/v3.13.17/Modules/posixmodule.c#L1970-L1994)
- [CPython v3.13.17: attributes_to_mode and _Py_attribute_data_to_stat](https://github.com/python/cpython/blob/v3.13.17/Python/fileutils.c#L1104-L1145)
- [CPython v3.13.17: descriptor stat](https://github.com/python/cpython/blob/v3.13.17/Python/fileutils.c#L1300-L1309)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
