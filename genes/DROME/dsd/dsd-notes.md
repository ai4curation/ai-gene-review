# dsd (Drosophila melanogaster, UniProtKB:Q9VB20) — Curation Notes

## 1. Identity, Architecture, and PANTHER Family Context
- **Gene / Accession**: *Drosophila melanogaster* *dsd* (*distracted*, `FlyBase:FBgn0039528`, ORF `CG5634`; `UniProtKB:Q9VB20`, 1,323 aa, `sequence_version: 2`).
- **Alliance / FlyBase MOD Description Audit**: Running `python -m ai_gene_review.etl.mod_description_deep_research DROME dsd` returned `no_curated: 1` (`FB:FBgn0039528` has no hand-written FlyBase MOD gene description in the Alliance cache, so no `dsd-deep-research-flybase.md` provider file was generated).
- **PANTHER Placement & Domain-Chimerism Contrast**: Leaf `PTN000742725` in `PANTHER:PTHR46376:SF2` (*Distracted, isoform B*), nested inside the bilaterian Attractin/Distracted clade `PTN008307710` (`SF2` + `SF3` `ATRN` + `SF4` `ATRNL1`, 18 leaves) and sister across the pre-bilaterian duplication `PTN008707749` to intracellular `PTHR46376:SF1` (`LZTR1`, `DROME/Lztr1`; `file:interpro/panther/PTHR46376/PTHR46376-bioinformatics/RESULTS.md`). Running `python -m ai_gene_review.etl.gene_phylo DROME dsd` reported `DROME/dsd: no IBA rows; nothing written`.
- **Domain Architecture**: Classic single-pass type-I plasma-membrane Attractin-clade receptor (`file:genes/DROME/dsd/dsd-uniprot.txt`):
  - N-terminal signal peptide (`aa 1–50`)
  - Large disulfide-rich extracellular domain (`aa 51–1166`) containing EGF-like (`aa 49–84`, `aa 249–285`), `CUB` (`aa 86–215`), six-bladed Kelch beta-propeller, `PSI` / plexin-repeat, and laminin-EGF-like (`aa 949–995`) modules (81 cysteines total, 6.95% Cys; `file:interpro/panther/PTHR46376/PTHR46376-bioinformatics/RESULTS.md`)
  - Single-pass C-terminal transmembrane helix (`aa 1167–1188`)
  - Cytoplasmic tail (`aa 1189–1323`) harboring the conserved membrane-proximal `MASRPF` E3-ligase-recruitment motif (`MASRPFSQVLV`, `aa 1208–1218`), and **completely lacking** BTB/BACK domains, CRL3 adaptor determinants, and any basic DNA-binding leucine-zipper motif.

## 2. Literature Search & Primary Evidence
PubMed/PMC and FlyBase literature searches for `("distracted" OR "CG5634" OR "FBgn0039528") AND "Drosophila"` identified two primary experimental studies:
1. **Nawaratne et al. 2021 (`PMID:34235405`, *MicroPubl Biol*)**:
   - Shows `Distracted` (`dsd`) is the sole *Drosophila* ortholog of vertebrate `ATRN` and `ATRNL1` and retains the membrane-proximal intracellular `MASRPF` motif (`MASRPFSQVLV`, aa 1208–1218).
   - Pan-neuronal (`nSyb-Gal4`) co-expression in *Drosophila* adult heads of C-terminally myc-tagged wild-type `Dsd-myc` or `DsdΔMASR-myc` (deleting aa 1208–1218) with FLAG-tagged *Drosophila* Mahogunin RING finger 1 (`dMgrn1` / `CG9941` / `FB:FBgn0030514`) demonstrates robust in vivo co-immunoprecipitation (`n=4`) strictly dependent on the `MASRPF` motif (`n=3`), supporting `GO:0031625` (`ubiquitin protein ligase binding`, `IPI`) and sequence-model plasma-membrane topology (`GO:0005886`, `ISM`).
   - Explicitly notes that the endogenous cell-surface GPCR or receptor substrates regulated by the Dsd/dMgrn1 complex in the nervous system remain unidentified (`BP_DARK` knowledge gap).
2. **Kurusu et al. 2008 (`PMID:18817735`, *Neuron*)**:
   - Directed gain-of-function misexpression screen crossing 462 `EP`-like UAS insertions (410 cell-surface/secreted genes) to the pan-muscle `24B-GAL4` driver in 3rd-instar larvae.
   - `CG5634` (`dsd`) was one of 30 pan-muscle overexpression hits causing motor-axon mistargeting in Table 1, but was **not** among the 12 hits expressed in wild-type embryonic target muscles/PNS cells by in situ hybridization, and **no loss-of-function mutant or RNAi analysis** was performed on `CG5634` (the study's loss-of-function characterization focused exclusively on four LRR genes: `trn`, `caps`, `CG14351`/`haf`, and `CG8561`). Neither paper performed direct subcellular immunofluorescence or biochemical fractionation of Dsd protein.

## 3. GOA Review Summary (9 Existing Rows)
- **`ACCEPT` (3 rows)**:
  - `GO:0031625` (`ubiquitin protein ligase binding`, `IPI`, `PMID:34235405`, `with FB:FBgn0030514`) — core cytoplasmic `MASRPF`-dependent recruitment of RING E3 ligase `dMgrn1`.
  - `GO:0005886` (`plasma membrane`, `ISM`, `PMID:34235405`) — single-pass type-I transmembrane Attractin-ortholog topology (`aa 1–50` signal peptide + `aa 1167–1188` TM helix + cytoplasmic `MASRPF` tail).
  - `GO:0005575` (`cellular_component`, `ND`, `GO_REF:0000015`) — guideline-conformant (`nd_case: INFERABLE`) because no *Drosophila* study has experimentally assayed Dsd subcellular localization (`GO:0005886` is `ISM` sequence-model inference).
- **`TOO_GENERAL` (1 row)**:
  - `GO:0016020` (`membrane`, `IEA`, `GO_REF:0000044`) — true but imprecise relative to `GO:0005886` (`plasma membrane`).
- **`REMOVE` (5 rows)**:
  - `GO:0003674` (`molecular_function`, `ND`, `GO_REF:0000015`) — `nd_case: STALE`, superseded by `GO:0031625` (`IPI`, `PMID:34235405`).
  - `GO:0008039` (`synaptic target recognition`, `IMP`, `PMID:18817735`) — artificial pan-muscle `24B-GAL4` ectopic overexpression hit with misapplied `IMP` evidence code and no wild-type VLM expression or LOF validation (`FLYBASE` `OVERINTERPRETED_RESULT` source defect).
  - `GO:0030054` (`cell junction`, `IEA`, `ARBA:ARBA00028333`), `GO:0048468` (`cell development`, `IEA`, `ARBA:ARBA00028665`), `GO:0048513` (`animal organ development`, `IEA`, `ARBA:ARBA00029247`) — unsupported ARBA machine-learning over-predictions.
