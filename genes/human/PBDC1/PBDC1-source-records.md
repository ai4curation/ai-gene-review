# Human PBDC1 data records

## CFTR interactome

PMID:35156780, [Dataset EV1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8842165/bin/MSB-18-e10629-s001.xlsx), “CFTR Interactors”, row 113. CXorf26 is human PBDC1 (Entrez 51260). Columns retain the worksheet order.

    Prey Symbol | Prey Entrez | Prey ORF ID | Prey DESCRIPTION | MaMTH-HTS Interaction | WT Luciferase Test Result | Mutant Luciferase Test Result | WT Trafficking | F508 Trafficking | Co-IP Result | ACC_FLIPR Assay
    CXorf26 | 51260 | 3629 | chromosome X open reading frame 26  Chromosome:X | Mutant | Confirmed | Confirmed | No Sig. Effect | Increased | WT Unconfirmed | No Effect on WT and Mutant

## BioPlex 3.0

PMID:33961781, [human 293T network](https://bioplex.hms.harvard.edu/data/BioPlex_293T_Network_10K_Dec_2019.tsv). The selected columns identify both proteins and the interaction probability. AP-MS measures association and does not report the folding state of the elongation factor.

    UniprotA | UniprotB | SymbolA | SymbolB | pInt
    Q9BVG4 | P68104 | CXorf26 | EEF1A1 | 0.99999643067504
    Q9BVG4 | Q05639 | CXorf26 | EEF1A2 | 0.9999998481755

## Human Protein Atlas

[Antibody and cell-line observations](https://www.proteinatlas.org/ENSG00000102390-PBDC1/subcellular), accessed 2026-12-27. The first line gives gene, IF reliability and locations. Each imaging row lists antibody, cell line, expression and observed staining.

    PBDC1 | Approved | Nucleoplasm | Nucleoli | Cytosol
    HPA003155 A-431 38.9 Nucleoplasm Nucleoli Cytosol
    HPA003155 U-251MG 52.4 Nucleoplasm Nucleoli Cytosol
    HPA003155 U2OS 35.2 Nucleoplasm Nucleoli Cytosol
