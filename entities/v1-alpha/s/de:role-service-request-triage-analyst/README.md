# Service Request Triage Analyst

**Record id:** `de:role-service-request-triage-analyst`
**Type:** DigitalEmployeeRole | **Lifecycle:** active (v0.1.0)
**Path:** `entities/v1-alpha/s/de:role-service-request-triage-analyst/de:role-service-request-triage-analyst.yaml` (derived from the id; entity-storage-layout.md S5)

Classifies inbound service requests against published criteria and proposes a routing decision.

**Shard:** `s`, by the upstream CR-MET-024 shard rule.

**Role class:** `de:role-class-customer-interface`
**Authority:** Delegated authority with escalation: the role routes requests that fall inside published criteria and escalates everything else.
**Escalation target:** `actors:actor-employee-mxc2nv`
**Accountable principal:** `actors:actor-employee-mxc2nv`
**Oversight:** Weekly; Principal review of a sample, 10 per cent

**What it does not do.** The role routes requests within published criteria. It does not decide outcomes, and it does not close a request that a human must decide.

**Upstream standing.** The upstream roles catalogue holds no exact role for this responsibility. A candidate contribution has been raised at technehub-labs/dea-catalog-roles#58, and the role is rooted in the nearest published canonical role until that catalogue admits it. The governing mechanism and the evidence trail are specified in the canonical repository at contributions/ and scripts/check_candidate_contributions.py.

The deontic properties of a specific role are in the record itself: duties
discharged and excluded, authority held and where it ends, constraints,
escalation target and triggers, oversight arrangement, and the accountable
principal. Escalation and accountability are distinct: escalation is a route
upward under pressure, accountability is standing.
