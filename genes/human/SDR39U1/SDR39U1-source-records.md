# SDR39U1 source records

## Experimental structure 4B4O

[Primary structure deposit](https://doi.org/10.2210/pdb4B4O/pdb). The first line gives the deposited title. The second gives the protein source, expression host, representative chain and UniProt mapping. The third lists the bound ligand and protein-chain identifiers from the ligand records. Source fields were retrieved from [PDBe molecules](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/4b4o), [SIFTS mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/4b4o) and [ligand instances](https://www.ebi.ac.uk/pdbe/api/pdb/entry/ligand_monomers/4b4o) on 2026-12-27.

    Crystal Structure of human epimerase family protein SDR39U1 (isoform2) with NADPH
    Homo sapiens | Escherichia coli BL21(DE3) | A | Q9NRG7 | 1-291
    NDP | NADPH DIHYDRO-NICOTINAMIDE-ADENINE-DINUCLEOTIDE PHOSPHATE | A, B, C, D, E, F, G, H

## Published mitochondrial proteomes

Morgenstern et al., PMID:34800366. [Supplementary Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1550413121005295-mmc2.xlsx), sheet (B) MitoCoP (1,134 genes). Columns are worksheet row, protein group ID, simplified protein ID, gene, MitoCoP membership, identified/validated, and validated. All three flags are 1 in the original workbook.

    921 | 10741 | Q9NRG7 | SDR39U1 | 1 | 1 | 1

Rath et al., PMID:33174596. [Human MitoCarta3.0 inventory](https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.html). Columns are gene, alternative identifiers, sub-mitochondrial localization and MitoPathway.

    SDR39U1 | C14orf124, HCDI, Q9NRG7, gene:56948 | unknown | none

## Human Protein Atlas

[Human cell imaging](https://www.proteinatlas.org/ENSG00000100445-SDR39U1/subcellular), checked 2026-12-27. Gene, IF reliability and main locations are followed by antibody, cell line, RNA expression in nTPM and observed staining.

    SDR39U1 | Approved | Nucleoplasm, Cytosol
    HPA044294 Hep-G2 75.9 Nucleoplasm Cytosol
    HPA044294 U-251MG 20.8 Nucleoplasm
    HPA044294 U2OS 25.0 No staining
    HPA075356 Hep-G2 75.9 Nucleoplasm
    HPA075356 SH-SY5Y 35.4 Cytosol

## Sperm annotation extension

[QuickGO annotation](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AQ9NRG7&goId=GO%3A0005634&reference=PMID%3A21630459), checked 2026-12-28. QuickGO gives the extension under `extensions.connectedXrefs`. The local GOA TSV omits this field.

    UniProtKB:Q9NRG7 | located_in GO:0005634 | HDA | PMID:21630459 | UniProt | 20140320 | part_of(CL:0000019)
