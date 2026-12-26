"""Map every published tdp2b and tdp2a morpholino onto the zebrafish genes.

Two studies silenced zebrafish tdp2b. Esguerra et al. 2007 (PMID:18039968) used
three morpholinos (ZFIN MO1-MO3 for tdp2b) and reported gastrulation and
left-right phenotypes; Anticevic et al. 2024 (PMID:39228401) used one
translation-blocking morpholino (ZFIN MO4-tdp2b), saw no gross phenotype, and
argued the 2007 reagents were design-flawed. That argument names only two
morpholinos, so this script places all of them.

For each morpholino the script reports, per Ensembl transcript of each gene,
the best match (fewest mismatches, either strand) and its position relative to
the annotated start codon and to the exon boundaries. Morpholino sequences are
taken verbatim from the ZFIN Morpholinos.txt download (ids in MORPHOLINOS).

Run from the repository root:
    uv run python genes/DANRE/tdp2/tdp2-bioinformatics/morpholino_map.py
"""

import json
import time
import urllib.request

# ZFIN id, name, sequence (5'->3' as ordered, i.e. antisense to the transcript)
MORPHOLINOS = [
    ("ZDB-MRPHLNO-080307-1", "MO1-tdp2b", "TTAAAGCTCTCTCCATGTCCCACTC", "PMID:18039968"),
    ("ZDB-MRPHLNO-080309-1", "MO2-tdp2b", "CGCTGTCCGATCCAGATACAAAGGC", "PMID:18039968"),
    ("ZDB-MRPHLNO-080309-2", "MO3-tdp2b", "TACCTGACAAAACAGTGTTGGACAT", "PMID:18039968"),
    ("ZDB-MRPHLNO-250225-2", "MO4-tdp2b", "TCACAGTTTAATATAACGGCGGGCT", "PMID:39228401"),
    ("ZDB-MRPHLNO-250225-1", "MO1-tdp2a", "TGCGATCTTTGACATACCTTCCAGA", "PMID:39228401"),
]
GENES = ("tdp2b", "tdp2a")


def get(path: str):
    last = None
    for _ in range(5):
        try:
            req = urllib.request.Request(
                "https://rest.ensembl.org" + path,
                headers={"Content-Type": "application/json"},
            )
            return json.load(urllib.request.urlopen(req, timeout=60))
        except Exception as exc:  # network flake; retry
            last = exc
            time.sleep(3)
    raise last


def revcomp(s: str) -> str:
    return s.translate(str.maketrans("ACGT", "TGCA"))[::-1]


def best_match(hay: str, needle: str):
    """(mismatches, 0-based start) of the best ungapped match."""
    return min(
        (sum(a != b for a, b in zip(hay[i : i + len(needle)], needle)), i)
        for i in range(len(hay) - len(needle) + 1)
    )


def main() -> None:
    for symbol in GENES:
        gene = get(f"/lookup/symbol/danio_rerio/{symbol}?expand=1")
        print(f"\n## {symbol} {gene['id']} ({gene['assembly_name']}) "
              f"chr{gene['seq_region_name']}:{gene['start']}-{gene['end']} strand {gene['strand']}")
        for tr in gene["Transcript"]:
            if tr["biotype"] != "protein_coding":
                continue
            cdna = get(f"/sequence/id/{tr['id']}?type=cdna")["seq"].upper()
            cds = get(f"/sequence/id/{tr['id']}?type=cds")["seq"].upper()
            atg = cdna.find(cds)  # 0-based cDNA index of the A of the start codon
            strand = gene["strand"]
            exons = sorted(tr["Exon"], key=lambda e: e["start"] * strand)
            ends, cum = [], 0
            for exon in exons:
                cum += exon["end"] - exon["start"] + 1
                ends.append(cum)  # 1-based cDNA coordinate of each exon's last base
            print(f"- transcript {tr['id']} canonical={bool(tr.get('is_canonical'))} "
                  f"cDNA {len(cdna)} nt, start codon at cDNA {atg + 1}, exon ends {ends[:6]}")
            for zfin, name, seq, src in MORPHOLINOS:
                target = revcomp(seq)  # the transcript sequence the MO hybridises to
                mism, pos = best_match(cdna, target)
                spans = [e for e in ends[:-1] if pos < e <= pos + len(target) - 1]
                print(f"    {name:11s} {zfin:21s} {src:15s} "
                      f"mismatches {mism}, cDNA {pos + 1}-{pos + len(target)}, "
                      f"{pos - atg:+d} from the start codon"
                      + (f", spans exon junction after cDNA {spans}" if spans else ""))


if __name__ == "__main__":
    main()
