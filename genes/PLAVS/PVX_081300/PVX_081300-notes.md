# PVX_081300, the catalytic alpha subunit of cytosolic PheRS

Sal-1 PVX_081300 (A5K9S0) and PVX_090880 (A5K464) encode the alpha and beta chains of the same enzyme. In PDB 7BY6 the DBREF and SIFTS records assign A5K9S0 to chain A and A5K464 to chain B. The Figure 2b caption in Sharma et al. identifies the alpha PA1 catalytic domain and beta PB3 editing domain. Beta recognizes the tRNA anticodon. Alpha catalyzes phenylalanine activation and transfer to the tRNA acceptor end. The deposited structure has no bound tRNA. [Sharma et al., Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7803973/#Fig2) · [PDBe chain mappings](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/7by6)

## What the experiments measure

The authors report the substrate-variation kinetics in Figure 1 for the P. falciparum complex. Their Methods also list the P. vivax enzyme in the phosphate-release assays. That readout reports ATP turnover coupled to pyrophosphate hydrolysis. It does not directly measure phenylalanyl-tRNA formation. The P. vivax gel filtration and crystal structure support the assembled alpha/beta enzyme. The primary paper, the substrate chemistry and the conserved catalytic domain together support the ligase assignment. [Sharma et al., Results and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC7803973/)

The deposited coordinates list a magnesium contact to each subunit. The magnesium residue’s chain identifier alone does not identify its coordinating protein. [7BY6 coordinate file](https://files.rcsb.org/download/7BY6.pdb)

```text
LINK         OE2 GLU A 499                MG    MG B 701     1555   1555  2.46
LINK         OE1 GLU B 361                MG    MG B 701     1555   1555  2.15
```

InterPro names IPR002319 “Phenylalanyl-tRNA synthetase”. Its description identifies “a conserved α-helical structure involved in tRNA binding”. IPR004529 specifically describes the class IIc alpha subunit and maps to both ATP binding and nucleotide binding. The UniProt cytosol assignment cites rat Q505J8 by similarity. The rat record states cytoplasm. The Sal-1 study independently identifies the cytosolic isoenzyme without imaging its native distribution. [IPR002319](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR002319/) · [IPR004529](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR004529/) · [Rat alpha subunit](https://www.uniprot.org/uniprotkb/Q505J8/entry)

## Candidate PAINT request

PANTHER classifies A5K9S0 and the 3D7 cytosolic alpha ortholog Q8I246 (PF3D7_0109800) in PTHR11538:SF40. On 2026-12-17 QuickGO reported four IBA rows on Q8I246. PTN000165932 supplies enables GO:0004826, involved_in GO:0006432 and is_active_in GO:0005737. PTN000165935 supplies part_of GO:0009328. Sal-1 is outside the PAINT reference panel. Its GOA rows that cite PTN000899264 are electronic TreeGrafter or combined-method assignments. [3D7 ortholog](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q8I246&limit=100) · [Family PAINT assertions](../../../interpro/panther/PTHR11538/PTHR11538-paint.tsv) · [Sal-1 export diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

Ask PAINT to revisit the process assertion at PTN000165932 and its corresponding loss at PTN000711660 in the migration from GO:0006432 to GO:0006418. Preserve the phenylalanine-specific molecular function, its existing losses and the complex-membership scope. The reference ortholog demonstrates the candidate propagation path. It does not establish a terminal Sal-1 IBA. [GO annotation migration](https://github.com/geneontology/go-annotation/issues/6525)

## Source snapshot

QuickGO returned all 17 A5K9S0 annotation records in a single page when queried with the protein name field. Its GO-name enrichment returned HTTP 500. The GOA TSV uses the repository’s standard converter with GO labels filled from its term cache and local GO SQLite snapshot. The source qualifiers, evidence codes, references and WITH/FROM identifiers come directly from QuickGO. The retained GO cache and the repository’s FARS2 migration mark GO:0006432 obsolete. [QuickGO annotation query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=A5K9S0&includeFields=name&limit=100) · [FARS2 gene review](../../human/FARS2/FARS2-ai-review.yaml)
