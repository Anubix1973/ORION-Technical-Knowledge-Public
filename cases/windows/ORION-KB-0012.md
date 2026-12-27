<!-- orion-meta
{
  "id": "ORION-KB-0012",
  "category": "windows",
  "reported": "2026-12-25",
  "updated": "2026-12-27",
  "status": "observed",
  "keywords": [
    "NTFS",
    "hard links",
    "WinSxS",
    "st_nlink",
    "FILE_ID_INFO",
    "file identity"
  ]
}
-->
# A Windows component can legitimately have more than one NTFS hard link

## Problem
A read-only component diagnostic classified a regular Windows executable as an invalid file because it required exactly one hard link.

## Environment
Windows 11 x64, NTFS and CPython 3.13.17 x64; local read-only diagnostic without elevation.

## Evidence
Four checks on one sample showed a nonzero file identifier, regular-file mode and acceptable size; the sole mismatch was `st_nlink = 2` versus an expected value of 1. A separate local observation enumerated two names for `conhost.exe`, one in System32 and one in WinSxS. Before/after enumeration agreed and all 12 native identity samples matched on volume and file identifier. A whole-file SHA-256 was measured.

## Explanation
Microsoft documents hard linking between the component store and operating-system locations. Multiple directory names can refer to one file on the same volume; a link count of two is not by itself evidence of tampering.

## Response
Report each predicate separately. For a read-only investigation, enumerate names using the documented file APIs and compare volume plus file identifiers, rather than assuming equal filenames or equal sizes prove identity. The observation confirmed the link topology in this sample without changing the prior single-link acceptance rule.

## Limits
Identity and observed link count do not prove digital provenance, signature validity or whole-file integrity against an independent trusted reference. No signature or revocation check was performed. Do not relax hard-link restrictions for arbitrary artifacts or alter the component store.

## References
- [Microsoft Learn: Determine the Actual Size of the WinSxS Folder](https://learn.microsoft.com/windows-hardware/manufacture/desktop/determine-the-actual-size-of-the-winsxs-folder?view=windows-11)
- [Microsoft Learn: FindFirstFileNameW](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-findfirstfilenamew)
- [Microsoft Learn: FILE_ID_INFO](https://learn.microsoft.com/en-us/windows/win32/api/winbase/ns-winbase-file_id_info)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
