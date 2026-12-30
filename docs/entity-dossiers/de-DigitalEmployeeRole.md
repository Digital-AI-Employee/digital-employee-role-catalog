# Entity Dossiers

## `de:DigitalEmployeeRoleClass`

**Type:** role class | **Records:** six

A classification of the kinds of work a Digital Employee may do.

A class carries no duties, no authority and no accountable principal, because
it discharges nothing itself. It carries the source's example roles, the human
interaction mode, and the risk level: the three things that characterise the
class without instantiating it.

The six derive from the source specification's Appendix A taxonomy. They are
rated E1, because they rest on one source class.

**Consumption contract.** A consumer may rely on: the record id; the class
name; the interaction mode; the risk level; the source lineage.

A consumer may NOT rely on: any upstream role mapping. None is claimed, and
the records say so.

## `de:DigitalEmployeeRole`

**Type:** specific role | **Records:** three

A position a Digital Employee holds.

Every specific role carries the full deontic set:

| Property | What it states |
|---|---|
| `role_class` | The class this role specialises |
| `duties.discharged` | What the role exists to do |
| `duties.excluded` | What the role explicitly does not do |
| `authority.decides_alone` | What the role may decide without reference |
| `authority.escalates_at` | The point at which it must escalate |
| `authority.delegation` | Who granted the authority, for how long, under what conditions, and how it is revoked |
| `constraints` | The boundaries the role acts within |
| `escalation.target_actor_id` | Where it escalates to |
| `escalation.triggers` | What causes it to escalate |
| `oversight` | The pattern, the frequency, and the sampling |
| `accountable_principal` | Who is answerable for the role |

**The exclusion set is not optional.** A role with duties but no exclusions is
an activity, not a position, and an activity has no authority boundary to
police. The validator enforces this.

**Escalation and accountability are distinct.** Escalation is a route upward
under pressure. Accountability is standing. A role may have both, and they
may point at different actors.

**The three seeded roles span the deontic range deliberately:**

| Role | Authority | Oversight | Why it is here |
|---|---|---|---|
| `de:role-evidence-review-assistant` | Narrow. Proposes findings, asserts none. | Every output reviewed before it is relied upon. | The floor: a role that can be wrong without consequence. |
| `de:role-service-request-triage-analyst` | Delegated within published criteria; everything else escalates. | Weekly review, 10 per cent sampled. | The middle: a role that decides within a boundary it does not set. |
| `de:role-digital-workforce-supervisor` | Supervisory over other Digital Employees. No external authority. | Weekly review, every capacity reallocation. | The ceiling: a role that directs others without acting outside the organisation. |

**Consumption contract.** A consumer may rely on every property above, on the
`catalog_ref` blocks for the escalation target, the accountable principal and
the required skills, and on the `metadata.evidence_rating`.

A consumer may NOT rely on: that the role's upstream standing is settled. Each
record's `metadata.upstream_role_mapping` states its position, and where a
contribution is outstanding it names it.

## The upstream boundary

`dependencies.yaml` states it and the records enact it: this catalogue holds
the Digital Employee specialisation of the role concept. It does not hold,
translate or shadow any of the 1,252 upstream enterprise roles. Where a role
expresses a responsibility recurring in the wider enterprise, a contribution is
raised upstream under that catalogue's method.

The validator enforces the direction: a `catalog_ref` into
`urn:opendea:catalog:roles` naming a published upstream role as though this
catalogue owned it is a failure.
