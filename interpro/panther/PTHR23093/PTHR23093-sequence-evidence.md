# ERICH6 family sequences and location mappings

The PANTHER 19.0 tree rooted at PTN007733316 includes 53 sequences in seven subfamilies. Human ERICH6, ERICH6B and FAM194C belong to SF11, SF17 and SF20, respectively.

Subfamily | Number of leaves | Species codes in tree order
---|---:|---
SF11 | 13 | HUMAN, PANTR, GORGO, MACMU, MOUSE, RAT, BOVIN, PIG, HORSE, FELCA, CANLF, MONDO, ORNAN
SF16 | 6 | FELCA, LEPOC, BRAFL, STRPU, TRIAD, CHLRE
SF17 | 9 | HUMAN, PANTR, GORGO, MACMU, MOUSE, HORSE, FELCA, CANLF, ORNAN
SF18 | 8 | CHICK, ANOCA, DANRE, LEPOC, STRPU, ANOGA, NEMVE, TRIAD
SF20 | 13 | HUMAN, PANTR, GORGO, MACMU, MOUSE, RAT, BOVIN, HORSE, FELCA, CANLF, MONDO, ORNAN, ANOCA
SF21 | 2 | XENLA, XENTR
SF22 | 2 | XENLA, XENTR

## Predicted FAM194C membrane segment

The reference segment is residues 778–798 of Q8ND61. The comparison uses full-length PANTHER 19.0 release sequences from ai_gene_review.etl.panther_release.PantherRelease.sequences("PTHR23093"). Each target was aligned separately to Q8ND61 with Bio.Align.PairwiseAligner in global mode, BLOSUM62, gap open −10, extension −0.5. In the first optimal alignment, select columns with zero-based reference indices 777 through 797. A dash denotes a gap in the target. Run `uv run python interpro/panther/PTHR23093/compare_membrane_segment.py` from the repository root with the PANTHER 19.0 sequence archive available. Human ERICH6 and ERICH6B are shorter than FAM194C. A gap in these global alignments is sensitive to placement and cannot establish loss of a helix.

Q8ND61 | VVQGMILMFAGGKLIFGGRVL

Q7L0X2 | ---------------------

Q5W0A0 | YIQ--VQIRSQDKIIF-----

Q8CDN1 | VIHGMVLMFAGGKLLFGGCVL

The same script reports release sequence lengths and TRANSMEM features in the three tracked human UniProt records. Unannotated means that the record contains no such feature.

Q8ND61 | 904 aa | TRANSMEM: 778..798

Q7L0X2 | 663 aa | TRANSMEM: unannotated

Q5W0A0 | 696 aa | TRANSMEM: unannotated

## UniProt subcellular location to GO

Source https://current.geneontology.org/ontology/external2go/uniprot-sl2go. The source vocabulary maps the following terms.

UniProtKB-SubCell:SL-0191 Nucleus > GO:nucleus ; GO:0005634

UniProtKB-SubCell:SL-0162 Membrane > GO:membrane ; GO:0016020
