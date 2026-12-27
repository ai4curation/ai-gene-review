# EFCAB10 source records

9FQR entity 88 is EFCAB10 from Bos taurus, 132 residues, in author chains HW and Pr (label chains CS and ZLA). The deposited ligand list for 9FQR contains GDP, GTP and MG. No calcium ion is modeled. These are model contents. They do not report solution binding affinity. [PDBe entity records](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/9fqr) · [PDBe ligand records](https://www.ebi.ac.uk/pdbe/api/pdb/entry/ligand_monomers/9fqr)

The PAINT 19.0 human leaf records below are from the 2026-08-28 gene_association.paint_uniprot.gaf.gz snapshot, selected on columns 1 and 2 (UniProtKB and A6NFE3). The gene’s downloaded QuickGO snapshot contains only the July 27 InterPro2GO row.

```tsv
UniProtKB	A6NFE3	EFCAB10	involved_in	GO:0003341	GO_REF:0000033	IBA	PANTHER:PTN004556255|MGI:MGI:1922290	P	EF-hand calcium-binding domain-containing protein 10	UniProtKB:A6NFE3|PTN002502910	protein	taxon:9606	20260824	GO_Central
UniProtKB	A6NFE3	EFCAB10	enables	GO:0030674	GO_REF:0000033	IBA	PANTHER:PTN004556255|MGI:MGI:1922290	F	EF-hand calcium-binding domain-containing protein 10	UniProtKB:A6NFE3|PTN002502910	protein	taxon:9606	20260824	GO_Central
UniProtKB	A6NFE3	EFCAB10	part_of	GO:0001534	GO_REF:0000033	IBA	PANTHER:PTN004556255|MGI:MGI:1922290	C	EF-hand calcium-binding domain-containing protein 10	UniProtKB:A6NFE3|PTN002502910	protein	taxon:9606	20260824	GO_Central
```

## Calcium-binding loop

Human A6NFE3 residues 76–87 are DSSGRGTISFVQ. Positions 5 and 12 of this candidate loop are Arg80 and Gln87. All six checks match sequence version 2 within the annotated EF-hand at 63–98. Reproduce with `ai-gene-review sequence-read residues human EFCAB10 D76 S78 R80 G81 I83 Q87`.

The PS00018 pattern permits D/E/N/S/T/G at loop position 5 and D/E at position 12. It has no match in the complete 127-residue A6NFE3 sequence. To reproduce the pattern check, remove whitespace from the UniProt SQ sequence and scan it with the regular expression `D[^W][DNS][^ILVFYW][DENSTG][DNQGHRK][^GP][LIVMC][DENQSTAGC]..[DE][LIVMFYW]`. PS50222 is the broader domain profile recorded by UniProt. [PROSITE PS00018 pattern](https://prosite.expasy.org/PS00018.txt)

InterPro maps the EFCAB10 docking domain IPR049760 to residues 7–53 of human A6NFE3. [InterPro protein-domain match](https://www.ebi.ac.uk/interpro/api/protein/uniprot/A6NFE3/entry/interpro/IPR049760/)
