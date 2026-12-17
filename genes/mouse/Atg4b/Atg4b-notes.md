# Curation Notes: Mouse `Atg4b` (`UniProtKB:Q8BGE6`)

## 1. Gene & Family Overview
- **Symbol / Accession**: `Atg4b` (*Autophagin-1* / *MmAPG4B*), `UniProtKB:Q8BGE6` (sequence version `2`, 393 aa; `MGI:MGI:1913865`).
- **PANTHER Placement**: `PANTHER:PTHR22624:SF39` (*CYSTEINE PROTEASE ATG4B*), leaf `PANTHER:PTN000504548`; one-to-one mammalian ortholog of human `ATG4B` (`UniProtKB:Q9Y4P1`, 96% sequence identity across all 393 residues).
- **Catalytic Architecture**: Identical residue coordinates to human `ATG4B`: oxyanion-hole `Tyr54`, catalytic nucleophile `Cys74` (`70-TGWGCMLRC-78`), redox-sensitive `Cys78`, active-site substrate-clamp `Trp142` (`138-SIGQWYGPN-146`), catalytic triad `Asp278` and `His280` (`274-LIYLDPHTTQP-284`), and C-terminal LIR motif `388-FEIL-391` (`383-SEDEDFEILSL-393`).

## 2. Experimental Characterization in Mouse
- **Broad Pro-Atg8 Priming & Delipidation**: Activity-based electrophilic probes in mouse cell extracts identified `Apg4B` (`Atg4b`) as the dominant cellular protease recognizing GATE-16, GABARAP, MAP1-LC3, and Apg8L [PMID:14530254], and reconstituted liposome assays demonstrated that mouse/mammalian `Atg4b` catalyzes both rapid soluble pro-Atg8 priming and membrane-anchored Atg8–PE delipidation via its C-terminal `FEIL` LIR [PMID:28287329; PMID:29458288]. In `atg4b-/-` MEFs, unlipidated GABARAP and GABARAPL1 are destabilized and degraded by the proteasome unless rescued by LIR-intact `ATG4B` [PMID:28287329].
- **In Vivo Knockout Phenotypes (`Atg4b-/-` Mice)**: `Atg4b`-null mice are viable and fertile because `Atg4a`/`Atg4c`/`Atg4d` supply residual processing, but exhibit systemic reduction of basal and starvation-induced autophagic flux due to defective initial proteolytic cleavage of murine LC3/GABARAP paralogs [PMID:20577052]. Physiologically, `Atg4b-/-` mice display severe vestibular balance disorders caused by defective secretion/assembly of otoconial core proteins and impaired otolith mineralization in the inner ear (`GO:0031173`) [PMID:20577052], as well as ubiquitin-positive spheroid axonal dystrophy in the deep cerebellar and vestibular nuclei with mild rotarod motor impairment [PMID:20634410].
- **Regulation**: Membrane-associated E3 ubiquitin ligase `Rnf5` ubiquitinates `Atg4b` to limit its membrane pool and basal autophagy in mice, modulating macrophage clearance of bacterial infection [PMID:23093945].

## 3. Audit of Source & Propagation Defects
- **UniProt (`Atg4b-uniprot.txt`)**: Inherits the same two copy-pasted paralog typos from human `Q9Y4P1` (`FUNCTION`: `"ATG4A, ATG4C or ATG4C"`; `ACTIVITY REGULATION`: `"reducing conditions activate ATG4A"`). Recorded in `reference_review.source_defects`.
- **`ISO` / `ISS` Propagations of Human `Q9Y4P1` Curation Errors**:
  - `GO:0097110` (`scaffold protein binding`, `ISO GO_REF:0000119 with=UniProtKB:Q9Y4P1`): orthologous transfer of the unvalidated human BANK1 Y2H prey hit (`PMID:23555801`) -> `REMOVE` + `source_defects` (`GO_CENTRAL`).
  - `GO:0016237` (`microautophagy`, `ISO` + `ISS` from `UniProtKB:Q9Y4P1`): orthologous transfer of the misannotated CASM/ATG8-PS paper (`PMID:33909989`) -> `REMOVE` + `source_defects`.
- **`PMID:25578879` (`ParkinsonsUK-UCL`)**: Overexpressed dominant-negative `ATG4B(C74A)` was used only as an experimental block of LC3 lipidation in HeLa cells to accumulate `ATG16L1`/`GFP-PHD3X` structures; `GO:0009267` (`cellular response to starvation`, `IMP PMID:25578879`) is `MARK_AS_OVER_ANNOTATED` with `source_defects` on `PARKINSONSUK_UCL`.
- `GO:0034727` (`piecemeal microautophagy of the nucleus`, `IBA`): over-propagated from budding yeast `ATG4` at `PTN002503342` -> `MARK_AS_OVER_ANNOTATED`.
