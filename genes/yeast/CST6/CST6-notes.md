# Curation Notes: Budding Yeast `CST6` / `ACA2` (`UniProtKB:P40535`, `SGD:S000001298`, `PANTHER:PTHR19304:SF40`)

## 1. Phylogenetic Placement & Domain Architecture
- **Subfamily**: `PANTHER:PTHR19304:SF40` (*ATF/CREB activator 1-related*), Saccharomycetales clade paired with whole-genome-duplication (WGD) paralog `ACA1` (`UniProtKB:P39970`, 35% sequence identity over 311 aligned columns beneath duplication node `PTN008363418`) and orthologous across Saccharomycetales to *Candida albicans* `RCA1` (`UniProtKB:Q59VR1`).
- **Motif conservation**:
  - Retains the intact C-terminal bZIP domain (`residues 425-488`) including all five invariant CRE-contacting basic-region residues (`Asn435`, `Ala438`, `Ala439`, `Cys442`, `Arg443` vs human `ATF2` `Asn362`, `Ala365`, `Ala366`, `Cys369`, `Arg370`) and heptad leucine zipper (`residues 453-467`).
  - Lacks the metazoan/holozoan N-terminal C2H2 zinc-finger autoinhibitory fold (`IPR018872`) and the vertebrate dual-Thr MAPK switch; instead carries disordered N- and C-terminal regions with multiple phosphosites (`Ser171`, `Ser179`, `Ser399`, `Ser557`, `Thr559`; `PMID:17287358`, `PMID:17330950`, `PMID:18407956`, `PMID:19779198`, `PMID:20395639`).

## 2. Core Function & Key Literature Synthesis
- **Low-$\text{CO}_2$ and respiratory transcriptional activation (`PMID:10825197`, `PMID:22253597`, `PMID:27143390`)**:
  - Garcia-Gimeno & Struhl (2000, `PMID:10825197`) established that `Cst6p`/`Aca2p` and `Aca1p` are the two ATF/CREB transcriptional activators in *S. cerevisiae* (opposing the Cyc8-Tup1-recruiting repressor `Sko1p`/`Acr1p`), required for growth on non-optimal respiratory carbon sources (glycerol, ethanol) but dispensable for PKA or Hog1-dependent salt stress responses on glucose.
  - Cottier et al. (2012, `PMID:22253597`) identified `Cst6p` (ortholog of *C. albicans* `Rca1p`) as the essential low-$\text{CO}_2$ activator of `NCE103` ($\beta$-carbonic anhydrase, converting $\text{CO}_2 \to \text{HCO}_3^-$) via the `-285 bp` `5'-TGACGTCA-3'` CRE motif in a cAMP/adenylyl cyclase-independent pathway.
  - Liu, Bergenholm & Nielsen (2016, `PMID:27143390`) mapped 40 genomic binding sites (38 in RNA Pol II promoters; 59 target genes) by ChIP-exo on ethanol (vs almost zero binding on glucose), identifying a `5'-GTGACGT-3'` CRE motif (`E = 8.9e-10`), showing a 92.6% drop in `NCE103` expression in `cst6Δ` on ethanol (rescued by `TEF1p-NCE103` or fatty acid + uracil + L-Arg supplementation), direct activation of $\text{HCO}_3^-$-consuming enzymes `ACC1` and `PYC1`, and ethanol-specific `H2O2`/ethanol stress sensitivity (`GO:0033554` kept as `KEEP_AS_NON_CORE`).
- **Dimerization & Localization (`PMID:23661758`, `PMID:37968396`, `PMID:22932476`)**:
  - Binds CRE DNA as a homodimer (`NEW` `GO:0042803`) or heterodimer with WGD paralog `Aca1p` (`P39970`; `GO:0005515` on `PMID:23661758` refined via `MODIFY` to `GO:0046982`, while HTP AE-MS `GO:0005515` on `PMID:37968396` is `REMOVE`d under the protein-binding policy).
  - Nuclear in normoxia (`GO:0005634` `ACCEPT`) and rapidly relocalizes to the cytosol within 6 h of hypoxia (`PMID:22932476`; `GO:0005829` `KEEP_AS_NON_CORE`).

## 3. Source Defects Logged
- **`UniProtKB:P40535` (`CST6-uniprot.txt`)**:
  1. `WRONG_STATEMENT` on `KW`: `Repressor;` assigned to a verified ATF/CREB transcriptional activator (`PMID:10825197`), omitting `Activator`.
  2. `WRONG_STATEMENT` on `DR:Reactome`: spurious `DR Reactome; R-SCE-3214847; HATs acetylate histones.` projected from the unverified human ATF2 intrinsic-HAT claim.
- **`SGD:S000001298` (`CST6-deep-research-sgd.md`)**:
  - `VERIFIED` summary whose clauses all trace to primary papers, with `MISSING_STATEMENT` logged for omitting direct `5'-TGACGTCA-3'` / `5'-GTGACGT-3'` CRE motif binding (`GO:0035497`) and `Aca1p` heterodimerization.
