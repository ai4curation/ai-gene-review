"""Print C-terminal triplets and their unambiguous PANTHER 19.0 alignment columns."""
import re
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

release = PantherRelease()
family = "PTHR15960"
rows = release.alignment(family)
human = Path(__file__).resolve().parents[2]
for gene, accession in [("UBAP1", "Q9NZ09"), ("UBAP1L", "F5GYI3")]:
    [(family_id, leaf)] = [hit for hit in release.locate_accession(accession) if hit[0] == family]
    record = (human / gene / f"{gene}-uniprot.txt").read_text()
    sequence_block = record.split("\nSQ   SEQUENCE", 1)[1].split("\n", 1)[1].split("//", 1)[0]
    sequence = "".join(sequence_block.split())
    embedding = embed_row(rows[leaf], sequence)
    if embedding is None:
        raise ValueError(f"Alignment and canonical sequence disagree for {accession}")
    for match in re.compile("[LM]G[FY]").finditer(sequence, max(0, len(sequence) - 125)):
        start, end = match.start() + 1, match.end()
        columns = []
        for position in range(start, end + 1):
            column = column_of_position(embedding, position)
            if column is None or not embedding[column][1]:
                raise ValueError(f"Ambiguous or missing column for {accession} residue {position}")
            columns.append(str(column + 1))
        print(accession, gene, leaf, match.group(), f"{start}-{end}", ",".join(columns))
