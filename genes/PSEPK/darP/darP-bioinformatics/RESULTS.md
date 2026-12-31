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

## Which assembly process fits DarP?

On 2026-12-27 QuickGO listed all three process terms as current. GO:1902626 is directly part_of GO:0180023. GO:0180023 is a direct is_a child of both GO:0000027 and GO:0042256 in the classified graph. The GO:0000027 definition describes assembly of the large subunit regardless of compartment. Its logical genus is cellular component assembly, its product is GO:0015934 (large ribosomal subunit), and it is part_of GO:0042273 (ribosomal large subunit biogenesis). GO:0180023 narrows the product to GO:0022625, which includes the prokaryotic large ribosomal subunit. [QuickGO GO:0000027 children](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0000027) · [GO:0180023 children](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0180023) · [GO:0022625 synonyms](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0022625)

The following excerpts are from the corresponding term stanzas in the [GO editing ontology](https://github.com/geneontology/go-ontology/blob/9d4a3804399d78c3f32e35e1753158f2453f2089/src/ontology/go-edit.obo).

```obo
id: GO:1902626
relationship: part_of GO:0180023 ! cytosolic large ribosomal subunit assembly

id: GO:0180023
def: "The aggregation, arrangement and bonding together of a set of components to form a cytosolic large ribosomal subunit." [PMID:30467428]
is_a: GO:0042256 ! cytosolic ribosome assembly
intersection_of: results_in_assembly_of GO:0022625 ! cytosolic large ribosomal subunit

id: GO:0000027
def: "The aggregation, arrangement and bonding together of constituent RNAs and proteins to form the large ribosomal subunit." [GOC:jl, PMID:30467428]
intersection_of: results_in_assembly_of GO:0015934 ! large ribosomal subunit
relationship: part_of GO:0042273 ! ribosomal large subunit biogenesis
```

QuickGO reports only_in_taxon NCBITaxon:131567 (cellular organisms) for GO:0180023, GO:0000027 and GO:1902626. The first two therefore permit the bacterial process. The mismatch for GO:1902626 arises from the definition of the assembled precursor GO:0030687. [GO:0180023 constraints](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0180023/constraints) · [GO:0000027 constraints](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0000027/constraints) · [GO:1902626 constraints](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:1902626/constraints)

The E. coli RsfS review corrects a different UniRule output, GO:0042256. QuickGO's definition of that parent still refers to joining ribosomal subunits. The editing ontology now explicitly excludes subunit joining from GO:0042256. Both sources agree on the product of GO:0180023 itself. The identified bacterial pre-50S particle and the YjgA depletion phenotype support that specific process in the donor. “In this study, cryo-electron microscopy (cryo-EM) structures revealed that depletion of YjgA or its N-terminal loop in Escherichia coli both lead to the accumulation of immature 50S particles with structural abnormalities mainly in peptidyl transferase center (PTC) and H68/69 region.” [PMID:38842932](https://pubmed.ncbi.nlm.nih.gov/38842932/)
