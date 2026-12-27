<!-- orion-meta
{
  "id": "ORION-KB-0022",
  "category": "software-engineering",
  "reported": "2026-12-25",
  "updated": "2026-12-27",
  "status": "reproduced",
  "keywords": [
    "file inventory",
    "manifest",
    "directory snapshot",
    "test oracle",
    "set equality"
  ]
}
-->
# Two identical directory snapshots do not establish expected membership

## Problem
A finalization checker compared two successive directory inventories and accepted equality as sufficient evidence that the output contained exactly the intended files.

## Environment
An isolated Python laboratory fixture with generated output directories, deterministic manifests and model checks; no new native execution for the targeted correction.

## Evidence
The first candidate passed seven tests, but static review found that an unexpected file present in both inventories would also satisfy equality. The correction introduced an independently specified expected inventory of 83 files and 51 directories for the fixture. Eight targeted checks passed, including stable extra file, extra directory, missing required output and modified payload cases; independent review reproduced the result.

## Explanation
Snapshot-to-snapshot equality proves consistency relative to those observations, not correctness relative to an independent expected set. A stable unexpected member is a counterexample.

## Response
Compare actual membership against an independently derived expected inventory and validate relevant content separately. Use repeated snapshots as a complementary stability check, not as the only oracle. The corrected model preserved the original failure and rejected the targeted negative cases.

## Limits
The model did not qualify every native filesystem race or prove that unchanged snapshots imply continuous stability. Manifest membership must be derived from an appropriate trusted specification; it is not a universal proof of file integrity or provenance.

## References
- [Python documentation: pathlib directory iteration and filesystem paths (background)](https://docs.python.org/3.13/library/pathlib.html)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
