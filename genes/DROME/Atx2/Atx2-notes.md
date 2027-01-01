# Curation Notes for *Drosophila melanogaster* `Atx2` (`UniProtKB:Q8SWR8`, `FB:FBgn0041188`)

## 2026-12-29 — Batch 77 (`PANTHER:PTHR12854`, *ATAXIN 2-RELATED*)

### 1. Domain Architecture & Family Alignment (`PTHR12854:SF7`)
- *Drosophila melanogaster* `Atx2` (`UniProtKB:Q8SWR8`, `1084 aa`, `PANTHER:PTHR12854:SF7`) is the sole insect ortholog of vertebrate `ATXN2` (`PTHR12854:SF11`) and `ATXN2L` (`PTHR12854:SF8`).
- In `PTHR12854-bioinformatics/RESULTS.md`, `Q8SWR8` preserves the N-terminal Like-Sm (`LSm`) beta-barrel, the universally conserved `LSmAD` core (`Trp167`, `Phe192`, `Asn195` corresponding to human `ATXN2` `Trp374`, `Phe402`, `Asn405`), a canonical C-terminal `PAM2` PABC-binding motif (`859..868:LNPSAKPFTP`, aromatic `Phe866` corresponding to human `Phe921`), an `18Q` polyglutamine tract (`548..565`), and an extended Q/N/P/G-enriched C-terminal intrinsically disordered region (`cIDR`), while lacking any hydrophobic transmembrane helix (`max 19-aa KD = 1.100` at `59..77`).

### 2. Core Molecular Mechanisms vs. Pleiotropic Organismal Phenotypes
- **Dual translational regulation modes on mRNPs (`PMID:16835262`, `PMID:21795609`, `PMID:23687047`, `PMID:23687048`, `PMID:24344294`, `PMID:28388438`, `PMID:38768217`)**:
  - `Atx2` physically assembles with polyribosomes and cytoplasmic poly(A)-binding protein (`pAbp`, `FB:FBgn0026083`) independently through its N-terminal `LSm`/`LSmAD` region and C-terminal `PAM2` motif (`PMID:16835262`).
  - In circadian pacemaker small ventral lateral neurons (`sLNvs`), `Atx2` recruits `TWENTY-FOUR` (`tyf`, `UniProtKB:Q9W4M7`) via the `LSM12` adaptor and promotes `TYF`–`pAbp` interaction to activate *period* (*per*, `FB:FBgn0003068`) mRNA translation (`GO:0097167`; `PMID:23687047`, `PMID:23687048`, `PMID:28388438`).
  - Conversely, together with `Me31B`/DDX6, `Ago1`, `Fmr1` (`dFMR1`), and `CCR4-NOT` (`Not1`), `Atx2` binds target transcripts such as *CaMKII* mRNA and mediates microRNA-dependent translational repression (`GO:0035195`) required for synapse-specific long-term (but not short-term) olfactory habituation and memory (`PMID:21795609`, `PMID:24344294`, `PMID:28388438`).
- **mRNP and cytoplasmic stress-granule condensation (`PMID:29772202`, `PMID:38768217`)**:
  - The C-terminal intrinsically disordered region (`cIDR`) drives liquid-liquid phase separation and assembly of neuronal mRNP granules (`GO:0035770`) and cytoplasmic stress granules (`GO:0010494`, `GO:0034063`, `GO:0062029`), whereas the `LSm` domain antagonizes condensation during active translation and the `PAM2` motif specifies target mRNA/protein recruitment (`PMID:29772202`, `PMID:38768217`).
- **Downstream phenotypes and over-annotations**:
  - Actin-bundle defects in oocytes, bristles, and eye morphogenesis (`PMID:12524342`) occur downstream of indirect translational dysregulation (`Atx2` does not co-assemble with actin filaments), so `GO:0030833` (`regulation of actin filament polymerization`) is `MARK_AS_OVER_ANNOTATED` while developmental/behavioral phenotypes (`GO:0009994`, `GO:0022416`, `GO:0048749`, `GO:0045475`, `GO:0046959`, `GO:0007616`, negated `GO:0007614`, `GO:0051823`, `GO:0090328`) are `KEEP_AS_NON_CORE`.
  - `GO:0042051` (`compound eye photoreceptor development`, `PMID:18271626`) is `REMOVE` because `PMID:18271626` assays transgenic `UAS-Atx2`/`UAS-Atx2ΔP` gain-of-function photoreceptor degeneration and `SCA3trQ78` toxicity modification rather than endogenous photoreceptor development.

### 3. FlyBase MOD Description Audit (`Atx2-deep-research-flybase.md`)
- FlyBase's two-sentence gene description (`FB:FBgn0041188`) accurately notes orthology to human `ATXN2` and mentions eye development, circadian behavior, and microRNA function, but omits `Atx2`'s primary biochemical identity as an mRNA- and `pAbp`-binding polyribosomal translational regulator (`PMID:16835262`, `PMID:23687047`, `PMID:23687048`) and its direct `cIDR`/`PAM2`-mediated role in neuronal mRNP and cytoplasmic stress-granule assembly (`PMID:29772202`, `PMID:38768217`); recorded as a `MISSING_STATEMENT` source defect (`resource: FLYBASE`).
