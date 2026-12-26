"""Map the five P. trichocarpa METK cDNAs to the Nisqually-1 chromosomes.

Question: are METK3 (A9PEK8) and METK5 (A9PHE9), whose proteins are almost
identical, two genes or two cDNA versions of one locus?

Method (standard library only):
1. Download each UniProt-cited cDNA and chromosomes 1-19 from ENA.
2. Find exact shared 20-mers on both strands, cluster them (gap < 5 kb) and report
   clusters that cover at least 30% of a cDNA.
3. For every position where the METK3 and METK5 cDNAs differ, ask which version the
   genome has at the shared locus, using the flanking sequence.

Usage: python3 map_metk_loci.py [--cache DIR] [--jobs 4] > results.tsv
Chromosome files (about 400 MB) go to the cache directory and are not committed.
"""
import argparse
import difflib
import sys
import urllib.request
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ENA = "https://www.ebi.ac.uk/ena/browser/api/fasta/{}"
CDNA = {"METK1": "EF144263", "METK2": "EF146533", "METK3": "EF146764",
        "METK4": "EF147776", "METK5": "EF147800"}
CHROMOSOMES = [f"CM{n:06d}" for n in range(9290, 9309)]
K = 20
MAX_GAP = 5000
MIN_COVERAGE = 0.30
FLANK = 12


def fetch(accession: str, cache: Path) -> tuple[str, str]:
    path = cache / f"{accession}.fa"
    if not path.exists():
        with urllib.request.urlopen(ENA.format(accession), timeout=300) as fh:
            path.write_bytes(fh.read())
    lines = path.read_text().splitlines()
    if not lines or not lines[0].startswith(">"):
        raise SystemExit(f"{accession}: ENA did not return FASTA")
    return lines[0][1:], "".join(lines[1:]).upper()


def revcomp(s: str) -> str:
    return s[::-1].translate(str.maketrans("ACGTN", "TGCAN"))


def scan(args: tuple[str, str]) -> list[tuple]:
    chromosome, cache = args
    cache = Path(cache)
    header, genome = fetch(chromosome, cache)
    index = defaultdict(list)
    lengths = {}
    for name, acc in CDNA.items():
        seq = fetch(acc, cache)[1]
        lengths[name] = len(seq)
        for strand, s in (("+", seq), ("-", revcomp(seq))):
            for i in range(len(s) - K + 1):
                index[s[i:i + K]].append((name, strand, i))
    hits = defaultdict(list)
    get = index.get
    for i in range(len(genome) - K + 1):
        found = get(genome[i:i + K])
        if found:
            for name, strand, j in found:
                hits[name, strand].append((i, j))
    rows = []
    for (name, strand), pairs in hits.items():
        clusters = [[pairs[0]]]
        for pair in pairs[1:]:
            if pair[0] - clusters[-1][-1][0] < MAX_GAP:
                clusters[-1].append(pair)
            else:
                clusters.append([pair])
        for c in clusters:
            covered = set()
            for _, j in c:
                covered.update(range(j, j + K))
            fraction = len(covered) / lengths[name]
            if fraction >= MIN_COVERAGE:
                rows.append((name, header.split("|")[2].split()[0], header.split("chromosome ")[1].split(",")[0],
                             strand, c[0][0] + 1, c[-1][0] + K, len(covered), lengths[name], round(fraction, 3)))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path(".cache"))
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    for acc in CDNA.values():
        fetch(acc, args.cache)

    print("## loci: exact 20-mer clusters covering >= 30% of the cDNA")
    print("cdna\tchromosome_accession\tchromosome\tstrand\tstart\tend\tbases_in_exact_20mers\tcdna_length\tfraction")
    rows = []
    with ProcessPoolExecutor(args.jobs) as pool:
        for result in pool.map(scan, [(c, str(args.cache)) for c in CHROMOSOMES]):
            rows.extend(result)
    for row in sorted(rows, key=lambda r: (r[0], -r[8])):
        print(*row, sep="\t")

    best = {r[0]: r for r in sorted(rows, key=lambda r: r[8])}
    a, b = best.get("METK3"), best.get("METK5")
    print("\n## METK3 and METK5 cDNA differences, and the version present in the genome")
    if not a or not b or a[1] != b[1] or a[5] < b[4] or b[5] < a[4]:
        print("best loci do not overlap; no comparison made")
        return
    genome = fetch(a[1].split(".")[0], args.cache)[1]
    region = genome[min(a[4], b[4]) - 200:max(a[5], b[5]) + 200]
    if a[3] == "-":
        region = revcomp(region)
    s3, s5 = fetch(CDNA["METK3"], args.cache)[1], fetch(CDNA["METK5"], args.cache)[1]
    print("metk3_pos\tmetk5_pos\tmetk3\tmetk5\tgenome_has")
    matcher = difflib.SequenceMatcher(None, s3, s5, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        has3 = s3[max(0, i1 - FLANK):i2 + FLANK] in region
        has5 = s5[max(0, j1 - FLANK):j2 + FLANK] in region
        verdict = {(1, 0): "METK3", (0, 1): "METK5", (1, 1): "both", (0, 0): "neither"}[has3, has5]
        print(i1 + 1, j1 + 1, s3[i1:i2] or "-", s5[j1:j2] or "-", verdict, sep="\t")


if __name__ == "__main__":
    sys.exit(main())
