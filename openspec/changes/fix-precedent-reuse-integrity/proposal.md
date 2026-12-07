# Fix precedent reuse integrity

## Why
Live runs on 2026-12-07 showed the learning loop did not do what it claims:
- HYBRID / above-threshold reuse applied the card's recommended option, not the human ruling it matched, so a human override was reverted on the next run.
- Auto-decisions did not record which precedent they reused (`precedent_id` empty), so Lineage showed no chains and the audit could not explain an agent decision.
- The slot key was `class + prd_section`. The assessor returned `Requirements` for every card, so different questions shared one key and the agent reused a ruling for the wrong question.
- Autopilot only honoured the immovable floor (PHI, auth). Classes a team added through `HARD_GATE_CLASSES` could still be auto-resolved, against the config contract.
- The resolver gate showed only decisions made in the current page session, so after a reload, or when the agent resolved a card, every card read "recommended ready".

## What changes
- Reuse applies the precedent's resolution text and records `precedent_id` and `precedent_refs` on the ledger entry.
- The slot key includes the normalized verbatim PRD quote.
- Autopilot skips every class in `HARD_GATE_CLASSES` (floor plus team extensions).
- The resolver gate renders server-recorded decisions and marks agent reuse.

## Impact
- Code: `apps/orchestrator/main.py`, `apps/orchestrator/_pipeline_stages.py`, `apps/ledger-insights-ui/src/components/domain/resolver-gate.tsx`, `src/app/runs/[runId]/page.tsx`, `src/lib/types.ts`.
- Data: precedents keyed with the old hash are no longer matched. This is intended; old keys were ambiguous.
- Tests: `test_hybrid_precedent_reuse.py` (4), `test_slot_key_stability.py` (+2), `resolver-gate.test.ts` (+1).
