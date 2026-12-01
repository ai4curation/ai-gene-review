"""Compare Proteostasis Network (PN) placements with cached GO-CAM models.

Two commands, both run from the repository root:

``model``
    Print each activity of one or more cached GO-CAMs with its causal edges,
    next to the PN Class > Group placements of the gene that enables it::

        uv run python projects/PROTEOSTASIS/scripts/pn_gocam_alignment.py model 646ff70100002557

``gaps``
    For named sets of PN machinery, list which genes enable any activity in a
    human GO-CAM, and which models carry them::

        uv run python projects/PROTEOSTASIS/scripts/pn_gocam_alignment.py gaps

Genes are matched by symbol, because PN rows sometimes use a different UniProt
accession from the one a GO-CAM uses (RB1CC1, ATG2A and ATG4D, for example).
"""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

import openpyxl
import typer
import yaml

WORKBOOK = Path(
    "projects/PROTEOSTASIS/references/proteostasis_network_annotation_4_3_11_2026_0417.xlsx"
)
GOCAM_DIR = Path("gocams")
GOCAM_INDEX = GOCAM_DIR / "index.tsv"
HUMAN = "NCBITaxon:9606"

RELATIONS = {
    "RO:0002629": "directly positively regulates",
    "RO:0002630": "directly negatively regulates",
    "RO:0002413": "provides input for",
    "RO:0002304": "causally upstream of, positive effect",
    "RO:0002305": "causally upstream of, negative effect",
    "RO:0002411": "causally upstream of",
    "RO:0002213": "positively regulates",
    "RO:0002212": "negatively regulates",
}

# PN machinery with ordered steps, by human gene symbol.
GAP_SETS: dict[str, list[str]] = {
    "SRP targeting and SEC61 translocation": (
        "SRP54 SRP19 SRP14 SRP9 SRP68 SRP72 SRPRA SRPRB SEC61A1 SEC61B SEC61G "
        "SEC62 SEC63 SSR1 SSR2 SSR3 SSR4"
    ).split(),
    "Signal peptidase": "SEC11A SEC11C SPCS1 SPCS2 SPCS3".split(),
    "GET tail-anchored insertion": "SGTA BAG6 GET4 UBL4A GET3 GET1 CAMLG".split(),
    "EMC membrane-protein insertion": "EMC1 EMC2 EMC3 EMC4 EMC6 EMC7 EMC10".split(),
    "OST N-glycosylation": "STT3A STT3B RPN1 RPN2 DDOST DAD1 OSTC".split(),
    "Calnexin/calreticulin cycle": "CANX CALR MOGS GANAB UGGT1 PDIA3".split(),
    "ERAD (HRD1 complex and mannose trimming)": (
        "SYVN1 SEL1L HERPUD1 DERL1 DERL2 OS9 ERLEC1 UBE2J1 AMFR FAF2 "
        "MAN1B1 EDEM1 EDEM2 EDEM3"
    ).split(),
    "Ribosome-associated quality control": (
        "ZNF598 ASCC2 ASCC3 NEMF LTN1 ANKZF1 GCN1 RNF14 RNF25 PELO HBS1L GIGYF2 EIF4E2"
    ).split(),
    "Proteasome assembly": "PSMG1 PSMG2 PSMG3 PSMG4 POMP PSMD5 PSMD9 PSMD10".split(),
    "CCT/TRiC chaperonin": "TCP1 CCT2 CCT3 CCT4 CCT5 CCT6A CCT7 CCT8".split(),
    "HSP70 cycle": "HSPA8 HSPA1A DNAJB1 DNAJA1 BAG1 HSPH1 HSPBP1 STIP1 STUB1".split(),
    "HSP90 cycle": "HSP90AA1 HSP90AB1 CDC37 AHSA1 PTGES3 FKBP4".split(),
    "Autophagic lysosome reformation": "SPG11 ZFYVE26 PIP5K1B KIF5B DNM2 CLTC SPNS1".split(),
    "Mitochondrial import (TOM/TIM23)": (
        "TOMM20 TOMM22 TOMM40 TIMM23 TIMM17A TIMM50 TIMM44 PAM16 DNAJC19"
    ).split(),
}

app = typer.Typer(help=__doc__, no_args_is_help=True)


def pn_placements(workbook: Path = WORKBOOK) -> dict[str, list[str]]:
    """Map gene symbol to its PN 'Class > Group' placements."""
    sheet = openpyxl.load_workbook(workbook, read_only=True)["DENSE"]
    placements: dict[str, list[str]] = defaultdict(list)
    for row in sheet.iter_rows(min_row=2, values_only=True):
        symbol, branch, pn_class, group = row[4], row[8], row[9], row[10]
        if symbol and branch:
            placements[str(symbol)].append(f"{pn_class} > {group}")
    return placements


def gocam_index(index: Path = GOCAM_INDEX) -> list[dict[str, str]]:
    """Load the GO-CAM activity index."""
    with index.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def symbol_of(gene_label: str) -> str:
    """Return the symbol from an index gene label such as ``'ULK1 Hsap'``.

    >>> symbol_of("ULK1 Hsap")
    'ULK1'
    """
    return gene_label.split(" ")[0]


@app.command()
def model(model_ids: list[str]) -> None:
    """Print activities and causal edges of GO-CAMs beside PN placements."""
    placements = pn_placements()
    by_activity = {row["activity_id"]: row for row in gocam_index()}
    for model_id in model_ids:
        doc = yaml.safe_load(
            (GOCAM_DIR / model_id / f"{model_id}-src.yaml").read_text()
        )
        print(f"### {model_id}  {doc['title']}")
        label = {
            a["id"]: f"{symbol_of(by_activity[a['id']]['gene_label'])} "
            f"[{by_activity[a['id']]['mf_label']}]"
            for a in doc["activities"]
            if a["id"] in by_activity
        }
        for activity in doc["activities"]:
            if activity["id"] not in label:
                continue
            symbol = symbol_of(by_activity[activity["id"]]["gene_label"])
            pn = "; ".join(placements.get(symbol, ["not in PN"]))
            print(f"  {label[activity['id']]}\n      PN: {pn}")
            for edge in activity.get("causal_associations") or []:
                relation = RELATIONS.get(edge["predicate"], edge["predicate"])
                target = label.get(
                    edge["downstream_activity"], edge["downstream_activity"]
                )
                print(f"      --{relation}--> {target}")


@app.command()
def gaps() -> None:
    """List human GO-CAM coverage for each named set of PN machinery."""
    models_by_symbol: dict[str, set[str]] = defaultdict(set)
    for row in gocam_index():
        if row["taxon"] == HUMAN:
            models_by_symbol[symbol_of(row["gene_label"])].add(row["model_title"])
    for name, symbols in GAP_SETS.items():
        covered = [s for s in symbols if s in models_by_symbol]
        print(f"## {name}: {len(covered)}/{len(symbols)} genes in a human GO-CAM")
        for symbol in covered:
            for title in sorted(models_by_symbol[symbol]):
                print(f"    {symbol}: {title}")


if __name__ == "__main__":
    app()
