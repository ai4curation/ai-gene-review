# Curation Notes: Zebrafish arsk (`UniProtKB:Q08CJ7`)

## Summary of Orthology, Sequence Conservation, and Evidence

- **Sequence & Active Site**: Zebrafish (`Danio rerio`) `arsk` (`UniProtKB:Q08CJ7`, `zgc:153019`, 523 aa, sequence version 1; predicted N-terminal signal peptide `1..16`, mature chain `17..523`) is the 1:1 teleost ortholog of human `ARSK` (`UniProtKB:Q6UWY0`, 62% amino-acid sequence identity reported in Wiegmann et al. 2013 `PMID:23986440`) within the bony-vertebrate `PANTHER:PTN002927459` (`Euteleostomi`) clade of `PANTHER:PTHR46615:SF1`. It strictly conserves every catalytic and metal-coordinating residue of vertebrate `ARSK`:
  - Formylglycine precursor **`Cys75`** and signature **`Arg79`** within **`75-CCPSR-79`** (orthologous to human `80-CCPSR-84`);
  - Divalent-cation (`Ca2+`) ligands **`Asp35`** (`33-MSDAFD-38`), **`Asp308`**, and **`His309`** (`307-SDHG-310`, orthologous to human `Asp40`, `Asp313`, `His314`);
  - Substrate-binding residues **`Lys123`** (`121-MGKLD-125`), **`His203`** (`199-LNLPHP-204`), and **`His246`** (`245-MHPVDY-250`, orthologous to human `Lys128`, `His208`, `His251`), as well as **`Ser351`** (orthologous to human MPS X site `Ser356`).
- **Literature & Knowledge Gap**: Direct zebrafish biochemical or loss-of-function genetic characterization of `arsk` has not yet been published (recording a `BIOLOGY` `knowledge_gaps` entry for uncharacterized developmental/skeletal phenotypes in *Danio rerio*, particularly interesting given the divergence between severe skeletal dysplasia in human MPS X and normal bone mass in `Arsk-/-` mice). All 11 GOA annotations derive from phylogenetic (`IBA`), orthology (`ISS`), and electronic (`IEA`) transfer.
- **Annotation Decisions (11 GOA rows)**:
  - `GO:0015024` (`glucuronate-2-sulfatase activity`, `IBA`, `IEA`, 2x `ISS` from `Q6UWY0` and `Q9D2L1`): `ACCEPT` as core vertebrate `ARSK` activity, supported by 1:1 Euteleostomi orthology (`PANTHER:PTN002927459`) and 100% conservation of catalytic and substrate-binding residues.
  - `GO:0004065` (`arylsulfatase activity`, `IBA`, `IEA`, `ISS`): `KEEP_AS_NON_CORE` as conserved secondary synthetic aryl-sulfate pseudosubstrate activity.
  - `GO:0005764` (`lysosome`, `IEA`, `ISS`): `ACCEPT` as core organelle site.
  - `GO:0005576` (`extracellular region`, `IEA`, `ISS`): `KEEP_AS_NON_CORE` reflecting minor extracellular secretion along the vertebrate M6P lysosomal sorting pathway.
