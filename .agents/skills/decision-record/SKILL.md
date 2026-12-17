---
name: decision-record
description: >-
  Use this skill whenever an architectural, stack, security, integration, or tooling
  decision is proposed, ratified, or superseded in Trace2Table.
---

# Trace2Table Decision & Memory Synchronization

## Steps

1. **Inspect Existing Records:**
   Read `DECISIONS.md` and `MEMORIES.md` to confirm whether an existing ADR already governs the topic.

2. **Never Silently Overwrite Decisions:**
   - If a choice is unresolved or requires human input, record it as `Pending` or `Proposed` with clear options and trade-offs.
   - If an `Accepted` ADR must change, keep the original record intact, mark its status `Superseded by ADR-XXXX`, and add the new ADR.

3. **Update `MEMORIES.md`:**
   Move newly verified outcomes from *Pending Decisions* or *Working Assumptions* into *Verified Facts* with the verification date.
