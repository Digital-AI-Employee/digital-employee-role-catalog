# CR-DEROLE-001 - Seed the two-tier Digital Employee role catalogue

**Status:** closed by implementation, 2026-12-30
**Owner:** Emmanuel A. Otchere
**Author:** Emmanuel A. Otchere

## 1. Objective

Establish the catalogue's foundation, the six role classes from the source
specification's Appendix A, and the first three specific roles, in the upstream
OpenDEA catalogue shape.

## 2. Why the shape

The upstream `dea-catalog-roles` catalogue holds 1,252 canonical enterprise
role records in a defined layout: `entities/<version>/<shard>/<id>/<id>.yaml`,
a README in every entity folder and every shard folder, `CATALOG.yaml` as the
index, and the house documents `NOTICE`, `GOVERNANCE.md`, `EVIDENCE.md`,
`dependencies.yaml`, `schemas/` and `reconciliation/`.

Adopting that shape is not cosmetic. It means the records are legible to
upstream tooling and to a reader who knows the conventions, without a
translation layer, and it means a future contribution upstream is a matter of
presentation rather than of restructuring.

## 3. What was built

| | |
|---|---|
| Foundation | `CATALOG.yaml`, `metamodel-pointer.yaml`, `upstream-pin.yaml`, `dependencies.yaml`, `NOTICE`, `GOVERNANCE.md`, `EVIDENCE.md`, `schemas/entity.schema.json` |
| Role classes | Six, at the upstream entity path, each with its per-folder README |
| Specific roles | Three, spanning the deontic range: narrow authority with high oversight, delegated authority with escalation, supervisory authority over other Digital Employees |
| Registers | `docs/distinctness-register.md`, `docs/entity-dossiers/de-DigitalEmployeeRole.md` |
| Enforcement | `scripts/validate.py`, wired to the organisation's shared reusable validation workflow |

## 4. The decisions

1. **The catalogue holds the Digital Employee specialisation, not enterprise
   roles.** Upstream remains the authority for general enterprise roles. This
   is one-directional and the validator enforces it.
2. **A role class carries no deontic properties.** It classifies work; it
   discharges none.
3. **A specific role must state what it does not do.** The exclusion set is
   enforced by the schema and the validator.
4. **Escalation and accountability are separate properties.** Escalation is a
   route upward under pressure; accountability is standing.
5. **The upstream standing is recorded, not assumed.** Each record states
   `upstream_role_mapping` and, where a contribution is outstanding, names it.
6. **The three seeded roles span the deontic range deliberately**, so the
   catalogue shows the floor, the middle and the ceiling rather than three
   instances of the middle.

## 5. Acceptance recording

1. Schema validation green: every record validates against
   `schemas/entity.schema.json`.
2. Shared validation workflow green: `scripts/validate.py` reports OK.
3. Both review outcomes recorded: semantic review of the definitions and the
   deontic completeness of the specific roles; architectural review of the
   relationship correctness against the pinned metamodel and the
   one-directional relationship to the upstream catalogue.
4. Post-merge CI green.

## 6. Verification

```
$ python3 scripts/validate.py
records checked: 9
checks run: 9
OK: the catalogue validates
```

The validator caught a defect during construction: the role
`de:role-evidence-review-assistant` had been placed in shard `s` when the
CR-MET-024 rule gives `e`. The rule was applied to the id rather than
assumed, and the record was moved.

## 7. What this does not settle

- The six role classes are rated E1 and the three specific roles E1. Neither
  has been corroborated across independent source classes. The evidence
  position is recorded honestly in `EVIDENCE.md` and
  `docs/family-recurrence-register.md` in the canonical repository.
- The supervisory role's distinctness from a human team-lead role is a
  family-level argument, and it is the weakest in the distinctness register.
  It is recorded as a judgement.
