"""Acat2 (mouse) bioinformatics checks.

1. Pairwise global identity between human ACAT2 (Q9BWD1), mouse Acat2 (Q8CAY6),
   mouse Acat3 (Q80X81) and rat Acat2 (Q5XI22), and whether the catalytic residues
   of human cytosolic thiolase (Cys92, His353, Cys383; PMID:15733928) are conserved
   at the aligned positions.
2. Lookup of Acat1, Acat2 and Acat3 (and the mm10 positions of Tcp1, Acat3, Acat2, Wtap) in the mouse MitoCarta3.0 inventory
   (Broad Institute, Mouse.MitoCarta3.0.xls, sheet "B Mouse All Genes").

Run from the repository root with the project Python (Biopython and requests are
project dependencies). Step 2 needs LibreOffice (`soffice`) to convert the .xls;
if it is absent the lookup is reported as not run.

    python genes/mouse/Acat2/Acat2-bioinformatics/run_analysis.py [workdir]

Downloads go to `workdir` (default: a temporary directory) and are not kept.
"""
from __future__ import annotations

import csv
import io
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import requests
from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

ACCESSIONS = {
    "human_ACAT2": "Q9BWD1",
    "mouse_Acat2": "Q8CAY6",
    "mouse_Acat3": "Q80X81",
    "rat_Acat2": "Q5XI22",
}
# Catalytic residues of human cytosolic thiolase (UniProt Q9BWD1 ACT_SITE/SITE; PMID:15733928)
CATALYTIC = {92: "C", 353: "H", 383: "C"}
MITOCARTA_URL = "https://personal.broadinstitute.org/scalvo/MitoCarta3.0/Mouse.MitoCarta3.0.xls"


def fetch_seq(acc: str):
    r = requests.get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta", timeout=60)
    r.raise_for_status()
    return next(SeqIO.parse(io.StringIO(r.text), "fasta"))


def align(a: str, b: str):
    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    aln = aligner.align(a, b)[0]
    # map positions of a (1-based) to residues of b
    mapping = {}
    ident = 0
    aligned_cols = 0
    for (a0, a1), (b0, b1) in zip(*aln.aligned):
        for i, j in zip(range(a0, a1), range(b0, b1)):
            mapping[i + 1] = (j + 1, b[j])
            aligned_cols += 1
            if a[i] == b[j]:
                ident += 1
    return ident, aligned_cols, mapping


def part1():
    seqs = {k: str(fetch_seq(v).seq) for k, v in ACCESSIONS.items()}
    print("## 1. Pairwise identity and catalytic residues\n")
    for k, v in ACCESSIONS.items():
        print(f"- {k} ({v}): {len(seqs[k])} aa")
    print()
    ref = seqs["human_ACAT2"]
    for pos, aa in CATALYTIC.items():
        assert ref[pos - 1] == aa, f"human ACAT2 residue {pos} is {ref[pos-1]}, expected {aa}"
    names = list(ACCESSIONS)
    print("| pair | identical | aligned | identity |")
    print("|---|---|---|---|")
    for i, x in enumerate(names):
        for y in names[i + 1:]:
            ident, cols, _ = align(seqs[x], seqs[y])
            print(f"| {x} vs {y} | {ident} | {cols} | {ident / cols:.3f} |")
    print()
    print("Human ACAT2 catalytic residues at the aligned positions of each other sequence:\n")
    for other in names[1:]:
        _, _, mapping = align(ref, seqs[other])
        cells = []
        for pos, aa in CATALYTIC.items():
            tgt = mapping.get(pos)
            cells.append(f"{aa}{pos} -> {tgt[1]}{tgt[0]}" if tgt else f"{aa}{pos} -> gap")
        print(f"- {other}: " + "; ".join(cells))
    print()


def part2(workdir: Path):
    print("## 2. MitoCarta3.0 (mouse) lookup\n")
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        print("Not run: LibreOffice (soffice) is not installed, so the .xls cannot be converted.")
        return
    xls = workdir / "Mouse.MitoCarta3.0.xls"
    r = requests.get(MITOCARTA_URL, timeout=300)
    r.raise_for_status()
    xls.write_bytes(r.content)
    outdir = workdir / "csv"
    subprocess.run(
        [soffice, "--headless", "--convert-to",
         "csv:Text - txt - csv (StarCalc):44,34,76,1,,0,false,true,false,false,false,-1",
         "--outdir", str(outdir), str(xls)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600,
    )
    sheet = next(outdir.glob("*B Mouse All Genes.csv"))
    fields = ["Symbol", "UniProt", "HumanOrthologGeneID", "MitoCarta3.0_List",
              "MitoCarta3.0_Evidence", "MitoCarta2.0_List", "MitoCarta2.0_Score",
              "MitoCarta2.0_FDR", "TargetP_Score", "MSMS_NUM_TISSUES"]
    print("| " + " | ".join(fields) + " |")
    print("|" + "---|" * len(fields))
    with sheet.open(encoding="utf-8", errors="replace") as fh:
        for row in csv.DictReader(fh):
            if row["Symbol"] in ("Acat1", "Acat2", "Acat3"):
                print("| " + " | ".join(row.get(f, "") for f in fields) + " |")
    print()
    print("Genomic positions (mm10, from the same sheet):\n")
    print("| Symbol | chromosome | start | stop |")
    print("|---|---|---|---|")
    with sheet.open(encoding="utf-8", errors="replace") as fh:
        rows = [r for r in csv.DictReader(fh) if r["Symbol"] in ("Tcp1", "Acat3", "Acat2", "Wtap")]
    for row in sorted(rows, key=lambda r: int(r["mm10_Start"])):
        print(f"| {row['Symbol']} | {row['mm10_Chromosome']} | {row['mm10_Start']} | {row['mm10_Stop']} |")
    print()
    print(f"Source: {MITOCARTA_URL} (sheet 'B Mouse All Genes').")


def main():
    if len(sys.argv) > 1:
        workdir = Path(sys.argv[1])
        workdir.mkdir(parents=True, exist_ok=True)
        cleanup = False
    else:
        workdir = Path(tempfile.mkdtemp())
        cleanup = True
    try:
        part1()
        part2(workdir)
    finally:
        if cleanup:
            shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
