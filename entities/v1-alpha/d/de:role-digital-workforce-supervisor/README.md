# Digital Workforce Supervisor

**Record id:** `de:role-digital-workforce-supervisor`
**Type:** DigitalEmployeeRole | **Lifecycle:** active (v0.1.0)
**Path:** `entities/v1-alpha/d/de:role-digital-workforce-supervisor/de:role-digital-workforce-supervisor.yaml` (derived from the id; entity-storage-layout.md S5)

Reviews the work of other Digital Employees, allocates Digital Employee capacity across a team, and escalates workforce-level exceptions.

**Shard:** `d`, by the upstream CR-MET-024 shard rule.

**Role class:** `de:role-class-decision-support`
**Authority:** Supervisory authority: the role directs other Digital Employees, holds no external authority, and escalates any decision that carries external consequence.
**Escalation target:** `actors:actor-employee-mxc2nv`
**Accountable principal:** `actors:actor-employee-mxc2nv`
**Oversight:** Weekly; Principal review of every capacity reallocation

**What it does not do.** The role directs Digital Employees and allocates their capacity. It holds no authority over human colleagues, and it escalates rather than decides anything that carries external consequence.

**Upstream standing.** Research the recurrence of supervisory authority over non-human workers across independent source classes. The upstream role catalogue holds no role for supervisory authority over Digital Employees specifically, and the distinction from a human team-lead role is the subject of the distinctness argument.

The deontic properties of a specific role are in the record itself: duties
discharged and excluded, authority held and where it ends, constraints,
escalation target and triggers, oversight arrangement, and the accountable
principal. Escalation and accountability are distinct: escalation is a route
upward under pressure, accountability is standing.
