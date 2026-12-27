<!-- orion-meta
{
  "id": "ORION-KB-0002",
  "category": "python",
  "reported": "2026-12-25",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": ["Python", "isolated mode", "-I", "-B", "ModuleNotFoundError", "sys.path", "bootstrap", "test runner"]
}
-->
# Python isolated mode: a script can fail to import a sibling module

## Problem
A regression suite launched with `python -I -B` stopped at a top-level import of a sibling test module. The failure occurred before test execution; it was a runner initialization error, not a result of any functional test.

## Environment
Python 3 in an isolated, non-Windows laboratory environment, running a file-based unittest runner with a local helper module. The archived run reports do not establish the exact interpreter release. The original observation and correction were recorded on 25 December 2026.

## Evidence
The first launch raised `ModuleNotFoundError` on line 4 of the runner while importing the local test module: zero tests ran. The module was present in the same directory as the runner. The original failure report was retained.

After a runner-only bootstrap correction, all 12 targeted model tests passed in 3.501 seconds. An independent review of the corrected archived candidate reproduced 12/12 passing tests in 2.951 seconds (exit code 0). All other source files were byte-identical to the failed candidate. These are historical results, not new executions.

## Explanation
Python isolated mode (`-I`) excludes the script directory from the automatically initialized module search path. A direct sibling import that relies on that directory can therefore fail even when the file is present. The observed failure and the narrowly scoped correction support this diagnosis. `-B` disables writing bytecode cache files; it was retained and was not identified as the cause.

## Response
Retain `-I -B` and explicitly add only the trusted runner directory to the process-local import search path before importing the sibling module. In the archived fix, a laboratory-only guard was also added before inserting the resolved directory; the helper module retained its existing restrictions. The isolated invocation and all functional sources remained unchanged.

The essential path operation, shown as a minimal illustrative fragment rather than a separately tested reproducer, is:

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# Import the intended local test helper after this step.
```

Only use this pattern for a controlled, trusted runner directory. Adding a directory to the front of `sys.path` changes import precedence; it is not equivalent to keeping that directory excluded, and it can shadow other modules. Do not add a broad working directory, untrusted paths or a global environment change. Report an import-time failure separately from functional test failures.

## Limits
The verified fix applies to the specific laboratory runner and its 12 targeted model tests. It does not establish a general Python import bug, guarantee safe import resolution for arbitrary directories, or qualify native Windows behavior. No standalone minimal reproduction or cross-version matrix was run. A package-based entry point or other layout may require a different solution.

## References
- [Python documentation: Command line and environment](https://docs.python.org/3/using/cmdline.html) (options `-I` and `-B`).

Original laboratory failure report, runner-only source diff, corrected test report and independent review are retained in a private evidence archive. Raw logs, project identifiers and private links are deliberately omitted.

Based on archived observations and test results; drafting assisted by AI.
