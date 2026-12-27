<!-- orion-meta
{
  "id": "ORION-KB-0010",
  "category": "windows",
  "reported": "2026-12-24",
  "updated": "2026-12-27",
  "status": "observed",
  "keywords": [
    "Windows Job Objects",
    "MSVC",
    "cl.exe",
    "vctip.exe",
    "process lifetime"
  ]
}
-->
# A Windows Job can remain populated after a compiler exits successfully

## Problem
A compile-only wrapper saw its root compiler process exit with code zero, but could not report that its associated Windows Job had drained naturally.

## Environment
Windows 11 x64, MSVC 14.52.37025 in the identified sample, and contained compile-only laboratory runs. Separate inert parent/child fixtures were used to validate lifecycle observations.

## Evidence
Three archived runs recorded a peak/total of three associated processes and root exit zero, followed by a drain timeout. In one run `vctip.exe` was identified in the toolchain directory and sampled still present 119.779 seconds after the root exited. The identity of earlier residual processes was not established. The independent inert Job fixture passed 17/17 native checks.

## Explanation
Root process completion and Job membership are distinct. The retained process was identified in one observation, but why it remained alive, its exact role and the effects of interrupting it were not demonstrated.

## Response
Track root status and associated-process accounting separately, identify observations using process identity rather than a PID alone, and preserve the last reliable sample when the deadline expires. An aggregate timeout does not negate the root's exit code, and that exit code does not prove complete cleanup. Inert native fixtures supported this distinction.

## Limits
No claim that `vctip.exe` is always present, telemetry-only, safe to terminate, or responsible for other runs. No forced accessory-termination remedy was qualified. This is not a recommendation to change Visual Studio settings, kill external processes, or use Jobs as filesystem/network sandboxes.

## References
- [Microsoft Learn: Job Objects](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects)
- [Microsoft Learn: QueryInformationJobObject](https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-queryinformationjobobject)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
