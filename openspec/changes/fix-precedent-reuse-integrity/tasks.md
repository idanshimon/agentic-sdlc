## 1. Orchestrator
- [x] 1.1 Reuse the precedent's resolution, not the recommended option
- [x] 1.2 Record precedent_id / precedent_refs on auto-decisions
- [x] 1.3 Autopilot honours HARD_GATE_CLASSES, not only the floor
- [x] 1.4 Slot key includes the normalized verbatim PRD quote
## 2. UI
- [x] 2.1 Resolver gate shows server-recorded decisions and agent reuse
## 3. Verification
- [x] 3.1 Unit tests (orchestrator 716 pass, UI 235 pass)
- [x] 3.2 Live: manual run override (P99) reused by next hybrid run, with precedent link in the ledger
- [x] 3.3 Live: Lineage shows chains after the fix
- [x] 3.4 Live: HARD_GATE_CLASSES=sla-binding stops the SLA card despite an existing precedent
- [ ] 3.5 Merge PR #18 once required checks run (Actions not triggering on PRs since 2026-10-24)
