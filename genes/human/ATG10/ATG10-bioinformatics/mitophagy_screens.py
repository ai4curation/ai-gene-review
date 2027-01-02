"""Where does ATG10 rank in published CRISPR knockout screens of mitophagy?

Reads the complete gene-level score tables that BioGRID ORCS keeps for two studies and prints
one Markdown table per species:
  PMID:31723608 (Heo et al. 2019), human HeLa cells, three focused libraries
  PMID:31618756 (Hoshino et al. 2019), mouse C2C12 cells, one genome-wide library, seven assays
The archives are pinned to one ORCS release and streamed, not stored (standard library only):
    python mitophagy_screens.py human
    python mitophagy_screens.py mouse
"""

import sys
import tarfile
import urllib.request

RELEASE = "2.0.19"
URL = (
    "https://downloads.thebiogrid.org/Download/BioGRID-ORCS/Release-Archive/"
    f"BIOGRID-ORCS-{RELEASE}/BIOGRID-ORCS-ALL-{{}}-{RELEASE}.screens.tar.gz"
)
SPECIES = {"human": ("homo_sapiens", "31723608"), "mouse": ("mus_musculus", "31618756")}
OTHERS = ["ATG12", "ATG5", "ATG16L1", "ATG7", "ATG3", "PINK1", "PRKN"]
ALIASES = {"PARK2": "PRKN"}
CONTROL = "PINK1"  # positive control: the kinase that starts PINK1-PRKN mitophagy
# Short names for the assays; the key is a phrase from the ORCS notes on the screen.
READOUTS = {
    "altered fluorescence of matrix-targeted mKeima": "matrix mt-mKeima shift",
    "matrix GFP": "loss of matrix GFP",
    "outer membrane-targeted GFP": "loss of outer-membrane GFP",
    "mitotracker": "loss of MitoTracker signal",
    "low levels of the mitophagic flux": "low mt-mKeima flux (knockout lowers mitophagy)",
    "high levels of the mitophagic flux": "high mt-mKeima flux (knockout raises mitophagy)",
}


def read_table(text: str) -> list[dict[str, str]]:
    """Parse an ORCS tab-separated file whose header line starts with '#'.

    >>> read_table("#A\\tB\\n1\\t2\\n")
    [{'A': '1', 'B': '2'}]
    """
    lines = text.rstrip("\n").split("\n")
    header = lines[0].lstrip("#").split("\t")
    return [dict(zip(header, line.split("\t"))) for line in lines[1:]]


def rank(values: dict[str, float], gene: str, highest_first: bool) -> int:
    """Rank of a gene, 1 being the most extreme score.

    >>> rank({"a": -3.0, "b": 0.0, "c": 2.0}, "a", highest_first=False)
    1
    >>> rank({"a": -3.0, "b": 0.0, "c": 2.0}, "b", highest_first=True)
    2
    """
    own = values[gene]
    return 1 + sum(v > own if highest_first else v < own for v in values.values())


def scores(row: dict[str, str], names: list[str]) -> str:
    """Write out every score ORCS gives a gene in one screen, with its name.

    >>> scores({"SCORE.1": "0.0961", "SCORE.2": "-2.0815"}, ["pos Z-score", "neg Z-score", "-"])
    'pos Z-score 0.0961, neg Z-score -2.08'
    """
    return ", ".join(
        f"{n} {float(row[f'SCORE.{i}']):.3g}"
        for i, n in enumerate(names, 1)
        if n != "-"
    )


def fetch(
    archive: str, pmid: str
) -> tuple[list[dict[str, str]], dict[str, list[dict[str, str]]]]:
    """Stream one species archive; return the study's index rows and its complete score tables."""
    index: list[dict[str, str]] = []
    tables: dict[str, bytes] = {}
    request = urllib.request.Request(
        URL.format(archive), headers={"User-Agent": "mitophagy-screens/1.0"}
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        with tarfile.open(fileobj=response, mode="r|gz") as tar:
            for member in tar:
                if not member.isfile():
                    continue
                name = member.name.rsplit("/", 1)[-1]
                raw = tar.extractfile(member).read()
                if "INDEX" in name:
                    index = [
                        r for r in read_table(raw.decode()) if r["SOURCE_ID"] == pmid
                    ]
                else:
                    tables[name.split("SCREEN_")[1].split("-")[0]] = raw
                if index:  # once the index is read, keep only the study's own tables
                    wanted = {r["SCREEN_ID"] for r in index}
                    tables = {k: v for k, v in tables.items() if k in wanted}
                    if wanted <= tables.keys():
                        break
    return index, {k: read_table(v.decode()) for k, v in tables.items()}


def table_row(screen: dict[str, str], rows: list[dict[str, str]]) -> str:
    """One Markdown row: the assay, ATG10's result, the control's scores, and the partners' ranks."""
    genes = {
        ALIASES.get(r["OFFICIAL_SYMBOL"].upper(), r["OFFICIAL_SYMBOL"].upper()): r
        for r in rows
    }
    names = [screen[f"SCORE.{i}_TYPE"] for i in range(1, 6)]
    readout = next(
        (v for k, v in READOUTS.items() if k in screen["NOTES"]), screen["NOTES"]
    )
    library = screen["LIBRARY"].split(" targeted library")[0]
    cells = [
        screen["SCREEN_ID"],
        f"{library}, {len(genes)} genes",
        screen["CONDITION_NAME"].split(" (")[0],
        readout,
    ]
    control = scores(genes[CONTROL], names) if CONTROL in genes else "not in library"
    if "ATG10" not in genes:
        return "| " + " | ".join(cells + ["not in library", "", "", control, ""]) + " |"
    if (
        names[0].lower() == "mageck score"
    ):  # directional test: a small score is a strong hit
        column, highest = 1, False
    else:  # two Z-scores per gene: rank by the one, and in the direction, where Pink1 stands out most
        options = [
            (
                rank({g: float(r[f"SCORE.{c}"]) for g, r in genes.items()}, CONTROL, h),
                c,
                h,
            )
            for c, h in ((1, True), (2, False))
        ]
        _, column, highest = min(options)
    values = {g: float(r[f"SCORE.{column}"]) for g, r in genes.items()}
    place = {g: rank(values, g, highest) for g in ["ATG10", *OTHERS] if g in genes}
    others = ", ".join(
        f"{g} {place[g]}{' (hit)' if genes[g]['HIT'] == 'YES' else ''}"
        for g in OTHERS
        if g in genes
    )
    own = scores(genes["ATG10"], names)
    hit = "**hit**" if genes["ATG10"]["HIT"] == "YES" else "no hit"
    share = f"{place['ATG10']} (top {100 * place['ATG10'] / len(genes):.2g}%)"
    return "| " + " | ".join(cells + [hit, share, own, control, others]) + " |"


def main() -> None:
    archive, pmid = SPECIES[sys.argv[1]]
    index, tables = fetch(archive, pmid)
    print(
        "| ORCS screen | Library | Trigger | Readout | ATG10 | ATG10 rank | ATG10 scores "
        "| PINK1 scores (control) | Ranks of other genes |"
    )
    print("|---|---|---|---|---|---|---|---|---|")
    for screen in sorted(index, key=lambda r: int(r["SCREEN_ID"])):
        print(table_row(screen, tables[screen["SCREEN_ID"]]))


if __name__ == "__main__":
    main()
