#!/usr/bin/env python3
"""Extract exact PBM/UniProt tuples from a hash-pinned ProfAff MySQL dump.

Standard library only. SQL is parsed as data, never executed. Network input stays
in RAM. Inputs, scientific parameters and output destination are explicit CLI
arguments. The parser supports only literal VALUES tuples, failing on SQL
expressions. Decimal source lexemes are preserved; derived values are separate.
"""
from __future__ import annotations

import argparse
from collections import Counter
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import re
import sys
import urllib.request

sys.dont_write_bytecode = True
NUMBER = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?\Z")
INSERT = re.compile(r"(?m)^INSERT\s+INTO\s+`(?P<table>\w+)`\s*(?:\((?P<columns>[^)]*)\)\s*)?VALUES\s*", re.I)
ESCAPES = {"0": "\0", "b": "\b", "n": "\n", "r": "\r", "t": "\t", "Z": "\x1a", "\\": "\\", "'": "'", '"': '"'}
REQUIRED = {"PDZ", "PBM", "PBM_uniprot", "DAPF_BI_norm_aver", "DAPF_n", "DAPF_PEPconv_uM", "DAPF_neglogKd", "COMP_neglogKd", "COMP_method"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def load_source(spec, input_path=None):
    """Return verified UTF-8 SQL in RAM; do not cache or execute it."""
    expected_bytes = spec["bytes"]
    require(isinstance(expected_bytes, int) and 0 < expected_bytes < 50_000_000, "Unsafe source-size bound")
    if input_path is not None:
        with Path(input_path).open("rb") as handle:
            raw = handle.read(expected_bytes + 1)
    else:
        request = urllib.request.Request(spec["url"], headers={"User-Agent": "ai-gene-review reproducible ProfAff extraction"})
        with urllib.request.urlopen(request, timeout=60) as response:
            require(response.status == 200, "Unexpected HTTP status")
            raw = response.read(expected_bytes + 1)
    require(len(raw) == expected_bytes, "Source byte count changed")
    require(digest(raw) == spec["sha256"], "Source SHA256 mismatch")
    return raw.decode("utf-8")


def schema_columns(sql, table):
    require(re.fullmatch(r"\w+", table), "Unsafe table identifier")
    pattern = re.compile(r"(?ms)^CREATE TABLE `" + re.escape(table) + r"`\s*\(\s*\n(?P<body>.*?)^\)")
    blocks = list(pattern.finditer(sql))
    require(len(blocks) == 1, "Expected exactly one CREATE TABLE")
    columns = re.findall(r"(?m)^\s*`([^`]+)`\s+", blocks[0]["body"])
    require(columns and len(columns) == len(set(columns)), "Missing/duplicate schema columns")
    require(REQUIRED <= set(columns), "Required ProfAff fields missing")
    return columns


def skip_space(text, index):
    while index < len(text) and text[index].isspace():
        index += 1
    return index


def literal(text, index):
    """Parse one MySQL literal, preserving unquoted numeric decimal spelling."""
    index = skip_space(text, index)
    require(index < len(text), "Truncated literal")
    if text[index] == "'":
        chars = []
        index += 1
        while index < len(text):
            char = text[index]
            if char == "\\":
                require(index + 1 < len(text), "Truncated MySQL escape")
                escaped = text[index + 1]
                require(escaped in ESCAPES, "Unsupported MySQL escape: " + repr(escaped))
                chars.append(ESCAPES[escaped])
                index += 2
            elif char == "'":
                if index + 1 < len(text) and text[index + 1] == "'":
                    chars.append("'")
                    index += 2
                else:
                    return "".join(chars), index + 1
            else:
                chars.append(char)
                index += 1
        raise ValueError("Unterminated SQL string")
    end = index
    while end < len(text) and text[end] not in ",)":
        end += 1
    token = text[index:end].strip()
    if token.upper() == "NULL":
        return None, end
    require(NUMBER.fullmatch(token) is not None, "Unsupported SQL expression: " + repr(token[:60]))
    return token, end


def tuples(text, start):
    """Yield literal tuples through the terminating semicolon, quote-aware."""
    index = skip_space(text, start)
    while True:
        require(index < len(text) and text[index] == "(", "Expected tuple opening")
        index += 1
        values = []
        while True:
            value, index = literal(text, index)
            values.append(value)
            index = skip_space(text, index)
            require(index < len(text), "Truncated tuple")
            if text[index] == ",":
                index += 1
            elif text[index] == ")":
                index += 1
                break
            else:
                raise ValueError("Expected comma or tuple close")
        yield values
        index = skip_space(text, index)
        require(index < len(text), "Missing INSERT terminator")
        if text[index] == ";":
            return
        require(text[index] == ",", "Expected comma between tuples")
        index = skip_space(text, index + 1)


def table_rows(sql, table, columns):
    """Yield row dictionaries and source INSERT/tuple ordinals without a DB."""
    insert_number = 0
    for match in INSERT.finditer(sql):
        if match["table"] != table:
            continue
        insert_number += 1
        if match["columns"] is None:
            order = columns
        else:
            raw = match["columns"]
            order = re.findall(r"`([^`]+)`", raw)
            require(re.sub(r"`[^`]+`|[\s,]", "", raw) == "", "Malformed INSERT column list")
            require(len(order) == len(set(order)) and set(order) == set(columns), "INSERT column mismatch")
        for ordinal, values in enumerate(tuples(sql, match.end()), 1):
            require(len(values) == len(order), "Tuple/schema length mismatch")
            yield dict(zip(order, values)), {"insert": insert_number, "tuple": ordinal}
    require(insert_number > 0, "No matching INSERT statements")


def decimal(value):
    return None if value is None else Decimal(value)


def number_text(value):
    require(math.isfinite(value), "Nonfinite derived result")
    return format(value, ".12g")


def derive(row, threshold, pdz_total_um):
    """Arithmetic only: no annotation action or physiological conclusion."""
    bi = decimal(row["DAPF_BI_norm_aver"])
    pkd = decimal(row["COMP_neglogKd"])
    peptide = decimal(row["DAPF_PEPconv_uM"])
    dapf_pkd = decimal(row["DAPF_neglogKd"])
    relation = "missing" if bi is None else ("below" if bi < threshold else "above" if bi > threshold else "equal")
    result = {
        "DAPF_BI_relation_to_threshold": relation,
        "COMP_pKd_encoding": "NULL" if pkd is None else "zero" if pkd == 0 else "nonzero",
        "COMP_Kd_uM_from_nonzero_pKd": number_text(10 ** (6 - float(pkd))) if pkd is not None and pkd > 0 else None,
    }
    # Eq.2 recomputation is meaningful only when the source reports a positive
    # DAPF pKd and a usable BI/conversion concentration. Never turn zero pKd into 1 M.
    if bi is not None and 0 < bi < 1 and peptide is not None and dapf_pkd is not None and dapf_pkd > 0:
        kd = (Decimal(1) - bi) * (peptide - bi * pdz_total_um) / bi
        require(kd > 0, "Invalid mass-action Kd")
        recalculated = 6 - math.log10(float(kd))
        result.update({
            "DAPF_Kd_uM_from_BI_Eq2": number_text(float(kd)),
            "DAPF_pKd_from_BI_Eq2": number_text(recalculated),
            "DAPF_pKd_absolute_difference": number_text(abs(recalculated - float(dapf_pkd))),
        })
    return result


def extract(sql, spec, table, pbm, uniprot, threshold, pdz_total_um, expected_count=None):
    columns = schema_columns(sql, table)
    selected = []
    scanned = 0
    for row, locator in table_rows(sql, table, columns):
        scanned += 1
        if row["PBM"] == pbm and row["PBM_uniprot"] == uniprot:
            selected.append({"source_locator": locator, "source_values": [row[key] for key in columns],
                             "derived": derive(row, threshold, pdz_total_um)})
    if expected_count is not None:
        require(len(selected) == expected_count, "Selected row count differs from independent expectation")
    pdz_index = columns.index("PDZ")
    selected.sort(key=lambda row: (row["source_values"][pdz_index], json.dumps(row["source_values"], ensure_ascii=True),
                                   row["source_locator"]["insert"], row["source_locator"]["tuple"]))
    relations = Counter(row["derived"]["DAPF_BI_relation_to_threshold"] for row in selected)
    encodings = Counter(row["derived"]["COMP_pKd_encoding"] for row in selected)
    method_values = [row["source_values"][columns.index("COMP_method")] for row in selected]
    methods = Counter("NULL" if value is None else value for value in method_values)
    n_values = sorted({row["source_values"][columns.index("DAPF_n")] for row in selected}, key=str)
    differences = [float(row["derived"]["DAPF_pKd_absolute_difference"]) for row in selected
                   if "DAPF_pKd_absolute_difference" in row["derived"]]
    return {
        "format_version": 1, "source": spec,
        "selection": {"table": table, "PBM": pbm, "PBM_uniprot": uniprot, "matching": "exact, case-sensitive"},
        "parameters": {"DAPF_BI_threshold": str(threshold), "PDZ_total_uM_for_Eq2_check": str(pdz_total_um)},
        "formulas": {"BI": "(I_total-I_depleted)/I_total",
                     "Kd_uM_from_BI": "(1-BI)*(PBM_total_uM-BI*PDZ_total_uM)/BI",
                     "pKd_from_Kd_uM": "6-log10(Kd_uM)", "Kd_uM_from_pKd": "10**(6-pKd)",
                     "PBM_total_uM_source": "DAPF_PEPconv_uM; preserve the per-row source value"},
        "counts": {"table_tuples_scanned": scanned, "selected": len(selected), "DAPF_BI_relations": dict(sorted(relations.items())),
                   "COMP_pKd_encodings": dict(sorted(encodings.items())), "COMP_methods": dict(sorted(methods.items())),
                   "DAPF_n_values": n_values, "DAPF_Eq2_checks": len(differences),
                   "maximum_absolute_DAPF_pKd_difference": number_text(max(differences)) if differences else None},
        "source_columns": columns, "rows": selected,
    }


def render(result):
    """Stable compact JSON: metadata indented, each extracted tuple on one line."""
    metadata = dict(result)
    rows = metadata.pop("rows")
    prefix = json.dumps(metadata, ensure_ascii=True, indent=2)[:-2]
    return prefix + ',\n  "rows": [\n' + ",\n".join("    " + json.dumps(row, ensure_ascii=True, separators=(",", ":")) for row in rows) + "\n  ]\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-spec", type=Path, required=True)
    parser.add_argument("--input-sql", type=Path)
    parser.add_argument("--table", default="PDZPBM")
    parser.add_argument("--pbm", required=True)
    parser.add_argument("--uniprot", required=True)
    parser.add_argument("--dapf-threshold", type=Decimal, required=True)
    parser.add_argument("--pdz-total-um", type=Decimal, required=True)
    parser.add_argument("--expected-count", type=int)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check-output", action="store_true", help="Compare with an existing output without writing")
    args = parser.parse_args()
    require(args.dapf_threshold >= 0 and args.pdz_total_um > 0, "Invalid scientific parameters")
    spec = json.loads(args.source_spec.read_text())
    sql = load_source(spec, args.input_sql)
    result = extract(sql, spec, args.table, args.pbm, args.uniprot, args.dapf_threshold, args.pdz_total_um, args.expected_count)
    serialized = render(result)
    require(json.loads(serialized) == result, "JSON serialization round-trip failed")
    if args.check_output:
        require(args.output.read_bytes() == serialized.encode(), "Existing output differs from fresh extraction")
    else:
        with args.output.open("x") as handle:
            handle.write(serialized)
    print(json.dumps({"output": str(args.output), "mode": "verified_existing" if args.check_output else "created", "bytes": len(serialized.encode()), "sha256": digest(serialized.encode()), "counts": result["counts"]}, indent=2))


if __name__ == "__main__":
    main()
