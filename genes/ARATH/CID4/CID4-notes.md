# Curation Notes for *Arabidopsis thaliana* `CID4` (`UniProtKB:Q94AM9`, `AT5G54900`)

## 2026-12-29 — Batch 77 (`PANTHER:PTHR12854`, *ATAXIN 2-RELATED*)

### 1. Domain Architecture & Family Alignment (`PTHR12854:SF15`)
- *Arabidopsis thaliana* `CID4` (`UniProtKB:Q94AM9`, `595 aa`, `PANTHER:PTHR12854:SF15`; CTC-interacting domain 4) is one of two full-length Class B plant Ataxin-2 orthologs alongside paralog `CID3` (`UniProtKB:Q8L793`, `AT3G14010`), whereas `CID16` and `CID17` lack `LSmAD` (`PMID:33802796`).
- In `PTHR12854-bioinformatics/RESULTS.md` and `survey.tsv`, `Q94AM9` retains the N-terminal Like-Sm (`LSm`) beta-barrel, the universally conserved `LSmAD` core (`79/80` match columns aligned; `Trp172`, `Phe199`, `Asn202` corresponding to human `ATXN2` `Trp374`, `Phe402`, `Asn405`), and a canonical C-terminal `PAM2` PABC-binding motif (`476..485:LNPKAKSFKP`, `Phe483` corresponding to human `Phe921`), with no polyQ tract (`max 5Q`) and no transmembrane helices (`max 19-aa KD = 1.005` at `116..134`), while having a compact `375 aa` post-`LSmAD` tail compared with `482–895 aa` in Opisthokont homologs.

### 2. Annotation Review Decisions
- **`GO:0003729` (`mRNA binding`, 4 rows: `PMID:27729395` HDA, `GO_REF:0000033` IBA, `PMID:32344669` IDA, `GO_REF:0000117` IEA) -> `ACCEPT`**:
  - Directly captured bound to poly(A)+ mRNAs in vivo by UV-crosslinking oligo(dT) RNA interactome capture in *Arabidopsis* etiolated seedlings (`PMID:27729395`) and leaves (`PMID:32344669`), reinforcing conserved `LSm`/`LSmAD`/`PAM2` architecture (`GO:0003723` IEA is `TOO_GENERAL`).
- **`GO:0005515` (`protein binding`, IPI `PMID:15650869` with `AGI_LocusCode:AT4G34110` `PAB2`) -> `REMOVE`**:
  - `PMID:15650869` establishes PAM2-mediated interaction with the PABC domain of *Arabidopsis* `PAB2`; bare `GO:0005515` is removed per `protein_binding_policy.py` without disputing the verified `CID4`–`PAB2` interaction.
- **`GO:0005634` (`nucleus`, ISM `GO_REF:0000122` AtSubP) -> `MARK_AS_OVER_ANNOTATED`**:
  - Sequence-composition `AtSubP` prediction (`GO_REF:0000122`) exceeds available evidence because no subcellular localization assay has been performed on `CID4` in planta, though nuclear partitioning has not been experimentally excluded (root organelle rule respected).
- **`GO:0010494` (`cytoplasmic stress granule`, IBA `GO_REF:0000033`) -> `KEEP_AS_NON_CORE` vs. `GO:0034063` (`stress granule assembly`, IBA `GO_REF:0000033`) -> `REMOVE`**:
  - In agreement with `PTHR12854-review.yaml`, `GO:0010494` is retained as `KEEP_AS_NON_CORE` on `CID4` (all 5 PAINT seeds sit in Opisthokonta `PTN000304341` per `CID4-phylo.yaml`, corroborated in Bikonts by *T. brucei* `PBP1` starvation-granule localization in `PMID:24470144`, while direct in planta stress-granule imaging of `CID4` has not yet been performed), whereas `GO:0034063` (`stress granule assembly`) is restricted to Opisthokonta (`PTN000304341`; `TOO_DEEP` at root `PTN000304339`).
