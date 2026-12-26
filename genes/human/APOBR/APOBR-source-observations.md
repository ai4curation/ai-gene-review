# APOBR database records

[Human Protein Atlas, APOBR](https://www.proteinatlas.org/ENSG00000184730.json), subcellular-location fields, 2026-12-26. Reliability (IF) is the entry-level grade.

Gene = APOBR | Ensembl = ENSG00000184730 | Reliability (IF) = Supported | Subcellular main location = Plasma membrane | Subcellular additional location = Centrosome

[InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go) and [UniProt subcellular locations](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go), 2026-12-26.

InterPro:IPR026158 Apolipoprotein B receptor > GO:lipoprotein particle receptor activity ; GO:0030228

InterPro:IPR026158 Apolipoprotein B receptor > GO:lipid transport ; GO:0006869

UniProtKB-SubCell:SL-0039 Cell membrane > GO:plasma membrane ; GO:0005886

The ontology paths returned by the [QuickGO paths endpoint](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030229/paths/GO%3A0016192?relations=is_a,part_of) explain the two WITH/FROM entries on GO_REF:0000120.

GO:0030228 is_a GO:0038024 ; GO:0038024 part_of GO:0016192

GO:0030229 is_a GO:0030228 ; GO:0030228 is_a GO:0038024 ; GO:0038024 part_of GO:0016192

[QuickGO mouse Apobr](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8VBT6), experimental rows underlying the two mouse-seeded IBDs. Columns are protein, qualifier, term, evidence, reference and assigned-by.

UniProtKB:Q8VBT6 | acts_upstream_of_or_within | GO:0006641 | IDA | PMID:12177162 | MGI

UniProtKB:Q8VBT6 | enables | GO:0030229 | IDA | PMID:12177162 | MGI
