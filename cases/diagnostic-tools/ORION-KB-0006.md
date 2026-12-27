<!-- orion-meta
{
  "id": "ORION-KB-0006",
  "category": "diagnostic-tools",
  "reported": "2026-12-24",
  "updated": "2026-12-27",
  "status": "reproduced",
  "keywords": [
    "MSVC",
    "sourceDependencies",
    "JSON",
    "dependencies",
    "duplicates"
  ]
}
-->
# MSVC source dependency reports can contain repeated file paths

## Problem
A dependency-report parser treated the number of listed includes as the number of unique files, so the two counts appeared inconsistent.

## Environment
MSVC 14.52, Windows x64; `/sourceDependencies` output associated with a compile-only object, inspected retrospectively. No new build was required.

## Evidence
The archived report contained 168 dependency occurrences but 139 unique paths. A synthetic mapping reproduced those cardinalities. The affected dependency/COFF group had 17 targeted regression checks in a 39-test new-regression suite; all passed.

## Explanation
Repeated occurrences of a path are compatible with the observed report. Counting occurrences and counting distinct resolved paths answer different questions. Their difference does not by itself establish an omitted or altered dependency.

## Response
Validate every reported occurrence, preserve the original report with order and duplication, and derive a separate distinct-path view for inventory purposes. Check paths against the intended toolchain context. Treat malformed or missing records as distinct diagnostics.

## Limits
The report establishes the behavior of one compiler/version and translation unit. It is not a universal uniqueness contract, complete transitive dependency proof, or a claim that every MSVC version reports duplicates. The correction was tested on a replay/model, not a fresh compile.

## References
- [Microsoft Learn: /sourceDependencies](https://learn.microsoft.com/en-us/cpp/build/reference/sourcedependencies?view=msvc-170)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
