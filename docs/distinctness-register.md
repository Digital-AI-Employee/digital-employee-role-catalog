# Distinctness Register

What these records are not, and why.

A catalogue that cannot say what it is *not* cannot be trusted. The failure
this register prevents is the quiet one: a record admitted because it seemed
reasonable, later found to restate something the upstream catalogue already
holds, and referenced by consumers who believed there were two distinct things.

---

## 1. A role class against an upstream enterprise role

The upstream `dea-catalog-roles` catalogue holds 1,252 canonical enterprise
role records, named after responsibilities that recur across enterprises. A
role class here names a class of work performed by a non-human employee.

| | Upstream enterprise role | A role class here |
|---|---|---|
| Names | A responsibility that recurs across enterprises | A class of work a Digital Employee may do |
| Object | The responsibility and the competencies it requires | The kind of work, and the mode of human interaction it implies |
| Worker | Implied to be a human employee | Performed by a Digital Employee |
| Deontic content | The role is the unit of accountability | The class carries none; a specific role does |

**Distinct.** A class is not a responsibility. `Information Worker` does not
name a responsibility; it names a family of work whose members each hold a
responsibility. The upstream catalogue holds those responsibilities.

**No upstream role mapping is claimed** for any of the six classes. Every
record states this explicitly.

## 2. A specific role against an upstream enterprise role

A specific role here is a **position**: a named, bounded, governed place in
which a Digital Employee discharges duties under delegated authority and
answers to a principal.

The upstream catalogue holds a role for "the responsibilities and required
competencies that an Actor fulfils within an Organizational Unit". That is
close. The distinction is the deontic dimension the employment relation adds:

| Property | An upstream enterprise role | A specific role here |
|---|---|---|
| Duties | Implied by the definition | Stated explicitly, with an exclusion set |
| Authority | Not a property of the role | Stated, with the boundary where it ends |
| Escalation | Not a property of the role | Named target and named triggers |
| Oversight | Not a property of the role | Stated pattern, frequency and sampling |
| Accountability | Not a property of the role | A named principal, standing |
| Delegation | Not a property of the role | Stated grant, duration, conditions and revocation terms |

**Distinct.** The upstream role says what a role IS. This one says what a
Digital Employee holds it AS.

## 3. A specific role against `dea:Agent`

`dea:Agent` upstream is an autonomous agent: authority, policy boundary, goals,
state, memory, decision mechanism, actions, observability. It is the machinery.

A specific role here is the **employment contract** that machinery operates
under: the duty, the delegated authority, the constraint, the escalation route,
the oversight arrangement, the accountable principal.

A Digital Employee is both. The distinction is not between two competing
things; it is between the machinery and the relation the machinery serves.

## 4. A specific role against `dea:DigitalIdentity`

A digital identity is an identity: a credential, a set of claims, a
representable actor in an access-control system. It answers "who is this in
the system".

A role answers "what is this, in the organisation, and what is it answerable
for". The digital identity is an attribute of the instance that holds the
role, expressed in the digital identity catalogue. Not a duplicate.

## 5. The supervisory role against a human team-lead role

`de:role-digital-workforce-supervisor` holds supervisory authority over other
Digital Employees. The upstream catalogue holds team-lead and manager roles
for human teams.

| | A human team-lead role | The supervisory role here |
|---|---|---|
| Directs | Human colleagues | Digital Employees |
| Holds external authority | Often does | Does not |
| Employment relation | Employed by the organisation | The Digital Employees it directs are employed by the organisation; it directs them, it does not employ them |
| Escalation | To their own management | To the accountable principal, as a matter of the role's definition |

**Distinct.** The most direct analogue is the upstream `manager` family, and
the argument is that supervisory authority over non-human workers is a
different position, because the workers being directed cannot be held to the
same employment standard and the escalation path differs in kind.

**This is the weakest of the arguments in this register.** It is a family-level
comparison, not a record-level one, and it is the first thing upstream would
press. It is recorded as a judgement, not as a settled conclusion.

## 6. What would falsify this register

- A specific role whose duties, authority and accountability match a named
  upstream record. The resolution would be to reference the upstream record
  and drop the local one, or to contribute the role upstream for admission.
  Not to hold both.
- A role class that turns out to name a single upstream responsibility rather
  than a family of work.
- A specific role with no exclusion set, which would make it an activity
  rather than a position.

## 7. Status

| Subject | Position | Evidence |
|---|---|---|
| Role class against upstream role | Distinct as a class; no mapping claimed | Upstream roles catalogue, 1,252 records; the source Appendix A taxonomy |
| Specific role against upstream role | Distinct as a position | The deontic property table above |
| Specific role against `dea:Agent` | The relation, not the machinery | Upstream metamodel at the pinned release |
| Specific role against `dea:DigitalIdentity` | Distinct | Upstream metamodel at the pinned release |
| Supervisory role against a human team-lead | Distinct, family-level argument, weakest in this register | Upstream roles catalogue, manager family |
