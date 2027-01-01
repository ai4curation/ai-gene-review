# Curation Notes for Human ATAD2 (UniProtKB:Q6PL18)

## 1. Domain Architecture, Hexamerization, and Residue Coordinates (`Q6PL18`, `SV=1`, 1390 aa)

- **PANTHER Subfamily & Orthology**: `PANTHER:PTHR23069:SF4` (*ATPASE FAMILY AAA DOMAIN-CONTAINING PROTEIN 2*; Euteleostomi clade `PANTHER:PTN002747488`, 21 leaves), generated alongside sister paralog `ATAD2B` (`PANTHER:PTHR23069:SF5`) at the ancestral jawed-vertebrate duplication `PANTHER:PTN000552703`.
- **Subunit Architecture**:
  - N-terminal disordered acidic region (`1..402`, rich in acidic residues across `244..288`) followed by an N-terminal linker domain (`LD`, `403..420`) that wedges into the `AAA1` hexameric seam in the autoinhibited ATP-bound spiral state and undocks upon histone H3-H4 engagement [source: PMID:37770645 "In contrast, structures of the ATAD2-histone H3/H4 complex show the LD undocked from the seam, suggesting that H3/H4 binding unlocks the AAA+ spiral by allosterically releasing the LD."].
  - **Active `AAA1` (D1) ATPase ring (`~440..660`)**: retains the complete catalytic tetrad and central aromatic pore-loop staircase (`Q6PL18`, `SV=1`):
    - Walker A P-loop (`467..474`, `GPPGTGKT`): catalytic **`Lys473`**
    - Central pore-loop 1 (`504..508`, `KWVGE`): aromatic staircase **`Trp505`**, which intercalates between side chains of the translocating peptide/histone tail [source: PMID:37770645 "Consistent with this, ATAD2 AAA1 pore loop 1 W505 residues engaged the peptide substrate by inserting an orthogonally positioned aromatic ring between two side chains of the substrate."]
    - Walker B (`527..534`, `IIFFDEID`): Mg2+ ligand **`Asp531`** and catalytic **`Glu532`** (`E532Q` traps stable ATP-bound hexamers [PMID:37770645])
    - Sensor-1 (`574..578`, `TNRLD`): **`Asn575`**
    - Trans-acting arginine fingers (`586..591`, `RPGRFD`): **`Arg586`** and **`Arg589`**
  - **Catalytically degenerate `AAA2` (D2) structural ring (`~770..960`)**: lacks Walker A lysine (`798..805` `GEPGFGQG`) and Walker B Asp-Glu (`890..897` `VLLLATSD`), serving as a nucleotide-free planar scaffold for hexamerization (`interpro/panther/PTHR23069/PTHR23069-bioinformatics/RESULTS.md`).
  - **Canonical family IV bromodomain (`980..1092`) and C-terminal collar (`IPR061960`)**: retains the intact acetyl-lysine-coordinating pocket triad—ZA-loop **`Tyr1021`** (`1019-PDYVTVIKQPMD-1030`), BC-loop aromatic wall **`Tyr1063`**, and canonical amide hydrogen-bond donor **`Asn1064`** (`1055-LICSNALEYNP-1065`), flanked by the `RVF` shelf (`Arg1007-Val1008-Phe1009`), gatekeeper `Ile1074`, and regulatory disulfide `Cys1057-Cys1079` [PMID:25486442; PMID:30520161; PMID:34502039; PMID:38733345].
- **Splice Isoforms**: Isoform 1 (`Q6PL18-1`, 1390 aa) is the canonical functional protein; isoform 2 (`Q6PL18-2`) is flagged by UniProt as a dubious transcript subject to nonsense-mediated decay (`ATAD2-uniprot.txt`). Unlike `ATAD2B`, no bromodomain ZA-loop exon-skipping splice variant occurs in `ATAD2` [PMID:33084328].

## 2. Core Chromatin Functions vs Context-Dependent Transcriptional Coregulation

- **ATP-Dependent H3-H4 Histone Chaperone and Chromatin/Chaperone Turnover**:
  - Cryo-EM structures of human ATAD2 (`aa 403..1390`) bound to ATP and to the histone H3-H4 complex demonstrate direct H3-H4 chaperone engagement that allosterically releases the seam-wedged linker domain (`LD`) and engages substrate in the `AAA1` `Trp505` central pore [PMID:37770645].
  - Parallel functional studies in human cancer cells, mouse embryonic stem cells, and *S. pombe* demonstrate that ATAD2 prevents toxic accumulation of HIRA and clears nucleosome-bound HIRA and FACT from transcription start sites of active genes to maintain nucleosome-free regions and chromatin dynamics [PMID:26459632; PMID:34580178].
- **Acetylated Histone H4 Reader Specificity (`H4K5ac`, `H4K12ac`, `H4K5acK12ac`) During S-Phase Replication and Transcription**:
  - Human ATAD2 is induced in S phase by the pRB-E2F pathway and recruited to nascent replicating chromatin through direct recognition of newly synthesized di-acetylated histone H4 (`H4K5acK12ac`), as well as mono-acetylated `H4K5ac` and `H4K12ac` (`KD` ~38.5–65.6 uM; `N1064A` completely abolishes acetylated H4 binding) [PMID:19843847; PMID:27612420; PMID:32015101; PMID:34502039; PMID:38733345]. Unlike `ATAD2B`, adjacent `H4S1ph` or `H4R3me2a` marks strongly attenuate `ATAD2` bromodomain binding [PMID:38733345].
- **Transcriptional Coactivation**:
  - ATAD2/ANCCA acts as a chromatin-remodeling coactivator for estrogen receptor alpha (`ESR1`), androgen receptor (`AR`), `MYC`, and `E2F` transcription factors [PMID:17998543; PMID:19843847]; because coactivation is a downstream transcriptional readout of its ATPase- and bromodomain-mediated nucleosome/chaperone remodeling at target promoters, `GO:0045893` (`positive regulation of DNA-templated transcription`) is retained as `KEEP_AS_NON_CORE`, and the four bare `GO:0005515` (`protein binding`) IPI rows with `ESR1` and `NCOA3` are marked `REMOVE` per the GO generic-protein-binding policy (`protein_binding_policy.py`).
- **Spurious Urinary Exosome HDA Row (`GO:0070062`, `PMID:19056867`)**:
  - Shotgun LC-MS/MS detection in human urinary exosomes reflects nuclear debris carryover of an abundant ~900-kDa nuclear chromatin-bound AAA+ hexamer lacking secretory signals; marked `REMOVE`.

## 3. Audit of External Provider Deep Research (`ATAD2-deep-research-affinage.md`)

- **Source**: `https://affinage.wi.mit.edu/api/gene/ATAD2` (`faith_pct: 100.0`, 31 citations).
- **Strengths**: Accurately summarizes S-phase nascent chromatin recruitment via `H4K5acK12ac` (`PMID:27612420`; `PMID:32015101`), `Asn1064`/`RVF`/ZA-loop di-acetyllysine coordination (`PMID:34502039`), `Cys1057-Cys1079` redox modulation (`PMID:30520161`), sensitivity to flanking methylation/phosphorylation (`PMID:38733345`), HIRA/FACT turnover (`PMID:34580178`), MYC/E2F coactivation (`PMID:19843847`), and UBR5-mediated ubiquitylation (`PMID:41978312`).
- **Defects Recorded in `reference_review` and `source_defects` (`correctness: LOW_QUALITY`)**:
  1. **Coarse/mis-grounded `goslim_generic` `molecular_activity` terms (`WRONG_STATEMENT`)**: asserts `GO:0140110` (`transcription regulator activity`), `GO:0140657` (`ATP-dependent activity`), and `GO:0098772` (`molecular function regulator activity`). None of these slim terms are imported; ATAD2 is an enzymatic AAA+ histone chaperone (`GO:0140665`, `GO:0016887`) and acetyl-histone reader (`GO:0140012`, `GO:0140011`), not a sequence-specific transcription factor or enzyme modulator.
  2. **Omission of the ATAD2 homohexamer and cryo-EM structural literature (`MISSING_STATEMENT` on `complexes`)**: sets `complexes: *(none)*` and completely misses Cho et al. 2023 (`PMID:37770645`), which solved the 3.1 A cryo-EM hexamer and H3-H4 chaperone complex of human ATAD2.
  3. **Corrupted future publication year (`2029`) in `citations` table (`WRONG_STATEMENT`) and species conflation**: lists `PMID:27239961` (published in *Oncogenesis* in 2016) with publication year `2029`, and mixes mouse `Atad2` spermatogenesis (`PMID:41557467`; `PMID:41443838`) and budding yeast `Yta7` Cse4/Scm3 centromeric deposition (`PMID:32079723`, mediated by Yta7's non-canonical acetylation-independent bromodomain) directly into the human `ATAD2` mechanistic narrative.
