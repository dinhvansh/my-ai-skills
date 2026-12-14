# Document governance and maintenance

## Inventory and naming
Use existing project docs structure. If absent, use docs/ with the eight phase directories, index, source map and decision log. Document inventory columns: document_id, title, phase, path, owner_role, version, status, source_refs, reviewed_at, review_due, applicable, reason, supersedes. Use stable IDs and relative links; keep filenames predictable. CSV register metadata belongs in inventory rather than fake data rows.

## Evidence and statuses
Label claims as PROPOSED, CONFIRMED_REQUIREMENT, IMPLEMENTED, VERIFIED, UNCONFIRMED or N/A. Distinguish DRAFT, IN_REVIEW, APPROVED and SUPERSEDED document lifecycle states. An approval requires an identified authority and recorded source; never infer it. When docs contradict code, show intended and actual behavior, source references, impact and decision needed. When sources disagree, record conflict rather than fabricate reconciliation.

## Change control
Inspect Git status, HEAD, upstream and current docs. Make small traceable updates on the appropriate branch; do not replace unrelated edits. Link changed behavior to requirement, ADR, tests, PR and release. Update affected documents together. Archive superseded versions with date and reason; avoid duplicate authoritative sources. Review changes for private data, keys, tokens, passwords, connection strings and confidential records before commit. Do not transfer project data to a public skill library.

## Document quality
Audience-specific writing, defined terminology, consistent IDs, correct dates/units, usable tables and diagrams, accessibility, accurate links, reproducible commands and explicit assumptions. Ensure user instructions match real UI, permissions and behavior. Record what is not tested. For generated deliverables include README/index and a gap register; use requested language and formats.
