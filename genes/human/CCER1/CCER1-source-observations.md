# CCER1 source records

Retrieved 27 December 2026.

## UniProt and Ensembl mapping

Annotations are created when a curator judges that the sequence of a protein shows high similarity to another protein that has annotation(s) supported by experimental evidence (and therefore display one of the evidence codes EXP, IDA, IGI, IMP, IPI or IEP).

[GO_REF:0000024](https://geneontology.org/GO_REF/0000024.html)

GO terms from a source species are projected onto one or more target species based on gene orthology obtained from Ensembl Compara.

[GO_REF:0000107](https://geneontology.org/GO_REF/0000107.html)

UniProtKB-SubCell:SL-0191 Nucleus > GO:nucleus ; GO:0005634

[UniProt subcellular location mapping](https://ftp.ebi.ac.uk/pub/databases/GO/goa/external2go/uniprotkb_sl2go), version 2026/08/03.

{"type": "ortholog_one2one", "method_link_type": "ENSEMBL_ORTHOLOGUES", "source": {"id": "ENSG00000197651", "protein_id": "ENSP00000351727"}, "target": {"id": "ENSMUSG00000047025", "protein_id": "ENSMUSP00000050554"}}

[Ensembl human-to-mouse homology](https://rest.ensembl.org/homology/id/human/ENSG00000197651?target_species=mus_musculus;type=orthologues;sequence=none;content-type=application/json)

DR   Ensembl; ENSMUST00000060703.6; ENSMUSP00000050554.5; ENSMUSG00000047025.6.

[Mouse Q9CQL2](https://www.uniprot.org/uniprotkb/Q9CQL2/entry). The exact-accession QuickGO query gives mouse IMP assignments for nucleus, spermatogenesis and sperm DNA condensation from PMID:38081819.

## PANTHER 19 reference tree

Alignment node, reference sequence and subfamily from PTHR37337.

```text
AN6	HUMAN|HGNC=28373|UniProtKB=Q8TC90	PTHR37337:SF1
AN7	PANTR|Ensembl=ENSPTRG00000023775.4|UniProtKB=H2QZV2	PTHR37337:SF1
AN8	GORGO|Ensembl=ENSGGOG00000010742.3|UniProtKB=G3R5A2	PTHR37337:SF1
AN9	MACMU|Ensembl=ENSMMUG00000010912.4|UniProtKB=F7GLT8	PTHR37337:SF1
AN11	MOUSE|MGI=MGI=1913966|UniProtKB=Q9CQL2	PTHR37337:SF1
AN12	RAT|RGD=1560042|UniProtKB=Q6AY45	PTHR37337:SF1
AN16	BOVIN|Ensembl=ENSBTAG00000007035|UniProtKB=Q2T9P9	PTHR37337:SF1
AN17	PIG|Ensembl=ENSSSCG00000039400.3|UniProtKB=A0A8W4F8K6	PTHR37337:SF1
AN18	HORSE|Ensembl=ENSECAG00000015541.3|UniProtKB=A0A3Q2H9Z1	PTHR37337:SF1
AN20	FELCA|Ensembl=ENSFCAG00000026894.3|UniProtKB=M3WQK5	PTHR37337:SF1
AN21	CANLF|Ensembl=ENSCAFG00845019552.1|UniProtKB=A0A8I3S417	PTHR37337:SF1
AN22	MONDO|Ensembl=ENSMODG00000041109.1|UniProtKB=A0A5F8GSP1	PTHR37337:SF1
```

[PANTHER 19.0 reference library](https://data.pantherdb.org/ftp/panther_library/19.0/). Of these exact accessions, only human and mouse returned experimental GO rows in QuickGO.
