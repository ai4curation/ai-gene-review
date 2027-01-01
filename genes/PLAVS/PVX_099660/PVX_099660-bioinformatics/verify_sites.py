"""Verify substrate residue claims against UniProt and the archived alignment."""

from pathlib import Path
from tempfile import TemporaryDirectory

import yaml
from Bio import AlignIO

from ai_gene_review.validation.family_residue_validator import SequenceCache
from ai_gene_review.validation.gene_residue_claims import ClaimOutcome, check_claim

folder = Path(__file__).resolve().parent
alignment = AlignIO.read(folder / "k40-windows.aln.fasta", "fasta")
rows = {record.id: str(record.seq) for record in alignment}
claims = yaml.safe_load((folder / "substrate-sites.yaml").read_text())

with TemporaryDirectory() as directory:
    cache = SequenceCache(Path(directory))
    cache.prefetch(rows)
    for accession, row in rows.items():
        if row.replace("-", "") != cache.get(accession)[:60]:
            raise ValueError(f"Window differs from UniProt for {accession}")
    for claim in claims:
        columns = []
        for side in ("anchor", "target"):
            site = claim[side]
            row = rows[site["accession"].split(":")[-1]]
            positions = [i for i, residue in enumerate(row) if residue != "-"]
            columns.append(positions[site["position"] - 1])
        if columns[0] != columns[1]:
            raise ValueError(f"Claimed positions align to different columns: {columns}")
        substrate = claim["target"]["accession"]
        for check in check_claim(claim, substrate, substrate, "GO:0019799", cache):
            print(check)
            if check.outcome != ClaimOutcome.PASS:
                raise ValueError(check.detail)
        print(f"{substrate}: {claim['claim_type']} at alignment column {columns[0] + 1}")
