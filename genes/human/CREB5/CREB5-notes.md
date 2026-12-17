# Curation Notes: Human `CREB5` (`UniProtKB:Q02930`, `PANTHER:PTHR19304:SF8`)

## 1. Domain Architecture & Isoform Structure
- **Canonical protein**: `UniProtKB:Q02930` (`CREB5_HUMAN`, also called `CRE-BPa`), 508 aa (`SV=3`), member of `PANTHER:PTHR19304:SF8` (jawed-vertebrate 2R ohnolog clade sister to `ATF2`/`SF9` and `ATF7`/`SF10` beneath vertebrate duplication node `PTN000447650`).
- **Conserved sequence motifs**:
  - **N-terminal C2H2 zinc-finger subdomain** (`residues 16-40`, `IPR013087` / `PS50157`): retains all four tetrahedral $\text{Zn}^{2+}$ ligands (`Cys18`, `Cys23`, `His36`, `His40`) homologous to NMR-characterized human `ATF2` (`Cys27`, `Cys32`, `His45`, `His49`; `PMID:10092462`, `PMID:8440710`).
  - **Proline-directed dual-Thr switch** (`Thr59`, `Thr61` in `DQ-T59-P-T61-P-TR`): homologous to `ATF2` `Thr69`/`Thr71` and `ATF7` `Thr51`/`Thr53`; phosphorylated in vivo during human mitosis (`PMID:20068231`), with nearby `Lys50` SUMOylated (`PMID:28112733`). Unlike ATF2, a c-Myb-CREB5 fusion failed to mediate adenovirus E1A-induced transactivation (`PMID:8440710`), whereas CREB5 confers phorbol ester (TPA) inducibility on CRE-driven promoters (`PMID:8378084`).
  - **C-terminal bZIP domain** (`residues 375-438`, `IPR004827` / `PF00170`): retains all five invariant CRE-recognizing basic-region residues (`Asn385`, `Ala388`, `Ala389`, `Cys392`, `Arg393`) and heptad leucine zipper (`residues 403-431`). `Lys432` immediately C-terminal to the zipper is non-degradatively K63-polyubiquitinated by `SPOP`, restraining `MET` promoter activation (`PMID:37996058`).
- **Four alternative splice isoforms** (`PMID:8378084`):
  - `Q02930-1` (`Alpha`, 508 aa) and `Q02930-2` (`Beta`, missing 1-7): retain both the N-terminal C2H2 zinc finger and `Thr59`/`Thr61`.
  - `Q02930-3` (`Gamma`, missing 1-33) and `Q02930-4` (`Delta`, 1-16 replaced + 17-155 missing): disrupt or delete the N-terminal C2H2 zinc finger (and `Thr59`/`Thr61` in Delta) while preserving the C-terminal bZIP CRE-binding and TPA-inducible transactivation domain.

## 2. Key Literature Synthesis & GO Decisions
- **CRE binding & dimerization (`PMID:8440710`, `PMID:28473536`)**:
  - Nomura et al. (1993, `PMID:8440710`, *"Like CRE-BP1, CRE-BPa binds to CRE with higher affinity than to the 12-O-tetradecanoylphorbol-13-acetate response element as a homodimer or a CRE-BPa/c-Jun or CRE-BPa/CRE-BP1 heterodimer"*) established CRE recognition and both homodimerization and c-Jun/ATF2 heterodimerization. Bare `GO:0005515` IPI rows with JUN (`P05412`) and ATF2 (`P15336`) are refined via `MODIFY` to `GO:0046982` (*protein heterodimerization activity*), and `GO:0042803` (*protein homodimerization activity*) is proposed as `NEW`.
  - Yin et al. (2017, `PMID:28473536`) confirmed dsDNA binding specificity by HT-SELEX/methyl-SELEX (`GO:1990837` `ACCEPT`).
- **Pol II transcriptional activation & chromatin occupancy (`PMID:8378084`, `PMID:31747605`, `PMID:32843066`, `PMID:35550030`)**:
  - Zu et al. (1993, `PMID:8378084`, *"These results indicate that CRE-BPa is a CRE-dependent trans-activator, and that CRE-BPa can confer TPA inducibility on CRE"*) assayed Pol II CAT reporter activation in CV-1 cells; `IDA` rows on `GO:0003700` and `GO:0045893` are refined (`MODIFY`) to `GO:0001228` and `GO:0045944`, whereas InterPro2GO `IEA` rows on `GO:0003700` and `GO:0006355` are kept (`ACCEPT`) at the specificity warranted by generic `IPR004827` per the Maintainer Ruling (2026-11-14).
  - Hwang et al. (`PMID:31747605`, `PMID:35550030`) and Wang et al. (`PMID:32843066`) demonstrated endogenous chromatin occupancy and promoter/enhancer activation (`MYC`, `MET`), supporting `GO:0000785` (*chromatin*) and `NEW` `GO:0000978`.
- **Removed contaminant localization (`PMID:19056867`)**:
  - `GO:0070062` (*extracellular exosome*, `HDA`) from urinary exosome LC-MS/MS proteomics (`PMID:19056867`) is `REMOVE`d with a `UNIPROT` `WRONG_TERM` source defect (`cause: CONTAMINANT`).

## 3. Provider Deep-Research Audit (`CREB5-deep-research-affinage.md`)
- Affinage tripped its pairwise self-evaluation trust gate (`self_evaluation_pairwise: tie`).
- Logged four structured `source_defects` on `https://affinage.wi.mit.edu/api/gene/CREB5`:
  1. `WRONG_REFERENCE` (`PMID:bio_10.1101_2025.04.22.649109` minted for an unpublished bioRxiv preprint).
  2. `WRONG_STATEMENT` (future year `2027` assigned to 2025 *Advanced Science* paper `PMID:39840513`).
  3. `WRONG_STATEMENT` (`"Three alternative splicing forms (alpha, beta, gamma, delta) were identified"` miscounting four named isoforms).
  4. `MISSING_STATEMENT` (`molecular_activity` restricted to `goslim_generic` `GO:0140110` and `GO:0003677`, omitting `GO:0000981`).
