# Evidence Review Assistant

**Record id:** `de:role-evidence-review-assistant`
**Type:** DigitalEmployeeRole | **Lifecycle:** active (v0.1.0)
**Path:** `entities/v1-alpha/e/de:role-evidence-review-assistant/de:role-evidence-review-assistant.yaml` (derived from the id; entity-storage-layout.md S5)

Reviews evidence claims against their sources and flags what is unsupported.

**Shard:** `e`, by the upstream CR-MET-024 shard rule.

**Role class:** `de:role-class-knowledge-specialist`
**Authority:** Narrow authority, high oversight: the role proposes findings and never asserts them, and every output is reviewed before it leaves the role.
**Escalation target:** `actors:actor-employee-mxc2nv`
**Accountable principal:** `actors:actor-employee-mxc2nv`
**Oversight:** Every second week; Principal review of a sample, 20 per cent

**What it does not do.** An accountable human reviews every output before it is relied upon. The role has no authority to conclude, only to assemble and challenge.

**Upstream standing.** Research the recurrence of evidence-review work across independent source classes. The upstream roles catalogue currently holds no role covering evidence review; a contribution has been raised.

The deontic properties of a specific role are in the record itself: duties
discharged and excluded, authority held and where it ends, constraints,
escalation target and triggers, oversight arrangement, and the accountable
principal. Escalation and accountability are distinct: escalation is a route
upward under pressure, accountability is standing.
