"""Identify uL18 chains by SIFTS and measure the plant mitochondrial RNA interfaces."""

from io import StringIO

from Bio import SeqIO
from Bio.Align import PairwiseAligner

from structures import coordinates, get, measure

API = "https://www.ebi.ac.uk/pdbe/api/"


def mitochondrial_rrnas():
    ref = "JF920286.1"
    record = SeqIO.read(
        StringIO(get("https://www.ebi.ac.uk/ena/browser/api/embl/" + ref).text), "embl"
    )
    return {
        f.qualifiers["product"][0]: str(f.extract(record.seq)).upper().replace("T", "U")
        for f in record.features
        if f.type == "rRNA"
    }


def main():
    for pdb, accession in (("4YBB", "P0C018"), ("5MLC", "P82195"), ("6XYW", "Q8LDK5")):
        code = pdb.lower()
        maps = get(f"{API}mappings/uniprot/{code}").json()[code]["UniProt"][accession][
            "mappings"
        ]
        mols = get(f"{API}pdb/entry/molecules/{code}").json()[code]
        (protein_entity,) = {str(segment["entity_id"]) for segment in maps}
        (protein,) = [mol for mol in mols if str(mol["entity_id"]) == protein_entity]
        chains = sorted({segment["chain_id"] for segment in maps})
        taxa = sorted(
            {source["organism_scientific_name"] for source in protein["source"]}
        )
        print(
            "protein",
            pdb,
            accession,
            ",".join(chains),
            protein["molecule_name"][0],
            ",".join(taxa),
            sep="\t",
        )
        if pdb != "6XYW":
            continue
        particle = coordinates(pdb, None)
        (pchain,) = chains
        genes = mitochondrial_rrnas()
        aligner = PairwiseAligner(
            mode="global",
            match_score=2,
            mismatch_score=-1,
            open_gap_score=-5,
            extend_gap_score=-1,
        )
        for mol in mols:
            if mol["molecule_type"] != "polyribonucleotide":
                continue
            seq = mol["sequence"].upper().replace("T", "U")
            ranked = sorted(
                genes, key=lambda gene: aligner.score(genes[gene], seq), reverse=True
            )
            name = ranked[0]
            aln = aligner.align(genes[name], seq)[0]
            count = aln.counts()
            ident = count.identities
            pair = ident + count.mismatches
            (c,) = mol["in_chains"]
            print(
                "rRNA",
                pdb,
                c,
                mol["molecule_name"][0],
                name,
                "JF920286.1",
                "entity length",
                len(seq),
                "reference length",
                len(genes[name]),
                "paired",
                pair,
                "identical",
                ident,
                sep="\t",
            )
            if ident / len(seq) < 0.90:
                raise ValueError(
                    f"Check {pdb} chain {c}: {name} matches {ident}/{len(seq)}"
                )
            if name in ("5S ribosomal RNA", "26S ribosomal RNA"):
                measure(pdb, name, pchain, particle[pchain], c, particle[c])


if __name__ == "__main__":
    main()
