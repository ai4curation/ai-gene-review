"""Census of Complex Portal source defects recorded in gene reviews.

Counts `review.source_defects` entries whose `resource` is COMPLEX_PORTAL, by
`cause` and by `defect_type`, over every `genes/*/*/*-ai-review.yaml`.

A defect is counted once per declaration in the YAML. A few reviews share one
declaration between several annotation rows through a YAML anchor, so the count
of (row, defect) pairs is higher than the count of declarations; both are
reported, together with the number of annotation rows that carry at least one
defect, which is lower than the pair count where a row carries two. A grep for the literal
`resource: COMPLEX_PORTAL` line matches declarations, so it agrees with the
first number and not the second.

Usage (from repo root):
  uv run python projects/COMPLEXPORTAL/scripts/cp_defect_causes.py
"""
import collections
import glob

import yaml

RESOURCE = "COMPLEX_PORTAL"


def census():
    causes, types = collections.Counter(), collections.Counter()
    declarations = pairs = 0
    files, rows, shared = set(), 0, []
    for path in sorted(glob.glob("genes/*/*/*-ai-review.yaml")):
        # Cheap text pre-filter: parsing every review is slow, and a file without
        # the string cannot hold the defect. The parse below is still what counts.
        with open(path) as handle:
            if RESOURCE not in handle.read():
                continue
        try:
            with open(path) as handle:
                doc = yaml.safe_load(handle) or {}
        except yaml.YAMLError as exc:
            print(f"  unparseable: {path}: {exc}")
            continue
        seen = collections.Counter()
        for row in doc.get("existing_annotations") or []:
            on_this_row = 0
            for defect in (row.get("review") or {}).get("source_defects") or []:
                if defect.get("resource") != RESOURCE:
                    continue
                pairs += 1
                on_this_row += 1
                files.add(path)
                seen[id(defect)] += 1
                if seen[id(defect)] == 1:
                    declarations += 1
                    causes[defect.get("cause") or "(none given)"] += 1
                    types[defect.get("defect_type")] += 1
            rows += 1 if on_this_row else 0
        for count in seen.values():
            if count > 1:
                shared.append((path, count))
    return causes, types, declarations, pairs, rows, sorted(files), shared


def main():
    causes, types, declarations, pairs, rows, files, shared = census()
    print(
        f"{declarations} declarations in {len(files)} reviews, "
        f"on {rows} annotation rows, making {pairs} (row, defect) pairs"
    )
    for label, counter in (("cause", causes), ("defect_type", types)):
        print(f"\nby {label}:")
        for key, count in counter.most_common():
            print(f"  {str(key):28s} {count:4d}")
    if shared:
        print("\ndeclarations shared between rows (YAML anchors):")
        for path, count in shared:
            print(f"  {path}: 1 declaration on {count} rows")


if __name__ == "__main__":
    main()
