# Non-Circular Sequence and Phylogenetic Survey of PANTHER `PTHR15505`

## 1. Data Provenance and Non-Circularity

- **PANTHER release**: `19.0` (read exclusively from local TreeGrafter/library SQLite bundle `.cache/panther_release/PANTHER19.0.sqlite` and `PTHR15505-entries.csv`).
- **Strict non-circularity**: Zero GOA annotations, QuickGO records, UniProt functional comments, or PAINT IBD/IRD tables were read by `analyze.py`.
- **Family size**: `63` leaf proteins from `30` reference proteomes across `3` PANTHER subfamilies (`62` internal phylogenetic nodes; `380` match-state alignment columns; family root `PANTHER:PTN001322443`, `SPECIATION`, `Eukaryota`).

## 2. Subfamily Phylogenetic Topology and Length Architecture

| Subfamily | Clade LCA Node | Event / Taxon | Subfamily Leaves | Leaves Under LCA | Topology | Species | Median Length (Range, aa) |
| :--- | :--- | :--- | ---: | ---: | :--- | ---: | :--- |
| `PTHR15505:SF1` | `PANTHER:PTN002496158` (`AN4`) | `SPECIATION` / `Bilateria` | 24 | 24 | Monophyletic clade | 22 | 260 (257–537) |
| `PTHR15505:SF3` | `PANTHER:PTN001435991` (`AN53`) | `SPECIATION` / `Deuterostomia` | 22 | 22 | Monophyletic clade | 21 | 381 (340–525) |
| `PTHR15505:SF4` | `PANTHER:PTN001322443` (`AN0`) | `SPECIATION` / `Eukaryota` | 17 | 63 | Paraphyletic grade | 16 | 105 (92–1308) |

- **Subfamily tree decomposition**: `PTHR15505:SF1` (`BAMBI`, `24` leaves) and `PTHR15505:SF3` (`CATIP`, `22` leaves) each form strictly monophyletic clades rooted at `PANTHER:PTN002496158` (`Bilateria`) and `PANTHER:PTN001435991` (`Deuterostomia`), respectively. By contrast, `PTHR15505:SF4` (`RIIAD1`, `17` leaves) is paraphyletic across the family root `PANTHER:PTN001322443`: it comprises `10` deuterostome `RIIAD1` orthologs in a monophyletic chordate/echinoderm clade `PANTHER:PTN002310999` (`AN96`, sister to `PTHR15505:SF3` beneath duplication node `PANTHER:PTN008560088`) plus `7` non-deuterostome/protist leaves (`BATDJ, GIAIC, HELRO, NEMVE, PARTE, TRICA`).

## 3. Why PANTHER Clustered Three Distinct Protein Architectures Into `PTHR15505`

Partitioning the `380`-column PANTHER alignment around the single region occupied by all three subfamilies — columns `292..343` (`52` columns, spanning `Q13145` `144..198`, `Q7Z7H3` `309..373`, and `A6NNX1` `30..81`) — exposes both a genuine domain homology (`SF3` vs `SF4`) and a classic HMM profile-drift artifact (`SF1` vs `SF3`/`SF4`):

1. **Genuine RIIa dimerization/docking (D/D) homology between `PTHR15505:SF3` (`CATIP`) and `PTHR15505:SF4` (`RIIAD1`)**: `14` of `17` `SF4` leaves (including all `10` deuterostome `RIIAD1` proteins, `92–149` aa) are standalone RIIa D/D-domain proteins that leave N-terminal columns `1..291` almost completely empty (`<= 14` occupied columns; `8` columns in human `A6NNX1`, where residues `30..81` map directly to columns `292..343`). `PTHR15505:SF3` (`CATIP`) fuses an N-terminal globular domain (`Q7Z7H3` aligned across columns `3..291`, mean `277.5` of `291` columns occupied across `SF3`) to a homologous C-terminal RIIa-like D/D helical bundle (`Q7Z7H3` `309..373`, sharing `Pos312, Pos317, Pos318, Pos324, Pos326, Pos327, Pos328, Pos331, Pos332, Pos335, Pos336, Pos337, Pos343, Pos344, Pos346, Pos347, Pos348, Pos350, Pos351, Pos373` hydrophobic ridge positions and the inter-helical turn proline `Pro340` / `Pro61` with `RIIAD1`). Only `3` non-chordate `SF4` outliers (`TRICA:A0A139WG80, GIAIC:A8BUW4, GIAIC:A8BGD8`, `386–1308` aa) carry unrelated N-terminal extensions.
2. **Spurious HMM profile-drift inclusion of `PTHR15505:SF1` (`BAMBI`)**: In columns `304..318` (`15` columns), where `CATIP` (`Q7Z7H3` `321..335`, `HPEAHALISDFLLFL`) and `RIIAD1` (`A6NNX1` `42..56`, `HKEVEWLISGFFREI`) carry soluble amphipathic α-helix 1 of the cytoplasmic RIIa D/D bundle, PANTHER aligned the **single-pass lipid-bilayer transmembrane helix** of `BAMBI` (`Q13145` `153..171`, `APIAGGLILVLLIML`). Having anchored on that leucine/isoleucine-rich hydrophobic helix, the profile HMM forced `BAMBI`'s disulfide-rich extracellular TGF-beta pseudoreceptor ectodomain across N-terminal columns `6..291` on top of `CATIP`'s unrelated intracellular N-terminal domain (`11.5%` full-alignment identity between human `Q13145` and `Q7Z7H3`, and `13.7%` between `Q13145` and `A6NNX1`).

### Pairwise Aligned Sequence Identities Among Target Proteins

| Protein A | Protein B | Full PANTHER MSA Identity | Shared Core (`cols 292..343`) Identity |
| :--- | :--- | ---: | ---: |
| HUMAN BAMBI (`Q13145`) | MOUSE Bambi (`Q9D0L6`) | 197/211 (93.4%) | 41/42 (97.6%) |
| HUMAN BAMBI (`Q13145`) | DANRE bambia (`Q9DFZ0`) | 151/201 (75.1%) | 39/42 (92.9%) |
| HUMAN BAMBI (`Q13145`) | HUMAN CATIP (`Q7Z7H3`) | 21/183 (11.5%) | 11/42 (26.2%) |
| HUMAN BAMBI (`Q13145`) | MOUSE Catip (`B9EKE5`) | 26/211 (12.3%) | 11/42 (26.2%) |
| HUMAN BAMBI (`Q13145`) | HUMAN RIIAD1 (`A6NNX1`) | 7/51 (13.7%) | 5/42 (11.9%) |
| MOUSE Bambi (`Q9D0L6`) | DANRE bambia (`Q9DFZ0`) | 151/201 (75.1%) | 38/42 (90.5%) |
| MOUSE Bambi (`Q9D0L6`) | HUMAN CATIP (`Q7Z7H3`) | 22/183 (12.0%) | 12/42 (28.6%) |
| MOUSE Bambi (`Q9D0L6`) | MOUSE Catip (`B9EKE5`) | 27/211 (12.8%) | 12/42 (28.6%) |
| MOUSE Bambi (`Q9D0L6`) | HUMAN RIIAD1 (`A6NNX1`) | 7/51 (13.7%) | 5/42 (11.9%) |
| DANRE bambia (`Q9DFZ0`) | HUMAN CATIP (`Q7Z7H3`) | 29/179 (16.2%) | 11/42 (26.2%) |
| DANRE bambia (`Q9DFZ0`) | MOUSE Catip (`B9EKE5`) | 33/207 (15.9%) | 10/42 (23.8%) |
| DANRE bambia (`Q9DFZ0`) | HUMAN RIIAD1 (`A6NNX1`) | 8/51 (15.7%) | 6/42 (14.3%) |
| HUMAN CATIP (`Q7Z7H3`) | MOUSE Catip (`B9EKE5`) | 246/338 (72.8%) | 42/52 (80.8%) |
| HUMAN CATIP (`Q7Z7H3`) | HUMAN RIIAD1 (`A6NNX1`) | 19/68 (27.9%) | 18/52 (34.6%) |
| MOUSE Catip (`B9EKE5`) | HUMAN RIIAD1 (`A6NNX1`) | 19/69 (27.5%) | 18/52 (34.6%) |

## 4. Quantitative Architectural Contrasts Across All Leaves

| Architectural Feature | `PTHR15505:SF1` (`BAMBI`) | `PTHR15505:SF3` (`CATIP`) | `PTHR15505:SF4` (`RIIAD1`) |
| :--- | :--- | :--- | :--- |
| Internal 19-aa TM window (`KD >= 1.8` after aa `30`) | `24/24` (`2.75–2.97`) | `0/22` (`0.92–1.77`) | `0/17` (`0.13–1.46`) |
| N-terminal 12-aa signal window (`KD >= 1.5` in aa `1..30`) | `21/24` (`-0.56–2.10`) | `1/22` (`-0.88–1.55`) | `0/17` (`-0.60–1.21`) |
| Uncharged helix in `cols 304..318` (`0` `D/E/K/R` residues) | `24/24` (mean KD `2.66`) | `0/22` (mean KD `0.77`) | `1/17` (mean KD `0.31`) |
| All `10` mature ectodomain Cys conserved (`Q13145` `Cys30, Cys32, Cys37, Cys44, Cys51, Cys69, Cys80, Cys98, Cys99, Cys104`) | `24/24` (`10–10` Cys) | `0/22` (`0–2` Cys) | `0/17` (`0–1` Cys) |
| Cytoplasmic tail Cys cluster (`>= 3` of `Q13145` `Cys215, Cys225, Cys226, Cys229`) | `22/24` | `0/22` | `0/17` |
| RIIa α1–α2 turn proline (`col 323`: `Q7Z7H3` `Pro340` / `A6NNX1` `Pro61`) | `0/24` | `22/22` | `17/17` |
| RIIa amphipathic ridge retention (`>= 18/20` hydrophobic positions) | `0/24` | `21/22` | `10/17` |
| N-terminal `CATIP_N` `Q7Z7H3` `Phe35` (`col 29`) | `0/24` `Phe` | `17/22` `Phe` (`18/20` aligned `F/L`) | `0/17` `Phe` |
| Post-RIIa C-terminal tail length (median, range in aa) | `62` (`56–69`) | `14` (`1–160`) | `11` (`3–135`) |

## 5. Subfamily-Specific Sequence Details for the Six Target Proteins

| Target Protein | Subfamily | Leaf / PTN | Length (aa) | Signal KD12 (Start) | Max Internal KD19 (Start) | Ectodomain Cys | RIIa Ridge / Turn Pro | Post-Core Tail (Acidic %) |
| :--- | :--- | :--- | ---: | :--- | :--- | ---: | :--- | :--- |
| HUMAN BAMBI (`Q13145`) | `PTHR15505:SF1` | `AN15` / `PANTHER:PTN002496159` | 260 | `2.02` (`aa 12`) | `2.87` (`aa 153`) | 10/10 | 13/20 / `non-Pro` | 62 aa (`11.3%` `D/E`) |
| MOUSE Bambi (`Q9D0L6`) | `PTHR15505:SF1` | `AN20` / `PANTHER:PTN000398726` | 260 | `2.02` (`aa 12`) | `2.87` (`aa 153`) | 10/10 | 13/20 / `non-Pro` | 62 aa (`11.3%` `D/E`) |
| DANRE bambia (`Q9DFZ0`) | `PTHR15505:SF1` | `AN46` / `PANTHER:PTN000398739` | 258 | `1.93` (`aa 9`) | `2.87` (`aa 144`) | 10/10 | 13/20 / `non-Pro` | 69 aa (`10.1%` `D/E`) |
| HUMAN CATIP (`Q7Z7H3`) | `PTHR15505:SF3` | `AN65` / `PANTHER:PTN002496157` | 387 | `-0.17` (`aa 19`) | `1.17` (`aa 326`) | 1/10 | 20/20 / `Pro` | 14 aa (`21.4%` `D/E`) |
| MOUSE Catip (`B9EKE5`) | `PTHR15505:SF3` | `AN70` / `PANTHER:PTN001811001` | 520 | `0.22` (`aa 10`) | `1.20` (`aa 154`) | 1/10 | 19/20 / `Pro` | 160 aa (`53.7%` `D/E`) |
| HUMAN RIIAD1 (`A6NNX1`) | `PTHR15505:SF4` | `AN103` / `PANTHER:PTN002496160` | 92 | `0.29` (`aa 13`) | `0.33` (`aa 47`) | 0/10 | 20/20 / `Pro` | 11 aa (`9.1%` `D/E`) |

## 6. Key Structural Conclusions for Phylogenetic Annotation Scope

- **No functional annotation is safe family-wide (`PANTHER:PTN001322443`)**: `PTHR15505` combines an integral plasma-membrane disulfide-bonded pseudoreceptor clade (`PTHR15505:SF1`, `24/24` transmembrane with `24/24` conserved ectodomain cysteines) with two soluble intracellular RIIa D/D-domain groups (`PTHR15505:SF3` and `PTHR15505:SF4`, `0/22` and `0/17` internal transmembrane windows, `0` complete ectodomain Cys motifs).
- **`PTHR15505:SF1` (`BAMBI`) lacks any kinase catalytic domain**: Across all `24` leaves, the cytoplasmic tail downstream of the transmembrane segment is only `89–143` aa (human `Q13145`: `89` aa after the 19-aa TM peak), far too short for a ~250–300 aa eukaryotic protein kinase fold, while preserving a cysteine-containing cytoplasmic homodimerization segment (`Cys215, Cys225, Cys226, Cys229` in `Q13145`).
- **`PTHR15505:SF3` (`CATIP`) vs `PTHR15505:SF4` (`RIIAD1`) modular boundary**: Both subfamilies share the amphipathic RIIa D/D α-hairpin (`A6NNX1` `Pos33, Pos38, Pos39, Pos45, Pos47, Pos48, Pos49, Pos52, Pos53, Pos56, Pos57, Pos58, Pos64, Pos65, Pos67, Pos68, Pos69, Pos71, Pos72, Pos81` aligned to `Q7Z7H3` `Pos312, Pos317, Pos318, Pos324, Pos326, Pos327, Pos328, Pos331, Pos332, Pos335, Pos336, Pos337, Pos343, Pos344, Pos346, Pos347, Pos348, Pos350, Pos351, Pos373`, plus `Pro61` / `Pro340` conserved in `17/17` `SF4` and `22/22` `SF3` leaves), whereas only `PTHR15505:SF3` carries the ~290-aa N-terminal domain containing `Q7Z7H3` `Phe35` (`17/22` `Phe` across `SF3`). In addition, `2` `SF3` leaves (`MOUSE:B9EKE5, RAT:M0RAU5`) append an extended low-complexity acidic C-terminal tail (`130–160` aa, `53.7%–56.9%` `Asp/Glu`) absent from human `Q7Z7H3` (`14` aa post-core tail).
