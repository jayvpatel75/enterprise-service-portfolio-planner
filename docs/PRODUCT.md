# Product brief and requirements

## Problem hypothesis
In a fictional university, customers struggle to choose among collaboration tools while service owners lack a consistent view of adoption, entitlement use, and readiness for change. This is a hypothesis for a case study, not a research finding.

## Customers and service definition
Faculty need collaboration with clear data-handling boundaries; staff need reliable onboarding and support; researchers need transparent deployment and database options. IT service owners need a catalog containing customer outcome, eligibility, owner, request path, support boundary, data classification, entitlement, lifecycle state, and success measure.

Example product: collaboration onboarding service. Outcome: eligible staff can choose an approved collaboration pattern, understand access and retention, and find support. Scope: documented onboarding and adoption measurement. Excludes tenant administration, clinical workflows, PHI processing, and contractual interpretation.

## Discovery plan, not completed interviews
Interview faculty, staff, accessibility representatives, service owners, help desk, engineers, security, privacy, legal and procurement. Ask which task fails, how often, who is excluded, what workaround exists, what data is handled, and how success would be measured. Capture consented notes, anonymize them, and validate the problem before selecting a vendor feature.

## MVP requirements and acceptance criteria
- R1: calculate adoption and utilization with explicit denominators; show N/A for zero populations and reject impossible counts.
- R2: expose annual recurring license cost plus annual support; distinguish inactive exposure from realizable savings.
- R3: rank backlog assumptions using documented RICE inputs; deterministic ordering on ties.
- R4: require all four governance statuses approved for planning eligibility; scores cannot bypass review.
- R5: export JSON plus escaped, self-contained HTML; no external requests or credentials.
- R6: reject duplicate IDs, unknown service references, invalid statuses, and nonfinite numbers before producing new output.

## Success measures
Prototype verification: correct calculations, gate enforcement, reproducibility, and rejection of invalid data. Proposed real pilot measures: 30-day eligible-user adoption, activated-to-assigned utilization, onboarding completion, support tickets per active user, satisfaction with sample size, and cost per active user. No real baseline or target achievement exists.

## Alternatives and tradeoffs
Spreadsheet: quick to edit but formulas and gate rules can drift. Existing service-management platform: better ownership/workflows but requires access and configuration. This offline Python prototype: transparent and easy to inspect, with no live synchronization or multi-user history. These are design tradeoffs, not a current vendor market evaluation.
