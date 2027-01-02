# Curation Notes for Mouse `Dennd11` (`UniProtKB:Q3UHG7`)

## 1. Literature Search Record (2026-12-30)

- Exhaustive PubMed searches conducted on 2026-12-30 for `("Dennd11"[tiab] OR "Kiaa1147"[tiab] OR "Lchn"[tiab] OR "243780"[uid]) AND (mouse OR murine OR "Mus musculus")` returned **0 functional biochemical or genetic characterization papers** on mouse `Dennd11` (`MGI:2444256`, `UniProtKB:Q3UHG7`).
- Only large-scale cDNA sequencing publications cite mouse `Dennd11` (`PMID:12693553` Okazaki et al. 2003 cloning mouse `mKIAA1147` from brain cDNA; `PMID:16141072` Carninci et al. 2005 FANTOM3 cloning full-length isoforms `Q3UHG7-1` and `Q3UHG7-2`). Neither study assays molecular function, subcellular localization, or knockout phenotypes.

## 2. Comparative, Isoform, and Structural Context (`PTHR31017:SF2`)

- **Sequence and isoforms**: Canonical mouse `Dennd11` (`Q3UHG7-1`, 455 aa) is a soluble tripartite `uDENN` (`15–187`)–`cDENN` (`214–362`)–`dDENN` (`364–455`) protein (`maxKD19 = 1.637`) belonging to `PANTHER:PTHR31017:SF2` (`DENN DOMAIN-CONTAINING PROTEIN 11`, clade root `PANTHER:PTN002025417`). Alternative splice isoform `Q3UHG7-2` (`VSP_030494`, missing residues `392–455`) retains the intact `uDENN` and `cDENN` lobes (including `R147` and `G114`) while truncating the C-terminal two-thirds of `dDENN`.
- **Candidate monomeric DENN Arf-GAP vs erroneous UniProt GEF claim**: Like human `DENND11` (`A4D1U4`), mouse `Dennd11` conserves the `uDENN` β4–β5 loop arginine finger at **`R147`** (`140-154 PVESELERGARMKSV`) and structural glycine **`G114`**, aligned to the essential catalytic arginine finger `R116` of *S. cerevisiae* `Avl9` and `R111` of human `AVL9` (`PMID:42714338`, `interpro/panther/PTHR31017/PTHR31017-bioinformatics/RESULTS.md`), while lacking conservation at the `DENND1B` Rab-GEF surface. UniProt's `CC:FUNCTION` claim `"Probable guanine nucleotide exchange factor (GEF). May promote the exchange of GDP to GTP, converting inactive GDP-bound small GTPases into their active GTP-bound form (Probable)."` is an unsupported homology extrapolation recorded as `WRONG_STATEMENT` on `UNIPROT`.
- **Mammalian ortholog biology**: Rat `LCHN` (`Dennd11`, `UniProtKB:Q0PGW2`, 455 aa) is induced in adult rat hippocampus after transient forebrain ischemia, localizes to neuronal somatodendritic cytoplasm and dendritic growth cones, and stimulates axonal and dendritic outgrowth and branching upon overexpression (`PMID:17394467`).

## 3. Annotation Decisions

- `GO:0003674` (`molecular_function`, `ND`, `GO_REF:0000015`): **`ACCEPT`** with `nd_case: TRUE_GAP` and paired `BIOLOGY` (`dark_aspect: MF_DARK`) knowledge gap, because zero mouse-specific or `SF2`-clade experimental publications establish the molecular activity of `Dennd11`.
- `GO:0005737` (`cytoplasm`, `IBA` from `PANTHER:PTN001256550` / `UniProtKB:Q8NBF6`): **`KEEP_AS_NON_CORE`** (per eukaryotic cytoplasm policy), supported by soluble tripartite DENN architecture and somatodendritic/growth-cone cytoplasmic localization of rat `LCHN` (`PMID:17394467`).
