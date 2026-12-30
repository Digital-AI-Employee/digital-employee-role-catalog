# Digital Employee Role Catalog

The governed catalogue of Digital Employee roles: the classes of work a
Digital Employee may do, and the specific positions a Digital Employee holds.

## Scope

**In scope.** The role concept as it applies to the employment relation:
what duties a Digital Employee role discharges, what authority it holds and
where that authority ends, under what constraints it acts, to whom it
escalates, how it is overseen, and who is accountable for it.

**Out of scope.** General enterprise roles. The upstream
`dea-catalog-roles` catalogue holds 1,252 canonical enterprise role records
and is the authority for those. This catalogue does not restate, translate or
shadow any of them.

**Out of scope.** Skills, capabilities, processes and actors. Those belong to
the upstream catalogues named in `dependencies.yaml`, and are referenced from
here through `catalog_ref` blocks.

**Out of scope.** The Digital Employee concept itself, the specification, and
the conformance harness. Those live in `Digital-AI-Employee/digital-employee`.

## The boundary with the upstream role catalogue

This is the catalogue's most important rule, and it runs one way.

Upstream holds enterprise roles: responsibilities and required competencies
that recur across enterprises. This catalogue holds the **Digital Employee
specialisation** of the role concept: what it means for an `ai-agent` to hold
an enterprise role as an employee rather than as a contractor.

Where a Digital Employee role expresses a responsibility that recurs in the
wider enterprise, that responsibility's definition belongs upstream. This
catalogue raises a **contribution** asking the owning catalogue to admit it
under that catalogue's own evidence-led method, rather than holding a private
copy. Two catalogues never hold the same record, and a consumer resolving
either gets an answer about the thing that catalogue owns.

The mechanism, the contribution record shape and the enforcement are specified
in the canonical repository at `contributions/README.md` and
`scripts/check_candidate_contributions.py`.

## The two tiers

| Tier | Type | Carries |
|---|---|---|
| Role class | `DigitalEmployeeRoleClass` | A classification of work. No duties, no authority, no principal. |
| Specific role | `DigitalEmployeeRole` | Duties discharged and excluded, authority held and where it ends, constraints, escalation target and triggers, oversight arrangement, accountable principal, ECF coordinate, required skills. |

A role class says what KIND of work is done. A specific role is the position
it is done in.

## Contents

| Path | What it holds |
|---|---|
| `entities/v1-alpha/` | The records, at the upstream entity path |
| `CATALOG.yaml` | The index |
| `EVIDENCE.md` | The method: source classes, the E0 to E5 evidence ladder, provenance |
| `GOVERNANCE.md` | Change control, review roles, acceptance recording |
| `dependencies.yaml` | The upstream artefacts consumed, each at an immutable revision |
| `metamodel-pointer.yaml` | The allocation projection: where these entities sit in OpenDEA |
| `upstream-pin.yaml` | The immutable content pin on the upstream metamodel release |
| `schemas/entity.schema.json` | The record envelope |
| `docs/distinctness-register.md` | What these records are not, and why |
| `docs/entity-dossiers/` | The dossier for each record type |

## Inbound references

- `Digital-AI-Employee/digital-employee` - the concept, the specification, the
  worked example, the contribution mechanism
- `technehub-labs/dea-catalog-roles` - the authority for general enterprise roles
- `technehub-labs/dea-catalog-skills` - the competencies a role requires
- `technehub-labs/dea-catalog-actors` - escalation targets and accountable principals

## Outbound references

- `Digital-AI-Employee/digital-employee-reference-architecture` - how the
  concept decomposes, and where this catalogue's boundary lies
- `Digital-AI-Employee/digital-employee-skill-catalog` - the Digital Employee
  specialisation of skills
