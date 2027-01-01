"""Rebuild PTHR10881-GOLGA8AB-evidence.tsv on stdout using Biopython and PyYAML."""

from io import StringIO
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree

import yaml
from Bio import SeqIO
from Bio.Align import PairwiseAligner


GENE_DIR = Path(__file__).resolve().parents[3] / "genes" / "human"
SYMBOLS = ("GOLGA8A", "GOLGA8B")


def row(*fields):
    print("\t".join(map(str, fields)))


def main():
    print("# PANTHER family assignments. Compare the exact PANTHER 19 tree leaf (gene phylo extract) "
          "with the DR PANTHER subfamily in the tracked Swiss-Prot record. The last 30 residues "
          "are from the canonical SQ record.")
    row("symbol", "accession", "tree_leaf", "tree_subfamily", "Swiss-Prot_DR_subfamily", "canonical_C_terminal_30")
    proteins = []
    for symbol in SYMBOLS:
        folder = GENE_DIR / symbol
        protein = SeqIO.read(folder / f"{symbol}-uniprot.txt", "swiss")
        proteins.append(protein)
        tree = yaml.safe_load((folder / f"{symbol}-phylo.yaml").read_text())["trees"][0]
        subfamily = next(ref.split(":", 1)[1] for ref in protein.dbxrefs if ref.startswith("PANTHER:PTHR10881:SF"))
        row(symbol, protein.id, tree["target"]["leaf"], tree["target"]["subfamily"], subfamily, protein.seq[-30:])

    print("\n# ENA EMBL records at https://www.ebi.ac.uk/ena/browser/api/embl/{accession}. "
          "The paper identifier, CDS protein identifier and peptide are from the deposited record. "
          "Pairwise global alignment of its complete CDS translation to each displayed Swiss-Prot sequence, "
          "using Biopython PairwiseAligner (match 2, mismatch -1, gap open -8, extend -0.1). "
          "Counts are identical residues / substitutions / gap columns.")
    row("ENA", "CDS_protein", "publication_or_submission", "length_aa", "vs_A7E2F4", "vs_A8MQT2", "CDS_C_terminal_30")
    aligner = PairwiseAligner(mode="global", match_score=2, mismatch_score=-1,
                              open_gap_score=-8, extend_gap_score=-0.1)
    for accession in ("AF163441", "AF164622", "AF204231"):
        with urlopen(f"https://www.ebi.ac.uk/ena/browser/api/embl/{accession}.1", timeout=60) as stream:
            clone = SeqIO.read(StringIO(stream.read().decode()), "embl")
        cds = next(feature.qualifiers for feature in clone.features if feature.type == "CDS")
        peptide = cds["translation"][0]
        publication = next((r.pubmed_id for r in clone.annotations["references"] if r.pubmed_id),
                           "unpublished GM88 submission")
        counts = []
        for protein in proteins:
            count = aligner.align(protein.seq, peptide)[0].counts()
            counts.append(f"{count.identities}/{count.mismatches}/{count.gaps}")
        row(accession, cds["protein_id"][0], publication, len(peptide), *counts, peptide[-30:])

    print("\n# Human Protein Atlas ICC/IF. Both XML records give the same antibody and selected images. "
          "All reported ICC/IF locations are included below.")
    row("symbol", "ENSG", "antibody", "entry_reliability", "cell_line", "Cellosaurus", "all_locations")
    for symbol, protein in zip(SYMBOLS, proteins):
        ensembl = next(ref.split(":")[1] for ref in protein.dbxrefs if ref.startswith("HPA:"))
        url = f"https://www.proteinatlas.org/{ensembl}.xml"
        with urlopen(url, timeout=60) as stream:
            entry = ElementTree.parse(stream).find("entry")
        print("#", url)
        assay = entry.find("cellExpression")
        for antibody in entry.findall("antibody"):
            for data in antibody.findall("cellExpression/subAssay/data"):
                cell = data.find("cellLine")
                locations = ", ".join(location.text for location in data.findall("location"))
                row(symbol, ensembl, antibody.attrib["id"], assay.findtext("verification"),
                    cell.text, cell.attrib["cellosaurusID"], locations)
        print(assay.findtext("summary"))


if __name__ == "__main__":
    main()
