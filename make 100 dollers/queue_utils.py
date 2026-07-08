#!/usr/bin/env python3
"""Helpers for preserving queue progress across daily regenerations."""

from __future__ import annotations

import csv
from pathlib import Path


PRESERVE_FIELDS = {
    "date",
    "status",
    "follow_up_date",
    "notes",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def merge_existing_rows(
    new_rows: list[dict[str, str]],
    existing_rows: list[dict[str, str]],
    key_fields: list[str],
    preserve_fields: set[str] | None = None,
) -> list[dict[str, str]]:
    preserve = preserve_fields or PRESERVE_FIELDS
    existing_by_key = {
        tuple(row.get(field, "") for field in key_fields): row
        for row in existing_rows
    }
    merged = []
    for row in new_rows:
        existing = existing_by_key.get(tuple(row.get(field, "") for field in key_fields))
        if existing:
            for field in preserve:
                if field in row and existing.get(field):
                    if field in {"date", "follow_up_date"} and existing.get("status") == "not_started":
                        continue
                    row[field] = existing[field]
        merged.append(row)
    return merged
