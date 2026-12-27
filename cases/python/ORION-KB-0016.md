<!-- orion-meta
{
  "id": "ORION-KB-0016",
  "category": "python",
  "reported": "2026-12-22",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "Python",
    "multiprocessing",
    "Process.sentinel",
    "exitcode",
    "EOF",
    "IPC"
  ]
}
-->
# Worker process death and pipe EOF are independent IPC observations

## Problem
A parent waited for end-of-file on an IPC channel to recognize a dead worker. A worker-crash fixture failed because the failure was not recognized within the expected boundary.

## Environment
CPython 3.13.17 x64 in the native Windows loopback fixtures, and a separate Linux laboratory replay whose exact interpreter release is not established by the short report.

## Evidence
The first Windows suite stopped with 15 passes, one failed crash case and 16 cases not run. A Linux replay demonstrated delayed EOF up to the test's 30-second limit. After the correction, the 199-case laboratory suite and 43-case separate Windows fixture passed. The corrected Windows crash case recorded failure detection after 8 ms of real time while reader/writer endpoints were still live without EOF.

## Explanation
Pipe endpoint lifetime and owned-process lifetime are distinct. Waiting for EOF alone can leave a parent unaware that the worker has exited. The exact handle lineage that explained the initial Windows behavior was not fully established.

## Response
Observe the owned worker's process completion separately, such as via the documented process sentinel/exit status, and keep EOF as an independent channel observation. The tested change reports the failure without having to wait for pipe closure. Distinguish a failed worker from pending channel data and do not accept incomplete results as completed work.

## Limits
This finding is scoped to the isolated Python fixtures. It does not show why every pipe remains open, qualify all start methods, or justify terminating unrelated processes. The initial failure is retained, and the 16 unrun cases were not counted as passes.

## References
- [Python documentation: multiprocessing Process.sentinel, exitcode and connection.wait](https://docs.python.org/3.13/library/multiprocessing.html)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
