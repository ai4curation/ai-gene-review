# Curation Notes: Chicken (*Gallus gallus*) `ATF7IP` (`UniProtKB:Q5ZIE8`, `PANTHER:PTHR23210:SF26`)

## 1. Gene & Protein Summary
- **Accession / Sequence**: `UniProtKB:Q5ZIE8` (`SV=1`, 1,085 aa), reviewed Swiss-Prot entry in the *Gallus gallus* reference proteome (`UP000000539`, chromosome 1, `ENSGALG00010012695`), pre-therian sauropsid ortholog in `PANTHER:PTHR23210:SF26`.
- **Phylogenetic Context (`ATF7IP-phylo.yaml` & `PTHR23210-review.yaml`)**:
  - Sauropsids (*Gallus gallus*) diverged at `Amniota` (`PTN000575028`) immediately *before* the therian duplication (`PTN001904541`) that split somatic `ATF7IP` (`SF22`) from germline-enriched `ATF7IP2` (`SF23`). Chicken `ATF7IP` (`Q5ZIE8`) is therefore the single-copy avian co-ortholog of both mammalian `ATF7IP` and `ATF7IP2` (sharing 55.6% sequence identity over 889 aligned columns with human `ATF7IP` `Q6VMQ6`).
- **Domain & Conserved Residue Architecture** (`interpro/panther/PTHR23210/PTHR23210-bioinformatics/RESULTS.md` and `ATF7IP-phylo.yaml`):
  - **Zero intrinsic catalytic domains**: Lacks any `SET` methyltransferase domain (`0/55`) or P-loop NTPase domain (`0/55`).
  - **100% conservation of all four curated `PTHR23210` functional motifs** (16/16 anchor residues retained identically!):
    1. **N-terminal histone H3K9-mimic motif** (`14-ARKT-17`; `Lys16`–`Thr17` retained at `Q5ZIE8` positions 16–17).
    2. **Central `SETDB1`-binding 2:1 coiled-coil (`Domain 1`, aa 377–629, `PF16788`/`IPR031654`)**: Retains `Phe429`, `Cys445`, `Ile460`, `Leu463` (matching human `Q6VMQ6` `Phe615`, `Cys631`, `Ile646`, `Leu649`).
    3. **SUMO-interacting motif (`SIM`, `780-VIDLT-784`)**: Retains `Val780`, `Ile781`, `Asp782`, `Leu783` (matching human `Q6VMQ6` `966-VIDLT-969`).
    4. **C-terminal `FN3` domain (`Domain 2`, aa 969–1085, `PF00041`/`IPR003961`)**: Retains all six invariant core/FAM-pocket residues `Trp997`, `Tyr1012`, `Trp1029`, `Leu1040`, `Phe1057`, `Arg1067` (matching human `Q6VMQ6` `Trp1181`, `Tyr1196`, `Trp1213`, `Leu1224`, `Phe1241`, `Arg1251`).

## 2. Literature Status & Knowledge Gaps
- Primary characterization of `Q5ZIE8` is limited to cDNA sequencing (`PMID:15642098`, Caldwell et al. 2005 Bursal EST full-length cDNA collection, clone `ChEST522o1`). No direct biochemical or genetic perturbation experiments on chicken `ATF7IP` have been published.
- Because `Gallus gallus` retains a single `ATF7IP` gene (`Q5ZIE8`) rather than separate somatic `ATF7IP` and meiotic `ATF7IP2` paralogs, a key biological knowledge gap (`BIOLOGY`) is whether single-copy avian `ATF7IP` fulfills both somatic `SETDB1`/`HUSH` retroelement silencing (e.g., avian endogenous retroviruses and `ZW` sex-chromosome regulation) and germline meiotic heterochromatin functions.

## 3. Key GOA Annotation Decisions
- All 7 existing GOA annotations (`GO:0003712` `IBA`, `GO:0005634` `IBA`/`IEA`/`ISS`, `GO:0005667` `IBA`, `GO:0006346` `ISS` from `UniProtKB:Q6VMQ6`, and `GO:0006355` `IBA`) are strongly supported by 1:2 co-orthology to mammalian `ATF7IP`/`ATF7IP2` and 100% retention of all 16 functional residues across the H3K9-mimic, `Domain 1` coiled-coil, `SIM`, and C-terminal `FN3` domains -> `ACCEPT` on all 7 rows (note: `GO:0006346` `heterochromatin formation` is not an ontological descendant of `GO:0006355` `regulation of DNA-templated transcription` in GO, and no experimental chicken transcription-specific descendant row exists, so `GO:0006355` `IBA` is kept as `ACCEPT`!). No speculative `NEW` rows are proposed in the absence of direct avian functional assays.
