# atp5pb (Danio rerio, UniProtKB:Q5XJJ3) — Curator Notes

## 1. Identity, Canonical Accession Resolution, and Architecture (`PANTHER:PTHR12733:SF3`)
- **Gene / Protein**: Zebrafish `atp5pb` (`ZFIN:ZDB-GENE-041010-33`, legacy synonym `atp5f1`, NCBI GeneID `449787`; `UniProtKB:Q5XJJ3`, sequence version 1, 252 aa, RefSeq `NP_001005960.1`; PANTHER 19.0 leaf `PTN000296526` in `PANTHER:PTHR12733:SF3`).
- **Accession note**: Default symbol lookup initially hit unreviewed Ensembl fragment/isoform `A0A8M1N2L3`, whereas PANTHER 19.0 (`PTN000296526`), ZFIN (`ZDB-GENE-041010-33` full-length ZGC cDNA `BC083308`/`BC165938`), and QuickGO IBA annotations map to full-length 252-aa `UniProtKB:Q5XJJ3`. All gene files (`atp5pb-uniprot.txt`, `atp5pb-goa.tsv`, `atp5pb-phylo.yaml`, and `atp5pb-ai-review.yaml`) are standardized on `Q5XJJ3`.
- **Sequence & domain conservation (`PTHR12733-bioinformatics/RESULTS.md`)**:
  - 252-residue precursor carrying a basic N-terminal mitochondrial transit peptide (`ntail_len = 52`, `nterm35_net_charge = +5`), followed by intact Fo transmembrane helices `bH2` (`70-85`, `KD = 1.988`), conserved `KEIYVINHE` IMS dimerization loop (`Glu87`, `Tyr89`), and `bH3` (`94-112`, `KD = 2.044`, N-capped by `Glu94` and carrying hydrophobic packing residue `Tyr107` aligned to human `Tyr111` / yeast `Leu103`).
  - Intact 114-residue continuous matrix alpha-helical stator rod (`113-226`, conserving `F6`-contacting `Val215` aligned to human `Val219`) and C-terminal `bH4` OSCP-binding helix (`227-252`, conserving hydrophobic triad `Ile236`/`Leu239`/`Leu242` aligned to human `Ile240`/`Leu243`/`Leu246`).
- **UniProt `CC:FUNCTION` RuleBase/ARBA typo (`atp5pb-uniprot.txt`)**: Like human `P24539` and mouse `Q9CQQ7`, automated ARBA/RuleBase text on lines 24-25 reads *"ATP synthase complex consist of a soluble F(1) head domain - the catalytic core - and a membrane F(1) domain - the membrane proton channel"* (`WRONG_STATEMENT`: `membrane F(1) domain` instead of `membrane F(0) domain`).

## 2. GOA Annotation Review Summary (10 existing rows + 1 conservative `NEW` proposal)
- **No direct zebrafish functional characterization**: Zebrafish `atp5pb` is supported at transcript level (`BC083308`, `BC165938`) and 1:1 vertebrate orthology (`PTN000296526` under Euteleostomi/Vertebrata in `PTHR12733:SF3`).
- **`ACCEPT` (Core)**:
  - `GO:0045259` (`proton-transporting ATP synthase complex`, `part_of`: `IBA`, `IEA ARBA`)
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`, `contributes_to`: `IBA`)
  - `GO:0005743` (`mitochondrial inner membrane`, `is_active_in`/`located_in`: `IBA`, `IEA SubCell`)
  - `GO:0005739` (`mitochondrion`, `located_in`: `IEA SubCell`)
- **`TOO_GENERAL`**:
  - `GO:0015986` (`proton motive force-driven ATP synthesis`, `involved_in`: `IBA`, `IEA UniRule`) — true compartment-neutral parent term subsumed by mitochondrial descendant `GO:0042776`.
- **`MARK_AS_OVER_ANNOTATED`**:
  - `GO:0015078` (`proton transmembrane transporter activity`, `enables`, `IEA UniRule`) and `GO:1902600` (`proton transmembrane transport`, `involved_in`, `IEA GO_REF:0000108`) — non-channel peripheral-stalk stator subunit.
- **`NEW` (Core mitochondrial process alignment)**:
  - Propose `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`, `involved_in`, `ISS` via `GO_REF:0000024` from `UniProtKB:P24539`) supported by 1:1 vertebrate orthology to human `ATP5PB` (`PMID:37244256`) and conservation of all peripheral-stalk stator domains in `Q5XJJ3` (`PTHR12733-bioinformatics/RESULTS.md`).
