<!-- orion-meta
{
  "id": "ORION-KB-0015",
  "category": "diagnostic-tools",
  "reported": "2026-12-21",
  "updated": "2026-12-27",
  "status": "verified-fix",
  "keywords": [
    "curl",
    "Schannel",
    "--no-sessionid",
    "exit code 2",
    "loopback",
    "CLI options"
  ]
}
-->
# curl unknown option can look like a TLS listener timeout

## Problem
A local TLS fixture timed out while waiting for the client to connect. The client never reached the listener, so the apparent timeout was not evidence of a TLS handshake failure.

## Environment
Windows curl 8.23.0 with the Schannel backend; a Python 3.13.17 TLS loopback fixture. An earlier prerequisite failure involving a missing openssl executable was kept separate.

## Evidence
The instrumented attempt ended with curl exit code 2 in 41 ms, before a TCP connection was accepted. An offline argument check reproduced rejection of `--no-ssl-sessionid`. Changing it to documented `--no-sessionid` made the parser checks pass for three invocation forms without a URL. Ten offline checks and five subsequent isolated loopback cases passed.

## Explanation
The command line used an option name unsupported by the installed curl binary. The listener timed out because the client aborted before connecting. The documented session-ID-cache option name was different.

## Response
Validate command arguments against the actual installed tool before launching a network fixture. Record process exit and connection/handshake milestones separately so a pre-connection failure does not become a misleading TLS diagnosis. Correct only the unsupported option; keep normal certificate checks and other test conditions unchanged.

## Limits
The loopback result does not qualify remote networking, a particular TLS provider's session-cache behavior under all configurations, or authentication to a real service. The online curl manual tracks current versions; check the version actually deployed.

## References
- [curl official manual: --no-sessionid and exit codes](https://curl.se/docs/manpage.html)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
