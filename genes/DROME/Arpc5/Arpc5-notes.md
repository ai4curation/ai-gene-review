# Curation Notes for *Drosophila melanogaster* `Arpc5` (`UniProtKB:Q9VQD8`)

## 1. Identity, Phylogeny, and Sequence Conservation
- **Gene / Protein**: *Drosophila melanogaster* `Arpc5` (*Actin-related protein 2/3 complex, subunit 5*, synonyms `Arc-p16`, `p16-Arc`, `CG9881`; `FB:FBgn0031437`, `UniProtKB:Q9VQD8`, 151 aa, sequence version 1, unreviewed TrEMBL reference proteome entry).
- **PANTHER Subfamily**: `PANTHER:PTHR12644:SF0` (single-copy insect ortholog pre-dating the vertebrate `ARPC5`/`ARPC5L` gene duplication `PANTHER:PTN000291136`).
- **Residue Coordinates** (verified on `UniProtKB:Q9VQD8` 151 aa):
  - Retains **Ser7** (`S7` at the N-terminal Arp2-cleft binding tail start, homologous to human `ARPC5` Ser7 [PMID:40042350]), **Gly48** (homologous to the NPF-triggered disorder hinge Gly49 of human `ARPC5` and Gly51 of human `ARPC5L` [PMID:40042350]), and C-terminal ARPC4-docking alpha-helical bundle aromatic residues **Tyr109** and **Trp128**.

## 2. Direct *Drosophila* Experimental Literature
- **Conserved *Drosophila* Arp2/3 Complex Architecture & Oogenesis Ring Canal Growth (`PMID:11854308`)**:
  - Hudson & Cooley 2002 [PMID:11854308] identified the seven conserved subunits of the *Drosophila* Arp2/3 complex (including `Arpc5`/`Arc-p16`) and demonstrated genetically (`Arpc1` and `Arp3` loss-of-function alleles) that *Drosophila* Arp2/3 is required for germline ring canal expansion during oogenesis but dispensable for parallel nurse-cell cytoplasmic and bristle-shaft actin bundles.
- **Direct Lamellipodial Incorporation & Debranching Kinetics in S2 Cells (`PMID:17331727`)**:
  - Iwasa & Mullins 2007 [PMID:17331727] cloned *Drosophila* `Arpc5` (`p16`) from S2 cells and performed live-cell fluorescent speckle microscopy in spreading *Drosophila* S2 cells (`IDA` for `GO:0030027` `lamellipodium`), showing that the Arp2/3 complex incorporates into the lamellipodial actin network right at the leading cell edge and dissociates after crossing two-thirds of the lamellipod width, well before bulk lamellipodial actin disassembly.
- **Direct RNAi Silencing of `Arpc5` in Debranching / Leading-Edge Actin Turnover (`PMID:25308079`)**:
  - Poukkula et al. 2014 [PMID:25308079] showed in *Drosophila* S2R+ cells and migrating border cells in vivo that GMF and Aip1 (*flare*) disassemble Arp2/3-nucleated actin networks to drive leading-edge protrusion dynamics and collective border-cell migration, and proved directly that F-actin aggregate accumulation upon *GMF*/*Aip1* co-depletion is Arp2/3-dependent because RNAi silencing of `Arpc5`/`p16` prevents F-actin aggregate formation (`IMP` for `GO:0030833`).
- **Physical Interaction with the *Drosophila* `Arpc4` Hub (`UniProtKB:Q9VMH2`)**:
  - Three independent *Drosophila* interactome studies—two-hybrid screens by Giot et al. 2003 [PMID:14605208] and Schwartz et al. 2009 [PMID:19079254], and DPIM2 AP-MS by Bhat et al. 2024 [PMID:38944040]—independently capture direct physical binding between `Arpc5` (`UniProtKB:Q9VQD8`) and `Arpc4` (`p20-Arc`, `UniProtKB:Q9VMH2`), confirming conservation of the `ARPC4`-`ARPC5` C-terminal helical docking interface in insects.

## 3. Audit of FlyBase Curated Gene Description (`Arpc5-deep-research-flybase.md`)
- **Text Audited** (`FB:FBgn0031437`, `MOD_provided_gene_description`):
  > "Actin-related protein 2/3 complex, subunit 5 (Arpc5) encodes one of seven components of the highly conserved Arp2/3 complex. The Arp2/3 complex is required for many cellular and developmental processes requiring F-actin polymerization, including germline ring canal growth, embryonic cellularization, myoblast fusion, and endocytosis."
- **Assessment**: Factually accurate (`correctness: VERIFIED`)—ring canal growth traces directly to Hudson & Cooley 2002 [PMID:11854308] and the remaining processes reflect established *Drosophila* Arp2/3 complex genetics—but the summary is uncited and speaks only about the Arp2/3 complex generically while omitting direct experimental studies performed on `Arpc5` itself: fluorescent speckle microscopy of `Arpc5` in S2 cell lamellipodia [PMID:17331727] and RNAi silencing of `Arpc5` demonstrating Arp2/3-dependent cortical actin assembly counteracted by GMF/Aip1 during leading-edge dynamics [PMID:25308079]. Recorded as `MISSING_STATEMENT` (`requested_change: ADD`) on `FB:FBgn0031437`.

## 4. Harmonization of Annotation Decisions
- **Accepted Core Terms**: `GO:0005200` (`structural constituent of cytoskeleton`, ISS [PMID:11854308]), `GO:0005885` (`Arp2/3 protein complex`, IBA/IEA/ISS/NAS), `GO:0034314` (`Arp2/3 complex-mediated actin nucleation`, IBA/IEA/ISS/NAS), `GO:0030027` (`lamellipodium`, IDA [PMID:17331727]), `GO:0015629` (`actin cytoskeleton`, IEA/NAS), plus `NEW` `GO:0051015` (`actin filament binding`, `contributes_to`, IDA [PMID:17331727]).
- **Kept as Non-Core**: `GO:0030674` (`protein-macromolecule adaptor activity`, IBA), `GO:0030863` (`cortical cytoskeleton`, IBA), `GO:0016477` (`cell migration`, IBA), and `GO:0030833` (`regulation of actin filament polymerization`, IEA & IMP [PMID:25308079]).
- **Marked `TOO_GENERAL`**: `GO:0005856` (`cytoskeleton`, IEA, entailed by accepted `GO:0015629` `actin cytoskeleton` and `GO:0030027` `lamellipodium`).
- **Removed under Protein-Binding Policy**: All 3 `GO:0005515` (`protein binding`, IPI) rows with `Arpc4` (`UniProtKB:Q9VMH2`) across [PMID:14605208, PMID:19079254, PMID:38944040] are removed as uninformative bare protein binding because intra-complex contact with the `Arpc4` hub is captured by `GO:0005885`.
