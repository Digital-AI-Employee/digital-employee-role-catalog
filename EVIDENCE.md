# Evidence: Method, Source Stances, Provenance

Normative for how evidence is gathered, rated and recorded in this catalogue.
Admission decisions cite this document.

---

## 1. Principle: research, not copy

Established role taxonomies are **evidence sources, never templates**. Roles
are inferred from recurring enterprise responsibilities; they are not
transcribed from any framework. A source can prove that a responsibility
recurs across enterprises; it cannot prove that its naming or grouping is
right for this catalogue. Names are decided by the taxonomy this catalogue
holds; admission by this document.

The Digital Employee role concept is also an evidence source, not a template.
The six role classes here derive from the source specification's Appendix A
taxonomy, and the catalogue extends them with the deontic properties that
distinguish an employee from an agent performing work.

## 2. Source classes and stances

| Class | Examples | Stance |
|---|---|---|
| enterprise-architecture | TOGAF role and skill guidance; ArchiMate actor and role modelling | Corroborates role identity and the role-to-skill realisation pattern. Names never copied. |
| team-topologies | Platform team patterns | Corroborates the platform-engineer class of roles and team-shape distinctions. |
| job-architecture | Job-architecture and competency frameworks | Evidences market recurrence of role definitions; naming-discipline caution. |
| organizational-design | Span-of-control and accountability literature | Corroborates the leadership and governance class boundaries. |
| internal-baseline | The Digital Employee source specification; the adopting organisation's HR and operating-model structures | Reality check; never sufficient alone. |

## 3. Evidence ratings

Records carry an ordinal rating, E0 to E5, on the same scale the upstream role
catalogue uses.

| Rating | Meaning |
|---|---|
| E0 | Invented or single-source; not admissible |
| E1 | Named in one source class; registered as candidate only |
| E2 | Recurring across two independent source classes |
| E3 | Enterprise-generality argued: recurrence across industries or sectors |
| E4 | Distinctness argued: not a duplicate of another catalogued role |
| E5 | Reviewed and admitted canonical |

**The six role classes are rated E1.** They derive from one source class, the
Digital Employee source specification. E1 is explicitly "registered as candidate
only". No upstream role mapping is claimed for any of them.

**The first specific roles are rated E1** for the same reason: each is a
specific instantiation of a class, drawn from the source specification and the
organisation's operating model, and neither is yet corroborated across
independent source classes.

They are admitted into this catalogue at E1 because this catalogue's scope is
the Digital Employee specialisation, not general enterprise roles. The rating
records the strength of the generalisation claim, not the quality of the
deontic description.

## 4. Provenance

Every record carries a `metadata` block naming the catalogue and the
metamodel version it was written against. Relationships carry a `provenance`
block with `type`, `asserted_by` and `verification_status`, per the upstream
relationship-instance schema.

## 5. Cross-catalogue evidence

A `catalog_ref` into another catalogue is evidenced by that catalogue's
published entity list at the pinned revision. The published population of each
referenced catalogue is recorded in the canonical repository at
`docs/traceability/upstream-population.yaml`.

A reference to an entity the owning catalogue has not published is not
evidence-backed. It must be backed by a raised contribution; the mechanism is
specified in the canonical repository at `contributions/README.md` and
enforced by `scripts/check_candidate_contributions.py`.

## 6. References

- Method: [`GOVERNANCE.md`](GOVERNANCE.md)
- The concept and the conformance harness: `Digital-AI-Employee/digital-employee`
