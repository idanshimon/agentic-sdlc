## ADDED Requirements

### Requirement: The resolver gate MUST show decisions already recorded on the server
The resolver gate MUST render decisions recorded on the run, including ones made before a page reload and ones made by the agent, and MUST mark agent precedent reuse distinctly from human decisions.

#### Scenario: Agent reused a ruling
- **GIVEN** a run whose card was auto-resolved from precedent
- **WHEN** the run page loads
- **THEN** the card shows "agent reused a past ruling" with the reused resolution text
