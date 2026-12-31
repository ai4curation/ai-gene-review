# Curation Notes for Zebrafish `atg10` (`UniProtKB:Q3B7E0`)

## 1. Gene Product & Family Context
- **Gene / Accession**: *Danio rerio* `atg10` (`ZFIN:ZDB-GENE-051030-72`, `NCBI GeneID:641330`, `UniProtKB:Q3B7E0`, 224 aa, sequence version `1`, unreviewed TrEMBL entry supported by full-length ovary ZGC mRNA `BC107646` / `AAI07647.1`, `PE=2`).
- **PANTHER 19.0 Placement**: Leaf `PTN001029561` (`AN43`) in `PANTHER:PTHR14957` (`UBIQUITIN-LIKE-CONJUGATING ENZYME ATG10`, subfamily `PTHR14957:SF1`), joining human `ATG10` (`Q9H0Y0`, `PTN002495260`) at the `Euteleostomi` speciation node `PTN002687062` (`50%` identity across 203 aligned columns spanning `91%` of zebrafish `atg10` and `92%` of human `ATG10`).
- **Conserved Catalytic Architecture**: Full-length soluble 224-aa protein carrying the single `Autophagy_act_C` (`PF03987` / `IPR007135`) catalytic core domain without transmembrane segments or targeting peptides. In the PANTHER 19.0 `PTHR14957` MSA, `Q3B7E0` retains every family-defining active-site determinant:
  - Beta-sheet active-site pocket aromatic **`Tyr114`** (`112-CSYQIPV-118`, aligned to human `Q9H0Y0` `Tyr106`).
  - C-terminal catalytic loop **`172-HPC-174`** (`171-LHPCRTE-177`), conserving **`His172`**, **`Pro173`**, and the catalytic glycyl-thioester nucleophile **`Cys174`** (aligned to human `Q9H0Y0` `His164-Pro165-Cys166`).

## 2. Literature & Knowledge-Gap Audit
- **Endogenous *Danio rerio* `atg10` Literature (`PMID:23723573`)**:
  - Tsai et al. 2013 (`PMID:23723573`, *J Toxicol Pathol*) profiled endogenous `atg10`, `atg12`, `mTOR`, and `LC3` in amikacin-treated zebrafish embryos (74 hpf), observing vacuolization and fin reduction alongside a `0.74-fold` decrease in `atg10` mRNA and `1.5-fold` increase in `atg12` mRNA. However, this study performed only qPCR transcript profiling of `atg10` without genetic knockdown/knockout, subcellular imaging, or biochemical conjugation assays.
- **Heterologous Human `ATG10` Expression in Zebrafish (`PMID:29670865`)**:
  - Li, Zhang & Zhang 2018 (`PMID:29670865`, *Front Cell Infect Microbiol*) co-injected *human* `ATG10` (`hATG10`) and `hATG10S` cDNA plasmids (cloned from HepG2 cells) into zebrafish larvae harboring a liver-specific HCV subgenomic replicon; they did not assay or perturb endogenous zebrafish `Q3B7E0` (`atg10`), so its phenotypes cannot be used to annotate endogenous `Danio rerio` `atg10` directly.
- **Knowledge Gaps**:
  - Direct biochemical validation of `Q3B7E0` `Atg12-Atg5` thioester/isopeptide transfer (`Cys174`) and *in vivo* loss-of-function genetics in *Danio rerio* have not yet been reported, and GOA currently lacks any cellular-component (`CC_DARK` / `CURATION`) annotation on `Q3B7E0` despite clear soluble cytosolic orthology.

## 3. Existing Annotation Decisions (`5` GOA Rows; No `ND` Rows)
- `GO:0061651` (*Atg12 conjugating enzyme activity*, `IBA` from `PTN001029551`): `ACCEPT` (`root_cause: NO_FAILURE_CORE`, backed by `RETAINED` `residue_claims` on `Cys174`, `His172`, and `Tyr114`).
- `GO:0000045` (*autophagosome assembly*, `IBA` from `PTN001029551`): `ACCEPT` (`root_cause: NO_FAILURE_CORE`).
- `GO:0032446` (*protein modification by small protein conjugation*, `IBA` from `PTN001029551`): `ACCEPT` (`root_cause: NO_FAILURE_CORE`).
- `GO:0019787` (*ubiquitin-like protein transferase activity*, `IEA` from `ARBA:ARBA00027363` / `InterPro:IPR007135`): `KEEP_AS_NON_CORE` (accurate domain-level parent activity alongside specific `GO:0061651`).
- `GO:0000423` (*mitophagy*, `IBA` from `PTN001029551` seeded solely from `PomBase:SPAC227.04`): `MARK_AS_OVER_ANNOTATED` (`root_cause: PROPAGATION_BAD`, `failure_modes: [GRANULARITY_MISMATCH]`, citing `file:DANRE/atg10/atg10-phylo.yaml` and `file:interpro/panther/PTHR14957/PTHR14957-review.yaml`).

## 4. Mitophagy re-check, 2026-12-27

`GO:0000423` (*mitophagy*, `IBA`) changed from `MARK_AS_OVER_ANNOTATED` to `KEEP_AS_NON_CORE`. Section 3 above shows the earlier decision.

- **The earlier reason does not hold.** It read the breakdown of mitochondria in fission yeast as bulk turnover, but it is selective [source: PMID:33138913 "These findings suggest that Atg43 is specific to mitochondrial degradation, indicating that mitochondria are selectively degraded Atg43-dependently."].
- **Evidence from orthologs.** Two CRISPR knockout screens tested ATG10 in animal cells. Losing it lowered mitophagy in mouse cells (`PMID:31618756`) and, in one of two libraries, in human cells (`PMID:31723608`). Scores and limits are in `genes/human/ATG10/ATG10-bioinformatics/RESULTS.md`. Zebrafish `atg10` is a one-to-one ortholog of human `ATG10`.
- **Evidence from zebrafish is one step away.** Knocking down `atg7` in embryos depleted of `bdh2` slowed the loss of mitochondria from red blood cells (`PMID:26929344`, read in full on PMC; the cache holds the abstract). GO already has an experimental mitophagy annotation for zebrafish `atg7` from this paper. No study of zebrafish `atg10` in mitophagy was found.

## 5. Review follow-up, 2026-12-29

- **The human screen carries more weight than the mouse one.** In the human screen the rest of the conjugation system scored too (`PMID:31723608`). In the mouse screen Atg5 did not (`PMID:31618756`).
- **The zebrafish quote is not checked yet.** The full text of `PMID:26929344` could not be cached. PMC refused the repository's download tool and says that the publisher does not allow the text to be downloaded as XML. The row now asks for someone to check the quote against the paper.
