# CR-DEROLE-002 - Adopt the organisation's licence posture

**Status:** closed by implementation, 2027-01-01
**Owner:** Emmanuel A. Otchere
**Author:** Emmanuel A. Otchere
**Target:** `LICENSE`, `NOTICE`, `scripts/LICENSE`

## 1. Objective

Bring the role catalogue's licence posture onto the organisation's, so that
every artefact in the repository is covered by the licence its class carries.

## 2. Why

The organisation's completeness gate checks the licence posture of every
repository it evaluates. It found that this repository had a NOTICE but no
root LICENSE, and that `scripts/`, which carries the validation script, had
no licence of its own. A consumer could therefore not tell what terms applied
to the validation script, and could not tell whether the catalogue content
was licensed at all.

The split is the organisation's, and it is upstream's: content is Apache-2.0
with a NOTICE in the house form, and a subtree carrying software carries its
own MIT licence, in the manner of
`technehub-labs/dea-metamodel/assessment-models`.

## 3. What was built

| | |
|---|---|
| `LICENSE` | Apache-2.0, byte-identical to the upstream content licence |
| `NOTICE` | The organisation's house form, stating the artefact-class split |
| `scripts/LICENSE` | MIT, byte-identical to the upstream governance licence |

## 4. Impact

Licensing only. No record, schema or method document is changed.
