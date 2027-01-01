# Process Coordinator

**Record id:** `de:role-class-process-coordinator`
**Type:** DigitalEmployeeRoleClass | **Lifecycle:** active (v0.1.0)
**Path:** `entities/v1-alpha/p/de:role-class-process-coordinator/de:role-class-process-coordinator.yaml` (derived from the id; entity-storage-layout.md S5)

The Process Coordinator class: Digital Employee work of the kind Workflow manager, scheduler, compliance checker. A class classifies work; it is not a position, and it does not itself discharge duties.

**Shard:** `p`, by the upstream CR-MET-024 shard rule: the namespace and the
type prefix are stripped from the id and the first letter of the name part is
taken.

**Human interaction mode:** Assist -> Augment
**Risk level:** Medium
**Example roles:** Workflow manager, scheduler, compliance checker.

**This is a role class, not a position.** A class classifies the kind of work a
Digital Employee may do. It carries no duties, no authority and no accountable
principal, because it discharges nothing itself. A specific role in this
catalogue specialises a class and carries the deontic properties.

**No upstream role mapping is claimed.** The source Appendix A gives role
categories, not enterprise role records. The upstream role catalogue holds
1,252 canonical enterprise roles and is the authority for those; this
catalogue specialises the role concept for the employment relation. See
`docs/distinctness-register.md`.
