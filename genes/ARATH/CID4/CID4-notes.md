# Curation Notes for *Arabidopsis thaliana* `CID4` (`UniProtKB:Q94AM9`, `AT5G54900`)

## 2026-12-29 — Batch 77 (`PANTHER:PTHR12854`, *ATAXIN 2-RELATED*)

### 1. Domain Architecture & Family Alignment (`PTHR12854:SF15`)
- *Arabidopsis thaliana* `CID4` (`UniProtKB:Q94AM9`, `595 aa`, `PANTHER:PTHR12854:SF15`; CTC-interacting domain 4) is one of two full-length Class B plant Ataxin-2 orthologs alongside paralog `CID3` (`UniProtKB:Q8L793`, `AT3G14010`), whereas `CID16` and `CID17` lack `LSmAD` (`PMID:33802796`).
- In `PTHR12854-bioinformatics/RESULTS.md`, `Q94AM9` retains the N-terminal Like-Sm (`LSm`) beta-barrel, the universally conserved `LSmAD` core (`79/80` match columns aligned; `Trp172`, `Phe200`, `Asn203` corresponding to human `ATXN2` `Trp374`, `Phe402`, `Asn405`), and a canonical C-terminal `PAM2` PABC-binding motif (`476..485:LNPKAKSFKP`, `Phe483` corresponding to human `Phe921`), with no polyQ tract (`max 5Q`) and no transmembrane helices (`max 19-aa KD = 0.679`), but has a compact `375 aa` post-`LSmAD` tail compared with `482–895 aa` in Opisthokont homologs.

### 2. Annotation Review Decisions
- **`GO:0003729` (`mRNA binding`, 4 rows: `PMID:27729395` HDA, `GO_REF:0000033` IBA, `PMID:32344669` IDA, `GO_REF:0000117` IEA) -> `ACCEPT`**:
  - Directly captured bound to poly(A)+ mRNAs in vivo by UV-crosslinking oligo(dT) RNA interactome capture in *Arabidopsis* etiolated seedlings (`PMID:27729395`) and leaves (`PMID:32344669`), reinforcing conserved `LSm`/`LSmAD`/`PAM2` architecture (`GO:0003723` IEA is `TOO_GENERAL`).
- **`GO:0005515` (`protein binding`, IPI `PMID:15650869` with `AGI_LocusCode:AT4G34110` `PAB2`) -> `REMOVE`**:
  - `PMID:15650869` establishes PAM2-mediated interaction with the PABC domain of *Arabidopsis* `PAB2`; bare `GO:0005515` is removed per `protein_binding_policy.py` without disputing the verified `CID4`–`PAB2` interaction.
- **`GO:0005634` (`nucleus`, ISM `GO_REF:0000122` AtSubP) -> `REMOVE`**:
  - Sequence-composition `AtSubP` prediction (`GO_REF:0000122`) has no experimental support in *Arabidopsis* (`CID4` is a cytoplasmic mRNA/PABP-interacting protein; root organelle rule respected).
- **`GO:0010494` (`cytoplasmic stress granule`, IBA `GO_REF:0000033`) -> `ACCEPT` vs. `GO:0034063` (`stress granule assembly`, IBA `GO_REF:0000033`) -> `REMOVE`**:
  - In exact agreement with `PTHR12854-review.yaml`, `GO:0010494` is conserved `FAMILY_WIDE` across Unikonts and Bikonts, whereas `GO:0034063` (`stress granule assembly`) is restricted to Opisthokonta (`PTN000304341`; `TOO_DEEP` at root `PTN000304339`), as neither `CID4`, `CID3` (`PMID:33802796`), nor *T. brucei* `PBP1` has been shown to promote stress-granule assembly and Bikont members lack the expanded Opisthokont C-terminal low-complexity assembly tail.
