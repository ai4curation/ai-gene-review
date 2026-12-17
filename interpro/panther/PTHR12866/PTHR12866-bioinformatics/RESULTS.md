# PANTHER:PTHR12866 (`UBIQUITIN-LIKE-CONJUGATING ENZYME ATG3`) Architecture, Tree, and Active-Site Survey

## 1. Purpose and Reproducibility

`PANTHER:PTHR12866` unites two ancient eukaryotic autophagy ubiquitin-like E2 conjugating enzyme lineages—**`PTHR12866:SF2` (`ATG3`)** (with nested *Brassica* clade **`PTHR12866:SF11`**) and non-chordate **`PTHR12866:SF5` (`ATG10`)** (with nested *Caenorhabditis* paralog clade **`PTHR12866:SF10`**)—under a single pre-eukaryotic duplication root (`PTN000305307`). Five of the eight PAINT `IBD` assertions in `PTHR12866-paint.tsv` sit at the duplication root `PTN000305307`, where every experimental seed comes exclusively from `SF2` (`ATG3`). This non-circular bioinformatics analysis tests sequence, motif, insertion, and structural-helix conservation across all 182 PANTHER 19.0 tree leaves and all 46 Swiss-Prot family entries (60 total proteins in `member_architectures.tsv`), using only primary amino acid sequences, the PANTHER 19.0 alignment/tree, and published structural benchmarks.

Reproduce from the repository root:

```bash
python interpro/panther/PTHR12866/PTHR12866-bioinformatics/survey_pthr12866.py
```

Outputs: `member_architectures.tsv` (60 UniProtKB entries verified against live UniProt sequences and sequence versions).

---

## 2. Phylogenetic Topology of `PTHR12866` (PANTHER 19.0: 182 Leaves, 100 Species, 4 Subfamilies)

The family root **`PTN000305307` (`AN0`)** is an ancient pre-`Eukaryota` **`DUPLICATION`** node that bifurcates cleanly into two eukaryotic paralog branches:

1. **`PTN000305308` (`AN1`, `SPECIATION` at `Eukaryota`, 128 leaves, 97 species) — the `ATG3` (Atg8-family–PE E2) clade**:
   - **`PTHR12866:SF2`** (*UBIQUITIN-LIKE-CONJUGATING ENZYME ATG3*, 123 leaves): single-copy or low-copy `ATG3` orthologs spanning Chordata (`PTN004390437`, 25 leaves, including human `Q9NT62`, mouse `Q9CPX6`, horse `A0A3Q2L0A4`), Invertebrate Metazoa (including *Drosophila* `Atg3` `Q9VVS6` and *C. elegans* `atg-3` `Q9N369` under `PTN000305348`), Fungi (`PTN000983703`, 15 leaves, including *S. cerevisiae* `ATG3` `P40344` and *S. pombe* `atg3` `O43035`), Amoebozoa (`PTN000983721`, 3 leaves, including *Dictyostelium* `atg3` `Q550A8`), Alveolata (`PTN000305364`, 6 leaves, including *Plasmodium falciparum* `C0H519`), and Viridiplantae (`PTN000305372`, 61 leaves total: 56 `SF2` leaves including *Arabidopsis thaliana* `ATG3` `Q0WWQ1` plus 5 `SF11` leaves).
   - **`PTHR12866:SF11`** (*(RAPE) HYPOTHETICAL PROTEIN*, 5 leaves): a *Brassica*-specific clade (`PTN007594750` `AN200`) nested inside Brassicaceae (`PTN008543514`) within `PTN000305372`. Three leaves (`A0A078FHY9`, `A0A078HVH0`, `M4EIS4`, 306–310 aa) are intact *Brassica* `ATG3` homeologs retaining all `ATG3` active-site and allosteric motifs, whereas two *Brassica napus* leaves (`A0A078F6F4` at `PTN007594756`, 251 aa; `A0A078GHT4` at `PTN007594757`, 166 aa) are C-terminally truncated gene models missing the entire `KT`/`HPC` catalytic region.

2. **`PTN001767506` (`AN246`, `SPECIATION` at `Eukaryota`, 54 leaves, 43 species) — the non-chordate `ATG10` (Atg12–Atg5 E2) clade**:
   - **`PTHR12866:SF5`** (*AUTOPHAGY-RELATED 10, ISOFORM B*, 52 leaves): non-chordate `ATG10` orthologs across Ecdysozoa/Bilateria (`PTN008543520`, 7 leaves, including *Drosophila melanogaster* `Atg10` `Q4V6A8` at `PTN002292713` and *C. elegans* `atg-10` `Q18991` under `PTN000305382`), Saccharomycotina/Pezizomycotina (`PTN008543522`, including *Candida albicans* `ATG10` `Q5AEI2`), Amoebozoa (`PTN000983737`, including *Dictyostelium discoideum* `atg10` `Q55EL2`), and Bikonts (`PTN007594771`, 43 leaves: single excavate leaf *Trichomonas vaginalis* `A2F7M9` at `PTN000983741` plus `PTN008543524` Bryophyta-Tracheophyta [`Embryophyta`, `NCBITaxon:3193`], 42 land-plant leaves including *Arabidopsis thaliana* `ATG10` `Q8VZ52`). Chordate `ATG10` (human `Q9H0Y0`) and *S. cerevisiae* `Atg10` (`Q07879`) are classified in a separate PANTHER family (`PTHR14957`); in UniProt release 2026_05, `Q4V6A8` has also been reassigned by InterPro's updated PANTHER HMM scan to `PTHR14957:SF1`, while remaining leaf `PTN002292713` of `PTHR12866:SF5` in PANTHER 19.0 PAINT.
   - **`PTHR12866:SF10`** (*INTEGRASE*, 2 leaves): a *Caenorhabditis*-specific paralog pair at **`PTN004390441` (`AN254`)** sister to *Caenorhabditis* `atg-10` (`PTN000305382`), comprising *C. elegans* `D2085.7` (`Q18995`, leaf `PTN004390442`, 174 aa; encoded in the same `D2085` cosmid cluster as `atg-10`/`D2085.2` `Q18991`) and *C. briggsae* `CBG00516` (`A8WNQ2`, leaf `PTN002292712`, 172 aa). Despite the automated PANTHER label `INTEGRASE`, both proteins are divergent pseudo-E2 paralogs of nematode `atg-10` that have lost the catalytic cysteine and histidine.

---

## 3. Subfamily Summary Across All 182 PANTHER 19.0 Leaves

Alignment columns are 0-based in the 249-column PANTHER 19.0 `PTHR12866` MSA, anchored on human `ATG3` (`Q9NT62`, SV 1, 314 aa): core `beta1` start (`Pos 32` = `col 26`), pre-FR `beta2` end (`Pos 75` = `col 69`), post-FR `beta3` start (`Gln196` = `col 134`), auto-conjugation `Lys243` (`col 181`), allosteric `Thr244` (`col 182`), and catalytic `His262-Pro263-Cys264` (`cols 199-200-201`).

| Subfamily | Clade PTN | Leaves | Length range (median) | Pre-`beta3` span (aa) | Intact `HPC` (`Cys` at col 201) | Allosteric `Thr` at col 182 | Acceptor `Lys` at col 181 | Architectural verdict |
|---|---|---|---|---|---|---|---|---|
| `PTHR12866:SF2` | `PTN000305308` | 123 | 108–927 (314) | 155–269 | 117/123 (5 C-term fragments, 1 `HPK` `A0A0A0KUC8`) | 118/123 (100% of non-fragments) | 110/123 (93% of non-fragments) | Full-length Atg8–PE E2 (`ATG3`) with N-terminal amphipathic helix + ~85 aa FR + `KT` + `HPC` |
| `PTHR12866:SF11` | `PTN007594750` | 5 | 166–310 (306) | 183–187 (3 intact) | 3/5 (2 *B. napus* C-term fragments `A0A078F6F4`, `A0A078GHT4`) | 3/5 (100% of intact) | 3/5 (100% of intact) | *Brassica* `ATG3` homeologs (3 intact E2s, 2 truncated models) |
| `PTHR12866:SF5` | `PTN001767506` | 52 | 119–279 (229) | 22–115 | 50/52 (2 C-term fragments `A0A6I8NGL7`, `A0A078GZW0`) | **0/52 (0%)** | **0/52 (0%)** | Compact non-chordate Atg12–Atg5 E2 (`ATG10`): retains `HPC`, lacks `ATG3` N-terminal helix, FR insertion, and allosteric `Thr` |
| `PTHR12866:SF10` | `PTN004390441` | 2 | 172–174 (174) | 37–42 | **0/2 (`NPD` / `NPE`; MSA col 199 `Y115`/`Y111` via unaligned `KN`)** | **0/2 (0%)** | **0/2 (0%)** | Catalytically dead *Caenorhabditis* pseudo-E2 paralogs (`Cys->Asp119/Glu115`) |

---

## 4. Exact Sequence Coordinates and Motif Windows (100% Verified Against Live UniProt SQ)

All sequence windows below are 1-based inclusive coordinates verified against live UniProtKB sequences (`member_architectures.tsv`):

| Accession (SV) | Gene / Species | Subfamily | Length | N-terminal segment (1–18) | Pre-`beta3` (aa) | `KT` / col 181–182 window | Catalytic `HPC` / col 199–201 window | Functional class |
|---|---|---|---|---|---|---|---|---|
| `Q9NT62` (SV 1) | `ATG3` (*H. sapiens*) | `PTHR12866:SF2` | 314 | `1-MQNVINTVKGKALEVAEY-18` | 195 | `241-VKKTVTI-247` (`K243`, `T244`) | `261-VHPCRHA-267` (`C264`) | Atg8/LC3–PE E2 (`ATG3`) |
| `Q9CPX6` (SV 1) | `Atg3` (*M. musculus*) | `PTHR12866:SF2` | 314 | `1-MQNVINTVKGKALEVAEY-18` | 195 | `241-VKKTVTI-247` (`K243`, `T244`) | `261-VHPCRHA-267` (`C264`) | Atg8/LC3–PE E2 (`ATG3`) |
| `A0A3Q2L0A4` (SV 1) | `ATG3` (*E. caballus*) | `PTHR12866:SF2` | 342 | `1-MQNVINTVKGKALEVAEY-18` | 195 | `269-VKKTVTI-275` (`K271`, `T272`) | `289-VHPCRHA-295` (`C292`) | Atg8/LC3–PE E2 (`ATG3`) |
| `A0A9L0IHI0` (SV 1) | `ATG3` (*E. asinus*) | `PTHR12866:SF2` | 342 | `1-MQNVINTVKGKALEVAEY-18` | 223 | `269-VKKTVTI-275` (`K271`, `T272`) | `289-VHPCRHA-295` (`C292`) | Atg8/LC3–PE E2 (`ATG3`) |
| `A0A9L0J149` (SV 1) | `ATG3` (*E. asinus*) | `PTHR12866:SF2` | 314 | `1-MQNVINTVKGKALEVAEY-18` | 195 | `241-VKKTVTI-247` (`K243`, `T244`) | `261-VHPCRHA-267` (`C264`) | Atg8/LC3–PE E2 (`ATG3`) |
| `Q9VVS6` (SV 1) | `Atg3` (*D. melanogaster*) | `PTHR12866:SF2` | 330 | `1-MQSVLNTVKGTALNVAEY-18` | 210 | `256-AKKTVTM-262` (`K258`, `T259`) | `276-VHPCRHA-282` (`C279`) | Atg8–PE E2 (`Atg3`) |
| `Q9N369` (SV 1) | `atg-3` (*C. elegans*) | `PTHR12866:SF2` | 305 | `1-MQNLVNNLKSAALQIGET-18` | 187 | `233-SNKTITV-239` (`K235`, `T236`) | `252-VHPCKHA-258` (`C255`) | Atg8–PE E2 (`atg-3`) |
| `P40344` (SV 1) | `ATG3` (*S. cerevisiae*) | `PTHR12866:SF2` | 310 | `1-MIRSTLSSWREYLTPITH-18` | 164 | `210-RTKTATI-216` (`K212`, `T213`) | `231-IHPCKHA-237` (`C234`) | Atg8–PE E2 (`Atg3`) |
| `O43035` (SV 1) | `atg3` (*S. pombe*) | `PTHR12866:SF2` | 275 | `1-MAQRLTSAFLNWREHITP-18` | 155 | `203-AGKTVTM-209` (`K205`, `T206`) | `224-VHPCKHA-230` (`C227`) | Atg8–PE E2 (`Atg3`) |
| `Q0WWQ1` (SV 2) | `ATG3` (*A. thaliana*) | `PTHR12866:SF2` | 313 | `1-MVLSQKLHEAFKGTVERI-18` | 190 | `236-ARKTVTI-242` (`K238`, `T239`) | `255-VHPCRHG-261` (`C258`) | Atg8–PE E2 (`ATG3`) |
| `Q550A8` (SV 3) | `atg3` (*D. discoideum*) | `PTHR12866:SF2` | 338 | `1-MLTSFQQAVHKAYVKTVE-18` | 220 | `266-AHKTVTI-272` (`K268`, `T269`) | `285-IHPCRHA-291` (`C288`) | Atg8–PE E2 (`atg3`) |
| `A0A7J6JYH3` (SV 1) | `ATG3` (*T. gondii*) | `PTHR12866:SF2` | 398 | `1-MTKPQETPGDAASSSSSS-18` | 269 | `316-AAKTVTV-322` (`K318`, `T319`) | `335-IHPCRHA-341` (`C338`) | Atg8–PE E2 (`TgAtg3`) |
| `A0A078FHY9` (SV 1) | `BnaA09g08620D` (*B. napus*) | `PTHR12866:SF11` | 310 | `1-MVLSQKIHGAFKGAVERM-18` | 187 | `233-ARKTVTI-239` (`K235`, `T236`) | `252-VHPCRHG-258` (`C255`) | Intact *Brassica* `ATG3` |
| `Q4V6A8` (SV 1) | `Atg10` (*D. melanogaster*) | `PTHR12866:SF5` | 172 | `1-MGDLSWKDFLSQAKQFLE-18` | 57 | `107-LHQILTQ-113` (`Q109`, `I110`) | `126-LHPCRTA-132` (`C129`) | Atg12–Atg5 E2 (`Atg10`) |
| `Q18991` (SV 2) | `atg-10` (*C. elegans*) | `PTHR12866:SF5` | 157 | `1-MLTEQQFRDEIRGFVDKM-18` | 45 | `97-ASIRSRI-103` (`I99`, `R100`) | `118-IHPCNTS-124` (`C121`) | Atg12–Atg5 E2 (`atg-10`) |
| `Q5AEI2` (SV 1) | `ATG10` (*C. albicans*) | `PTHR12866:SF5` | 177 | `1-MITNQQFNDNIEEFISIM-18` | 22 | `97-GICRVDL-103` (`C99`, `R100`) | `116-VHPCETL-122` (`C119`) | Atg12–Atg5 E2 (`Atg10`) |
| `Q8VZ52` (SV 1) | `ATG10` (*A. thaliana*) | `PTHR12866:SF5` | 225 | `1-MDSAREVSDGRLTVEGFS-18` | 103 | `156-KWTFITQ-162` (`T158`, `F159`) | `175-LHPCGTE-181` (`C178`) | Atg12–Atg5 E2 (`ATG10`) |
| `Q55EL2` (SV 1) | `atg10` (*D. discoideum*) | `PTHR12866:SF5` | 230 | `1-MLTSKDFRDQAINLIKKW-18` | 97 | `152-TIPYITQ-158` (`P154`, `Y155`) | `171-LHPCETD-177` (`C174`) | Atg12–Atg5 E2 (`atg10`) |
| `Q18995` (SV 2) | `D2085.7` (*C. elegans*) | `PTHR12866:SF10` | 174 | `1-MTELTEERYIRDLSTFVN-18` | 37 | `95-DAIVIEL-101` (`I97`, `V98`) | `116-KNPDDAS-122` (`D119`) | Catalytically dead paralog |
| `A8WNQ2` (SV 2) | `CBG00516` (*C. briggsae*) | `PTHR12866:SF10` | 172 | `1-MTENILTEERYIRDITTF-18` | 42 | `91-DAIVIEL-97` (`I93`, `V94`) | `112-KNPEYSG-118` (`E115`) | Catalytically dead paralog |

*(Note: in one non-tree Saccharomycetales Swiss-Prot entry assigned to `SF5`, Debaryomyces hansenii `Q6BJP0` [SV 2, 221 aa], the catalytic window is `164-VHPCETL-170` [`C167`] and position 148 happens to carry a Thr in `145-PTVTLDS-151` without the `ATG3` FR insertion or N-terminal curvature-sensing helix; across all 52 PANTHER 19.0 tree leaves of `SF5`, `Thr` at MSA column 182 is 0/52.)*

---

## 5. Mechanistic Interpretation for PAINT and Residue-Site Curation

1. **Shared catalytic core (`GO:0019787` `ubiquitin-like protein transferase activity`, `GO:0000045` `autophagosome assembly`) Across `SF2` and `SF5`, Lost in `SF10`**:
   - Both `SF2` (`ATG3`) and `SF5` (`ATG10`) conserve the signature autophagy-E2 **`HPC` active-site triad** (`His262-Pro263-Cys264` in human `Q9NT62`, `His127-Pro128-Cys129` in *Drosophila* `Atg10` `Q4V6A8`, `His176-Pro177-Cys178` in *Arabidopsis* `ATG10` `Q8VZ52`), forming an obligatory thioester intermediate with a ubiquitin-like autophagy modifier (`Atg8` family in `SF2`, `Atg12` in `SF5`) required for autophagosome assembly.
   - By contrast, both leaves of **`PTHR12866:SF10`** (`PTN004390441`: *C. elegans* `D2085.7` `Q18995` and *C. briggsae* `CBG00516` `A8WNQ2`) have lost both the catalytic cysteine and the preceding histidine of the `HPC` triad, carrying contiguous `Asn117-Pro118-Asp119` (`D119` in `116-KNPDDAS-122`) and `Asn113-Pro114-Glu115` (`E115` in `112-KNPEYSG-118`) in primary sequence (with PANTHER 19.0 omitting unaligned `Lys116-Asn117`/`Lys112-Asn113` so MSA col 199 lands on `Y115`/`Y111`). Root `PTN000305307` PAINT IBDs for `GO:0019787` and `GO:0000045` therefore over-propagate into `SF10` and require `ADD_IKR` pruning at `PANTHER:PTN004390441`.

2. **Clean E2-Substrate and Allosteric Split Between `SF2` (`ATG3`) and `SF5` (`ATG10`)**:
   - **`SF2` (`ATG3`, `PTN000305308`)** uniquely possesses three structural modules required for **lipid-acceptor (`PE`) conjugation** (`GO:0141046` `Atg8-family conjugating enzyme activity`, `GO:0006501` `C-terminal protein lipidation`):
     1. **N-terminal curvature-sensing amphipathic leader** (~25–32 aa upstream of core `beta1`, e.g. `1-MQNVINTVKGKALEVAEY-18` in `Q9NT62`, Eisenberg $\mu_H = 0.367$), which detects lipid-packing defects on highly curved phagophore rims (`PMID:24747438`, `PMID:33446636`).
     2. **Inserted ~85–100 aa Flexible Region (`FR`)** expanding the pre-`beta3` region to 155–269 aa, housing overlapping `ATG7` (`RIA7`) and `ATG12` (`RIA12`, `Met157` in `155-ADMEE-159` of `Q9NT62`) binding sites (`PMID:24191030`, `PMID:26043688`) plus the Atg8/LC3 backside-interacting AIM/LIR motif (`PMID:20615880`, `PMID:37252361`).
     3. **Allosteric catalytic `Thr244` (`241-VKKTVTI-247` in `Q9NT62`, `210-RTKTATI-216` [`Thr213`] in yeast `P40344`)**, which substitutes for the canonical E2 oxyanion-hole Asn and is oriented toward the catalytic cysteine only when the `ATG12–ATG5` E3 conjugate binds (`PMID:23503366`). Immediately upstream sits `Lys243` (`K243` in `Q9NT62`/`Q9CPX6`), the acceptor lysine for `ATG12~ATG3` auto-conjugation in mammals (`PMID:20723759`).
   - **`SF5` (`ATG10`, `PTN001767506`)** lacks all three `ATG3`-specific modules (`pre_beta3` = 22–103 aa, 0/52 `Thr` at col 182) because `ATG10` transfers `Atg12` directly onto a protein lysine (`Atg5`) without an E3 enzyme (`GO:0061651` `Atg12 conjugating enzyme activity`, `PMID:10508157`, `PMID:18245858`). PAINT correctly placed `GO:0141046` (`Atg8-family conjugating enzyme activity`) and `GO:0005829` (`cytosol`) at `PTN000305308` rather than at the root `PTN000305307`.

3. **Selective-Autophagy Cargo & Clade Constraints on Root `PTN000305307` PAINT IBDs**:
   - Both `GO:0044804` (`nucleophagy`, seeded solely from *S. cerevisiae* `ATG3` `SGD:S000005290`) and `GO:0061723` (`glycophagy`, seeded solely from *Drosophila* `Atg3` `FB:FBgn0036813`, `PMID:24265594`) are cargo-specific selective-autophagy assertions placed at the pre-eukaryotic `ATG3`/`ATG10` duplication root `PTN000305307` with zero experimental seeds on the `ATG10` branch `PTN001767506` (`SF5` + `SF10`); moving both IBDs via `MOVE_IBD` into the `ATG3` clade `PTN000305308` eliminates cross-paralog leakage into `SF5` (`ATG10`) and catalytically dead `SF10` (`PTN004390441`), and within `PTN000305308`, green plants (`Viridiplantae`, clade `PTN000305372`, 61 leaves including *Arabidopsis* `ATG3` `Q0WWQ1`) synthesize plastidial starch rather than cytosolic glycogen and lack a glycogen-autophagy pathway, requiring clade-level pruning via `ADD_IRD` on `PTN000305372`.
   - `GO:0000407` (`phagophore assembly site`, seeded from `SGD:S000005290`) sits at root `PTN000305307` across both active PAS-recruited E2 paralogs (`ATG3` and `ATG10`) and over-propagates into the catalytically inactive *Caenorhabditis* `SF10` paralogs (`PTN004390441`).

4. **Cross-Species Residue Numbering Check for Human `ATG3` (`Q9NT62`) vs Yeast `Atg3` (`P40344`)**:
   - In *S. cerevisiae* `Atg3` (`P40344`, SV 1), Esa1 acetylates `Lys19` (`17-THKST-21`) and `Lys48` (`46-TWKWN-50`) (`PMID:22539722`, `PMID:28327644`). In human `ATG3` (`Q9NT62`, SV 1), positions 19 and 48 are **`Leu19` (`17-EYLTP-21`)** and **`His48` (`46-LVHHC-50`)**—neither residue is a lysine, refuting automated yeast-to-human `K19/K48` coordinate transposition.
