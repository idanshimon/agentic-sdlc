## ADDED Requirements

### Requirement: Reuse MUST apply the human ruling it matched
When an autopilot decision reuses a precedent, the system MUST apply the precedent's resolution text, not the card's recommended option.

#### Scenario: Human override is carried forward
- **GIVEN** a human chose their own resolution on an earlier run for the same team, class and slot
- **WHEN** a later HYBRID run auto-resolves that card from precedent
- **THEN** the auto-decision resolution text equals the human's resolution text

### Requirement: Every reuse MUST record its precedent
An auto-decision that reuses a precedent MUST record `precedent_id` and include it in `precedent_refs` on its ledger entry.

#### Scenario: Lineage can draw the edge
- **WHEN** an auto-decision is written from precedent
- **THEN** its ledger entry carries the precedent's id in `precedent_id` and `precedent_refs`

### Requirement: The slot key MUST distinguish different questions in one section
The slot key MUST include the normalized verbatim PRD quote when the assessor provides one, in addition to class and section.

#### Scenario: Two questions, same class and section
- **GIVEN** two scope-resolution cards in section "Requirements" with different PRD quotes
- **THEN** their slot keys differ

#### Scenario: Same question across runs
- **GIVEN** the same PRD quote differing only in case and whitespace
- **THEN** the slot keys are equal

### Requirement: Autopilot MUST honour every hard-gate class
Autopilot MUST NOT auto-resolve a card whose class is in `HARD_GATE_CLASSES`, which is the immovable floor plus classes a team added.

#### Scenario: Team-added hard gate with an existing precedent
- **GIVEN** `HARD_GATE_CLASSES` includes `sla-binding` and a precedent exists
- **WHEN** a HYBRID run reaches an sla-binding card
- **THEN** the card is listed in autopilot overrides and waits for an explicit human decision
