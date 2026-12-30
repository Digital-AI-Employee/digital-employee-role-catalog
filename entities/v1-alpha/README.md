# Entity instances

Role records of this catalogue, in the upstream OpenDEA storage layout:
`entities/<version>/<shard>/<id>/<id>.yaml`, with a README in every entity
folder and every shard folder.

The shard letter follows the upstream CR-MET-024 rule: the namespace and the
type prefix are stripped from the id and the first letter of the name part is
taken.

Two tiers live here:

| Tier | Type | What it is |
|---|---|---|
| Role class | `DigitalEmployeeRoleClass` | A classification of the kinds of work a Digital Employee may do. Carries no duties and no authority, because it discharges nothing. |
| Specific role | `DigitalEmployeeRole` | A position a Digital Employee holds, carrying duties, authority, constraints, escalation, oversight and an accountable principal. |

`CATALOG.yaml` is the index.
