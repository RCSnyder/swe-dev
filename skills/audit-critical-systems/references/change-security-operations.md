# Change Safety, Security, And Operations

<!-- toc:start -->
## Contents

- [Deployment, Rollout, And Rollback](#deployment-rollout-and-rollback)
- [Security, Abuse, And Compliance](#security-abuse-and-compliance)
- [Operability And Incident Response](#operability-and-incident-response)
- [Maintainability And Organizational Risk](#maintainability-and-organizational-risk)
<!-- toc:end -->

Audit detail for deployment, rollout, and rollback; security, abuse, and compliance; operability and incident response; and maintainability and organizational risk. Answer every "Ask:" list from evidence you inspect; record anything unresolved under Evidence Missing or Questions I Would Ask The Owner.

## Deployment, Rollout, And Rollback

### Safe Change Is A Core Feature

A 20-year system survives because changes are introduced safely.

### Rollout Patterns

Prefer:

- feature flags
- dark launch
- shadow mode
- canary rollout
- progressive delivery
- dual-run comparison
- read-only validation mode
- config effective dates
- emergency kill switches

### Rollback Questions

Ask:

- Can code roll back safely after schema changes?
- Can config roll back safely?
- Can rule versions roll back safely?
- Can modules be disabled?
- What happens to in-flight workflows?
- What happens to partially migrated data?
- What happens to events emitted by the new version?
- Can old consumers handle new messages?
- Can new consumers handle old messages?

### Config Rollout

Ask:

- Is config validated before activation?
- Can config be activated by effective date?
- Can config be staged?
- Can config be rolled back?
- Are config changes audited?
- Are config changes tied to tickets/approvals?
- Can config be tested against historical cases?

### Deployment Red Flags

- migrations require downtime
- rollback plan is “restore backup”
- new code and old code cannot coexist
- schema changes are irreversible
- feature flags are not audited
- kill switches do not exist
- in-flight workflows are ignored
- no canary metrics
- no pre-production replay
- no owner for emergency rollback

---

## Security, Abuse, And Compliance

### Security Is Part Of Correctness

In critical systems, unauthorized valid-looking operations are correctness failures.

### Threat Model Questions

Ask:

- Who can initiate commands?
- Who can approve changes?
- Who can override decisions?
- Who can change rules/config?
- Who can replay events?
- Who can modify audit records?
- Who can view sensitive data?
- What prevents privilege escalation?
- What prevents replay attacks?
- What prevents tampering?
- What prevents confused-deputy behavior?

### Authorization

Look for:

- explicit permission checks
- least privilege
- separation of duties
- approval workflows
- operator action logging
- scoped service identities
- no shared admin credentials
- no bypass paths in plugins/modules

### Audit Tamper Resistance

Ask:

- Are audit logs append-only?
- Can privileged users alter them?
- Are audit logs stored separately from mutable state?
- Are hashes/signatures/checksums used when appropriate?
- Are audit reads monitored?
- Is retention enforced?

### Privacy And Retention

Ask:

- What data is sensitive?
- What data is regulated?
- What data must be retained?
- What data must be deleted?
- How are audit obligations reconciled with deletion obligations?
- Are logs redacted?
- Are payloads encrypted?
- Are access patterns audited?

### Security Red Flags

- config changes bypass review
- admin tools mutate state without audit
- plugins can access secrets directly
- audit records can be edited
- operator overrides lack reason codes
- authorization is checked only at API edge
- internal calls assume trust
- idempotency keys are predictable and abusable
- PII is copied into logs/events unnecessarily
- dependencies run with excessive privileges

---

## Operability And Incident Response

### Can This Be Operated At 3 A.M.?

Ask:

- Who gets paged?
- What dashboard do they open?
- What tells them the blast radius?
- What safe action can they take?
- What action must they avoid?
- How do they know if the system is recovering?
- How do they escalate?
- How do they repair data?
- How do they communicate status?

### Operational Readiness Checklist

Look for:

- SLOs
- SLIs
- alert thresholds
- dashboards
- runbooks
- dependency maps
- on-call ownership
- escalation path
- repair tools
- reconciliation jobs
- dead-letter handling
- maintenance mode
- degraded mode
- kill switches
- capacity planning
- disaster recovery plan
- backup/restore drills
- incident review process

### SLOs

Ask:

- What is the availability target?
- What is the latency target?
- What is the correctness target?
- What is the reconciliation target?
- What is the recovery time objective?
- What is the recovery point objective?
- Are these measured?
- Are error budgets used?

### Manual Repair

Manual repair must be designed, not improvised.

Ask:

- What states can be manually repaired?
- Who can repair them?
- What validations still apply?
- Is repair audited?
- Are downstream systems notified?
- Can repairs be replayed?
- Can repair tools make things worse?

### Incident Review

Ask:

- Are incidents reviewed?
- Are action items tracked?
- Are repeated failures classified?
- Do incidents lead to tests?
- Do incidents lead to runbook changes?
- Do incidents update the architecture?

### Operability Red Flags

- only the original author can debug production
- no runbooks
- no safe repair tools
- operators use SQL directly
- alerts are noisy
- dashboards show uptime but not correctness
- dead-letter queues accumulate silently
- no reconciliation process
- no disaster recovery drills
- rollback is untested

---

## Maintainability And Organizational Risk

### Code That Only One Genius Can Maintain Is Fragile

A system may be technically brilliant and organizationally dangerous.

### Ownership Questions

Ask:

- Who owns the core?
- Who owns each module?
- Who reviews changes?
- Who approves rule/config changes?
- Who is on call?
- Who understands the failure modes?
- Who can onboard a new engineer?
- Who can operate it when the original author is unavailable?

### Documentation Requirements

Look for:

- architecture overview
- domain glossary
- invariant register
- state-transition diagram
- module authoring guide
- policy/rule authoring guide
- operational runbook
- migration guide
- rollback guide
- troubleshooting guide
- examples of common changes
- incident postmortems
- performance budget

### Onboarding Path

A mature system should provide:

- “hello world” module
- realistic extension example
- local test harness
- contract test suite
- sample configs
- decision replay tool
- state-machine diagram
- debugging guide
- known pitfalls

### Review Process

Ask:

- Are abstraction changes reviewed differently from feature changes?
- Are compatibility changes reviewed?
- Are rule/config changes reviewed?
- Are migrations reviewed?
- Are operational changes reviewed?
- Are incident learnings fed back into review?

### Organizational Red Flags

- “Ask Alice” is the only documentation
- nobody wants to touch the core
- new engineers copy-paste modules without understanding contracts
- plugin authors can break global invariants
- design knowledge exists only in code
- operational procedures are tribal
- refactors are avoided because nobody knows the blast radius
- management treats the system as stable because it has not failed recently
