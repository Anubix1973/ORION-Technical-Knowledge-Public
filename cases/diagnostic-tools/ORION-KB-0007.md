<!-- orion-meta
{
  "id": "ORION-KB-0007",
  "category": "diagnostic-tools",
  "reported": "2026-12-24",
  "updated": "2026-12-27",
  "status": "reproduced",
  "keywords": [
    "COFF",
    "MSVC",
    ".drectve",
    "padding",
    "object parser"
  ]
}
-->
# A nonempty COFF directive section can contain only whitespace

## Problem
A compile-only object validation tool treated the mere presence of bytes in `.drectve` as evidence that the object requested linker actions.

## Environment
MSVC 14.52 on Windows x64; archived AMD64 COFF objects from a data-only test. The objects were inspected, not linked or executed.

## Evidence
One observed directive payload was exactly three ASCII spaces (`20 20 20` in hexadecimal). A separate replay of the archived form distinguished it from textual directives. A group of 17 dependency/COFF checks was included in 39 new targeted laboratory regressions that passed.

## Explanation
The COFF specification identifies `.drectve` as text containing linker options. A three-space payload contains no option tokens. It is an observed representation from this compiler, not a specification of all possible padding.

## Response
The restricted parser was revised to distinguish the exact observed whitespace form from active directive text. Preserve the raw section bytes and interpret them according to their documented syntax rather than relying solely on section length.

## Limits
This does not imply that arbitrary nonempty directives are harmless. Other whitespace encodings, tokens, flags, compiler releases and linking behavior were not established by this sample. No general-purpose linker parser or object safety guarantee was validated.

## References
- [Microsoft Learn: PE/COFF format, directive section](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format/)

Original observations and test records are retained in a private evidence archive. Raw logs and private references are omitted. Drafting assisted by AI.
