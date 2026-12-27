<!-- orion-meta
{
  "id": "ORION-KB-0024",
  "category": "software-engineering",
  "reported": "2026-12-26",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "line endings",
    "CRLF",
    "LF",
    "binary patch",
    "reverse comparison",
    "encoding"
  ]
}
-->
# Mixed CRLF and LF line endings can defeat a byte-preserving patch

## Problem
A preparation script assumed a source file used homogeneous line terminators. Its assertion stopped before creating the candidate when that assumption proved false.

## Environment
Windows-based source maintenance with a Python preparation tool, a separately preserved baseline and a staged candidate. Functional tests used Python 3.13 in isolated mode.

## Evidence
The original contained one CRLF terminator and 59 LF terminators. The first preparation stopped before creating the candidate. A narrow patch preserved unaffected bytes and the original mixed terminators; reversing the intended replacements yielded a byte-identical copy of the baseline. Five targeted functional laboratory tests passed after preparation.

## Explanation
The patch generator assumed a uniform newline convention, whereas the source contained two conventions. This was an incorrect preparation assumption, not evidence that the original source was defective.

## Response
For changes that must preserve bytes outside a defined edit, inspect raw encoding and newline bytes before applying the replacement. Validate the complete forward difference and the inverse comparison against the original. The corrected preparation used byte-preserving edits instead of automatic global normalization.

## Limits
Mixed newlines are not necessarily desirable in a new project; deliberate normalization may be appropriate under a separately reviewed change. Git text attributes may convert line endings, so distinguish working-tree bytes from repository blobs. The historical inverse comparison validates this patch, not all general editing or rollback scenarios.

## References
- [Git documentation: gitattributes, text and eol conversion](https://git-scm.com/docs/gitattributes)
- [Python documentation: pathlib binary reads and writes](https://docs.python.org/3.13/library/pathlib.html)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
