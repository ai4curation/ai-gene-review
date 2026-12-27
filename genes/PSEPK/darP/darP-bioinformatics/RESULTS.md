# DarP in the bacterial pre-50S particle

KT2440 Q88PA9 and E. coli P0A8X0 share 66 identities across 169 aligned positions (lengths 173 and 183).

In 7BL5 the closest modeled heavy atoms of E. coli YjgA and 23S ribosomal RNA (chain EA) are 2.3 Å apart. Of 48 YjgA positions within 5 Å, 21 are identical in KT2440.

In 7BL5 the closest modeled heavy atoms of E. coli YjgA and 5S ribosomal RNA (chain V) are 33.5 Å apart. Of 0 YjgA positions within 5 Å, 0 are identical in KT2440.

Run `python check_structure.py 7BL5.cif.gz` on the [deposited coordinates](https://files.rcsb.org/download/7BL5.cif.gz) using Biopython and SciPy. The script compares Q88PA9 with the deposited E. coli YjgA polymer, measures minimum heavy-atom distances in the pre-50S particle and counts aligned, identical protein positions at the interface. Unmodeled atoms are excluded.

“In this study, we analyze physiologic prokaryotic ribosome biogenesis by isolating bona fide pre-50S subunits from an Escherichia coli strain with the biogenesis factor ObgE, affinity tagged at its native gene locus. Our integrative structural approach reveals a network of interacting biogenesis factors consisting of YjgA, RluD, RsfS, and ObgE on the immature pre-50S subunit.” [PMID:33639093](https://pubmed.ncbi.nlm.nih.gov/33639093/)

## Source mappings

[UniRule UR000031376](https://rest.uniprot.org/unirule/UR000031376) applies to full-length MF_00765 proteins in Pseudomonadota. Its GO outputs are

```text
{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0043022","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:1902626","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

[UniProt subcellular-location mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737
```

[PAINT 19.0 graft and IBD](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/), on the path PTN002866260 → PTN002211363 → PTN002445563

```text
PTHR38101:AN7	PTHR38101:SF1  GO:0005829;  	PTN002445563
PANTHER	PTN002211363	PTN002211363		GO:0005829	GO_REF:0000033	IBD	UniProtKB:P0A8X0	C			protein	taxon:1236	20170901	GO_Central
```

[GO:1902626](https://www.ebi.ac.uk/QuickGO/term/GO:1902626) has the following defining axiom in go-edit.obo

```text
intersection_of: results_in_assembly_of GO:0030687 ! preribosome, large subunit precursor
```

[GO:0030687](https://www.ebi.ac.uk/QuickGO/term/GO:0030687) is defined as follows. A preribosomal complex consisting of 27SA, 27SB, and/or 7S pre-rRNA, 5S rRNA, ribosomal proteins including late-associating large subunit proteins, and associated proteins; a precursor of the eukaryotic cytoplasmic large ribosomal subunit.
