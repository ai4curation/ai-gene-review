"""Report the actual C termini of PTHR22545 reference sequences (PANTHER 19.0)."""
from ai_gene_review.etl.panther_release import PantherRelease

sequences = PantherRelease().sequences('PTHR22545')
print('Species\tAccession\tLength\tC-terminal 10 residues')
for identifier, sequence in sorted(sequences.items()):
    species, _, record = identifier.split('|')
    accession = record.removeprefix('UniProtKB=')
    print(f'{species}\t{accession}\t{len(sequence)}\t{sequence[-10:]}')
