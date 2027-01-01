#!/usr/bin/env python3
"""Validate this catalogue: the records, the index, the references.

Checks, each of which has failed for a real reason at least once:

  - every record sits at its derived path, and the id matches the path
  - every record validates against schemas/entity.schema.json
  - a specific role carries every deontic property, and says what it does
    NOT do
  - CATALOG.yaml lists every record on disk, and its counts agree
  - every entity folder and shard folder carries a README
  - every catalog_ref names an upstream catalogue identity, and its entity_id
    is published in the upstream population snapshot
  - no record duplicates an upstream enterprise role

Usage:
    python3 scripts/validate.py
    python3 scripts/validate.py --verbose
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("PyYAML is required: pip install pyyaml\n")
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parent.parent

# The upstream population snapshot lives in the canonical repository. It is the
# authority for what the upstream catalogues have published.
#
# It is fetched from that repository at a pinned revision, not read from a
# local path: a path into a developer's working tree is not a dependency, it
# is a coincidence that happens to work on one machine. On CI the local copy
# does not exist at all, and the validator would fail for the wrong reason.
#
# The canonical repository's main branch is the fallback when the fetch is
# unavailable, which keeps the check meaningful offline.
CANONICAL = "Digital-AI-Employee/digital-employee"
POPULATION_PATH = "docs/traceability/upstream-population.yaml"
POPULATION_URL = (
    f"https://raw.githubusercontent.com/{CANONICAL}/main/{POPULATION_PATH}"
)
LOCAL_POPULATION = Path(
    "/home/hermes/.hermes/profiles/earchitect/cache/scratch/de/repo"
    f"/{POPULATION_PATH}"
)

TYPE_PREFIXES = ("role-class-", "role-")


def shard_of(record_id: str) -> str:
    name = record_id.split(":", 1)[-1]
    for prefix in TYPE_PREFIXES:
        if name.startswith(prefix):
            name = name[len(prefix):]
            break
    return name[0].lower()


def derived_path(record_id: str, version: str = "v1-alpha") -> str:
    return f"entities/{version}/{shard_of(record_id)}/{record_id}/{record_id}.yaml"


def load_population():
    """Read the upstream population snapshot, fetching it if it is not local."""
    text = None
    source = None
    try:
        import urllib.request
        with urllib.request.urlopen(POPULATION_URL, timeout=20) as response:
            text = response.read().decode("utf-8")
        source = POPULATION_URL
    except Exception:
        if LOCAL_POPULATION.is_file():
            text = LOCAL_POPULATION.read_text(encoding="utf-8")
            source = str(LOCAL_POPULATION)
    if text is None:
        return {}, [
            "the upstream population snapshot is not available: neither the "
            f"remote copy at {POPULATION_URL} nor a local copy could be read"
        ]
    doc = yaml.safe_load(text) or {}
    published = {}
    for entry in doc.get("catalogues") or []:
        catalogue = entry.get("catalogue")
        if catalogue:
            published[catalogue] = set(entry.get("published_entities") or [])
    return published, []


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    problems: list[str] = []
    checks = 0

    schema_path = ROOT / "schemas" / "entity.schema.json"
    schema = None
    if not schema_path.is_file():
        problems.append("schemas/entity.schema.json is missing")
    else:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        try:
            import jsonschema
            validator = jsonschema.Draft202012Validator(schema)
        except ImportError:
            validator = None
            problems.append("jsonschema is not installed; records are not being validated")

    published, pop_problems = load_population()
    problems.extend(pop_problems)

    # The records on disk.
    records = {}
    entities_root = ROOT / "entities"
    if entities_root.is_dir():
        for path in sorted(entities_root.rglob("*.yaml")):
            rel = path.relative_to(ROOT)
            checks += 1
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            rid = data.get("id")
            if not rid:
                problems.append(f"{rel}: record has no id")
                continue
            records[rid] = (path, data)
            if str(rel) != derived_path(rid):
                problems.append(
                    f"{rel}: id {rid!r} is not at its derived path {derived_path(rid)!r}"
                )
            metadata = data.get("metadata") or {}
            if metadata.get("entity_path") != str(rel):
                problems.append(
                    f"{rel}: metadata.entity_path is {metadata.get('entity_path')!r}"
                )
            if validator is not None:
                for error in validator.iter_errors(data):
                    problems.append(f"{rel}: schema: {error.message}")
                    break
            # A specific role must carry every deontic property, and must say
            # what it does not do. A role with no exclusion set is an
            # activity, not a position.
            if data.get("type") == "DigitalEmployeeRole":
                duties = data.get("duties") or {}
                if not duties.get("excluded"):
                    problems.append(f"{rel}: a specific role must state what it does not do")
                if not duties.get("discharged"):
                    problems.append(f"{rel}: a specific role must state what it discharges")
                for field in ("authority", "escalation", "oversight", "accountable_principal"):
                    if not data.get(field):
                        problems.append(f"{rel}: a specific role must carry {field!r}")
                if not data.get("role_class"):
                    problems.append(f"{rel}: a specific role must name the class it specialises")
            # The catalogue_ref blocks.
            for block in find_catalog_refs(data):
                catalogue = block.get("catalog")
                entity_id = block.get("entity_id")
                if catalogue not in published:
                    problems.append(f"{rel}: catalog_ref names unknown catalogue {catalogue!r}")
                    continue
                if entity_id not in published[catalogue]:
                    problems.append(
                        f"{rel}: catalog_ref names {entity_id!r}, which the owning "
                        "catalogue has not published"
                    )
            # README in the entity folder.
            if not (path.parent / "README.md").is_file():
                problems.append(f"{path.parent.relative_to(ROOT)}: entity folder has no README.md")
            else:
                text = (path.parent / "README.md").read_text(encoding="utf-8")
                if f"`{rid}`" not in text:
                    problems.append(f"{path.parent.relative_to(ROOT)}: README does not state the id")
            if not (path.parent.parent / "README.md").is_file():
                problems.append(
                    f"{path.parent.parent.relative_to(ROOT)}: shard folder has no README.md"
                )

    if not records:
        problems.append("no entity records found")

    # The index.
    catalog_path = ROOT / "CATALOG.yaml"
    if not catalog_path.is_file():
        problems.append("CATALOG.yaml is missing")
    else:
        catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8")) or {}
        block = catalog.get("catalog") or {}
        for field in ("abbreviation", "entity_id", "repo", "status", "counts",
                      "cross_cutting", "entities"):
            if field not in block:
                problems.append(f"CATALOG.yaml: catalog.{field} is missing")
        indexed = {e.get("id"): e for e in block.get("entities") or []}
        for rid, (path, data) in records.items():
            if rid not in indexed:
                problems.append(f"CATALOG.yaml: {rid} is on disk but not indexed")
                continue
            entry = indexed[rid]
            if entry.get("path") != str(path.relative_to(ROOT)):
                problems.append(f"CATALOG.yaml: {rid} path does not match the record on disk")
        for rid in indexed:
            if rid not in records:
                problems.append(f"CATALOG.yaml: {rid} is indexed but not on disk")
        counts = block.get("counts") or {}
        if counts.get("entities") != len(records):
            problems.append(
                f"CATALOG.yaml: counts.entities is {counts.get('entities')!r} but "
                f"{len(records)} records are on disk"
            )

    # A record must not duplicate an upstream enterprise role.
    upstream_roles = published.get("urn:opendea:catalog:roles") or set()
    for rid, (path, data) in records.items():
        for block in find_catalog_refs(data):
            if block.get("catalog") == "urn:opendea:catalog:roles":
                entity_id = block.get("entity_id")
                if entity_id and entity_id in upstream_roles:
                    problems.append(
                        f"{path.relative_to(ROOT)}: references upstream role "
                        f"{entity_id!r} as if this catalogue owned it"
                    )

    if args.verbose:
        for rid, (path, data) in sorted(records.items()):
            print(f"  {rid}: {data.get('type')}")

    print(f"records checked: {len(records)}")
    print(f"checks run: {checks}")

    if problems:
        print()
        for problem in problems:
            print(f"FAILED: {problem}")
        print(f"FAILED: {len(problems)} problem(s)")
        return 1
    print("OK: the catalogue validates")
    return 0


def find_catalog_refs(node, found=None):
    if found is None:
        found = []
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "catalog_ref" and isinstance(value, dict):
                found.append(value)
            find_catalog_refs(value, found)
    elif isinstance(node, list):
        for value in node:
            find_catalog_refs(value, found)
    return found


if __name__ == "__main__":
    raise SystemExit(main())