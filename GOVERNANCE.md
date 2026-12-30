# Governance: Change Control, Roles, Acceptance

Normative for how this repository changes.

---

## 1. Change control

| Change | Requirement |
|---|---|
| Catalogue method (this document set) | Change Request (`CR-DEROLE-*`) |
| Role class or specific role admission | Evidence trail plus review, per `EVIDENCE.md` |
| Record shape (`entities/v1-alpha/`) | Schema-valid against `schemas/entity.schema.json`; CI blocking |
| Cross-catalogue references | Must resolve per the organisation's shared validation workflow |
| Upstream pin | The released upstream tag and its content hash, in `upstream-pin.yaml` |
| Record shape | Owned by `dea-metamodel`; reconciled here via CR, never redefined |

## 2. Change Request conventions

1. **Series tag.** `CR-DEROLE` (Digital Employee Role). Numbers sequential.
2. **Land as authored.** An accepted CR ships verbatim to
   `change-requests/CR-DEROLE-NN.md`.
3. **Proposal PR shape.** A CR proposal PR ships exactly the CR document, the
   `change-requests/README.md` index row, and the README pointer.
4. **One phase per PR.** Each phase ships a visible deliverable.

## 3. Roles

| Role | Responsibility |
|---|---|
| Catalogue steward | Owns the method documents, the CR pipeline, and promotion decisions. Currently: eaojnr. |
| Semantic reviewer | Definition quality, deontic completeness, naming conformance. |
| Architectural reviewer | Relationship correctness against the pinned metamodel, cross-catalogue resolution, and the one-directional relationship to the upstream role catalogue. |

## 4. Acceptance recording

1. Every lifecycle transition is recorded on the record's provenance.
2. Admission requires: schema validation green, the shared validation
   workflow green, and both review outcomes recorded.
3. Post-merge CI must be green.
4. A shipped CR closes with an objective scorecard.

## 5. The boundary with the upstream role catalogue

This is the catalogue's most important rule, and it is one-directional.

The upstream `dea-catalog-roles` catalogue holds 1,252 canonical enterprise
role records. It is the authority for roles in general: a role describes
responsibilities and required competencies that recur across enterprises.

This catalogue holds the **Digital Employee specialisation** of the role
concept. It does not restate, translate or shadow any upstream role. Where a
Digital Employee role expresses a responsibility that recurs in the wider
enterprise, that responsibility's definition belongs upstream, and this
catalogue raises a contribution asking the owning catalogue to admit it under
that catalogue's own evidence-led method.

The two catalogues therefore never hold the same record. A consumer resolving
either gets an answer about the thing that catalogue owns.

## 6. Writing conventions

All shipped documents use Design Specification tone. Authorship-bearing fields
carry the organisation's authorship value per
`reconciliation/authorship-fields.yaml`. Agent roles are recorded in the CR
chain, not in published artefacts.

## 7. References

- Evidence: [`EVIDENCE.md`](EVIDENCE.md)
- Distinctness: `docs/distinctness-register.md`
- The concept: `Digital-AI-Employee/digital-employee`
