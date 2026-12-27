# ORION Technical Knowledge — maintenance protocol

These instructions apply to human and automated contributors. Read this file before changing the archive.

## One experience, one case

1. Collect the user's actual observations and relevant evidence in a private working area, outside this repository. Do not copy entire logs, project directories or historical archives here.
2. Check INDEX.md and related cases. Extend an existing case if the same phenomenon is already covered. Preserve its ID and original report date.
3. Select the most specific existing category. Assign the next unused ORION-KB-NNNN identifier only for a new case; never reuse an identifier.
4. Draft one English Markdown case using templates/case.md. Include exact versions and meaningful measurements where releasable. Distinguish observation, hypothesis and verified cause; state whether a workaround was tested, simulated or merely proposed. Do not invent evidence or conduct additional operational tests without authorization.
5. Before any remote write, inspect the entire proposed change, including metadata, links, filenames, code snippets and commit messages. Omit passwords, secrets, cookies, tokens, private URLs, local paths/usernames, hostnames, identifying hardware/network addresses, personal information, internal topology and security-sensitive implementation or configuration details. Use minimal synthetic examples where necessary. Never commit raw source material to Git history. Do not include material without permission to share it.
6. Review technical accuracy, novelty and usefulness. If evidence, scope, redaction or sharing permission is uncertain, stop; keep the draft outside the repository and ask the owner.
7. Regenerate the indexes with `python tools/rebuild_index.py` and verify with `python tools/rebuild_index.py --check`. The Markdown cases are authoritative; do not hand-edit generated indexes. Inspect the complete diff.
8. Report the case ID, category, summary, evidence status and proposed change to the owner. Unless the owner has authorized the exact write or a clearly scoped publication policy, wait for approval. A public branch, issue or pull request is also a publication. Do not change visibility, permissions, automation, unrelated files or existing records without authorization.

## Scope of this repository

This is a technical knowledge collection, not a deployment system. It never needs a connection to a contributor's operational system. It has no scheduled tasks, credentials or background publishing service.

Public case revisions should preserve attribution, limitations, and the difference between reproduced facts and inferences. Use the existing case's public links or appropriate source references; private evidence remains in its original private archive. Disclose AI-assisted drafting where relevant.

## Mandatory Git commit identity and privacy

Before creating or transferring any commit, verify the GitHub-provided noreply
address of the actual contributor and use it explicitly for both author and
committer when acting for that contributor. Use repository-local configuration
and explicit author/committer identity values; do not rely on global defaults,
web-interface defaults or the connected account's private email. Do not
misattribute another person's work. If author and committer are different,
verify both identities independently and preserve appropriate attribution.

Inspect the raw Git commit object before any push: both email fields must match
the corresponding verified noreply identities. Check the commit message,
intended files and any new reachable history or tag metadata for sensitive
information. Push only the exact verified objects to the approved repository
and branch. After the push, reread the remote raw commit objects and verify
their IDs, both identities and the intended change. If any identity or result
is unavailable, ambiguous or different, stop without publishing or retrying;
report the issue and obtain the owner's approval for a separate remediation.
Never rewrite existing history or change repository visibility implicitly.
