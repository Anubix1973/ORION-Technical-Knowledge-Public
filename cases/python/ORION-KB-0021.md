<!-- orion-meta
{
  "id": "ORION-KB-0021",
  "category": "python",
  "reported": "2026-12-25",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "Python",
    "name rebinding",
    "truthiness",
    "boolean",
    "dictionary",
    "regression test"
  ]
}
-->
# Rebinding a boolean to a dictionary can misclassify simulated results as native

## Problem
A diagnostic routine accepted a boolean indicating whether the run was native or simulated. A regression made simulated observations receive the native label even when the caller supplied False.

## Environment
Python model tests for a Windows diagnostic, with independent review of the affected source. CPython 3.13.17 x64 was used in a separate later read-only native observation.

## Evidence
The previous complete-model test failed on the new routine. A tuple assignment had reused the boolean parameter name for a nonempty identity dictionary. A narrow rename changed six occurrences, separating the payload from the flag. All nine targeted tests passed, including explicit False and True classification cases with simulated identity dictionaries.

## Explanation
Python assignment rebinds a name; a nonempty dictionary is truthy. The final classification used the overwritten parameter instead of the original mode. This is a local name-rebinding error rather than a failure of Python's boolean type.

## Response
Keep the mode flag and returned data in separate names. Assert both positive and negative mode classifications through the completed result, not just individual capture functions. The narrow change corrected the model without changing the observation logic. The later native observation was a distinct authorized verification.

## Limits
The targeted True case was a simulated platform test, not itself proof of Windows behavior. A classification field alone never establishes provenance of the underlying data. No claim is made about detecting every name-rebinding defect automatically.

## References
- [Python language reference: execution model and binding of names](https://docs.python.org/3/reference/executionmodel.html)
- [Python documentation: truth value testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
