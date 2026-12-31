# Bioinformatics Survey of `PANTHER:PTHR13038` (`APG9 AUTOPHAGY 9`)

## 1. Overview & Non-Circular Methodology

`PANTHER:PTHR13038` (`APG9 AUTOPHAGY 9`) encodes the conserved eukaryotic multi-pass membrane phospholipid scramblase family (`ATG9` in fungi, plants, protists, and non-vertebrate metazoans; `ATG9A` and `ATG9B` in jawed vertebrates). Reproducible, strictly non-circular sequence and structural-topology analysis was executed via `survey_pthr13038.py` using only:

1. The PANTHER 19.0 phylogenetic tree and multiple sequence alignment (`850` alignment columns across `144` reference-proteome leaves in `95` species; `279` total tree nodes across `5` subfamilies).
2. Committed UniProt flatfiles (`genes/*/*/*-uniprot.txt`) and UniProt sequence/version records (`42` reviewed Swiss-Prot entries in `PTHR13038-entries.csv`, of which `20` sit in the `144`-leaf PANTHER 19.0 tree and `22` are non-tree fungal strains or *Pongo abelii* `Q5RCS0`).
3. Cryo-EM structural coordinates of homotrimeric human `ATG9A` (`UniProtKB:Q7Z3C6`, `SV=3`, `839 aa`; `PDB:6WQZ`, `PDB:6WR4`, `PDB:7JLO`; Guardia et al. 2020 `PMID:32610138`; Maeda et al. 2020 `PMID:33106659`) and *Arabidopsis thaliana* / *Schizosaccharomyces pombe* `Atg9` (`Matoba et al. 2020`, `PMID:33106658`).

No GOA annotation tables (`*-goa.tsv`) or PAINT assertion files were read as input by `survey_pthr13038.py`. Per-member domain completeness and residue coordinates are recorded in `member_architectures.tsv` (`166` rows: `144` PANTHER 19.0 tree leaves plus `22` non-tree Swiss-Prot entries).

---

## 2. Tree Architecture & Subfamily Partition

In PANTHER 19.0, `PANTHER:PTN000315580` (`NCBITaxon:2759`, `Eukaryota`) is the speciation root of `PTHR13038` (`144` leaves, `95` species), splitting into `PANTHER:PTN000315581` (`Unikonts`, `71` leaves, `50` species) and `PANTHER:PTN007600571` (`Bikonts`, `73` leaves, `45` species). Three lineage-specific gene duplications carve dedicated subfamilies out of the ancestral `PTHR13038:SF10` grade:

| Subfamily ID | Official `panther.obo` Name | Defining Clade Node | Tree Leaves | Swiss-Prot (`entries.csv`) | Taxonomic Scope & Architectural Signature |
|---|---|---|---:|---:|---|
| `PANTHER:PTHR13038:SF10` | `AUTOPHAGY-RELATED PROTEIN 9` | `PANTHER:PTN000315580` (`Eukaryota`, ancestral grade) | 98 | 35 | Single-copy or basal eukaryotic `ATG9` across Fungi (`Q12142`, `O74312`), non-vertebrate Metazoa (`Q9TXN6`, `A0A0B4KF86`), Amoebozoa (`Q54NA3`), Stramenopiles, Excavates, and Viridiplantae (`Q8RUS5`); lacks vertebrate `YXX[LIVM]E` AP-4 motif |
| `PANTHER:PTHR13038:SF13` | `AUTOPHAGY-RELATED PROTEIN 9A` | `PANTHER:PTN002660414` (`Euteleostomi`, post-`PTN000315586` vertebrate duplication) | 20 | 5 | Ubiquitous jawed-vertebrate `ATG9A` (`Q7Z3C6`, `Q68FE2`, `Q5FWU3`, `Q3T904`, `Q5RCS0`); compact ~35–61 aa cytosolic N-tail bearing invariant `YQRLE` AP-4 TGN-export motif (`8-YQRLE-12` in human/mouse) |
| `PANTHER:PTHR13038:SF14` | `AUTOPHAGY-RELATED PROTEIN 9B` | `PANTHER:PTN002660406` (`Euteleostomi`, post-`PTN000315586` vertebrate duplication) | 19 | 2 | Tissue-restricted jawed-vertebrate `ATG9B` / `NOS3AS` (`Q674R7`, `Q6EBV9`); retains core scramblase pore and `YXX[LIVM]E` AP-4 motif (`151-YERLE-155` in human `Q674R7`, `150-YERLE-154` in mouse `Q6EBV9`) displaced downstream in eutherians by a ~145 aa proline-rich N-terminal extension |
| `PANTHER:PTHR13038:SF19` | `AUTOPHAGY-RELATED PROTEIN 9` | `PANTHER:PTN004399520` (`Poaceae`, post-`PTN002490438` grass duplication) | 4 | 0 (`Q10A37` in tree) | Grass-specific `ATG9B` paralog (*Oryza sativa* `Q10A37`, *Zea mays*, *Brachypodium distachyon*, *Sorghum bicolor*); full 6-segment scramblase core (`4/4` intact) |
| `PANTHER:PTHR13038:SF18` | `AUTOPHAGY-RELATED PROTEIN 9` | `PANTHER:PTN004399568` (`Papilionoideae`, post-`PTN001771607` legume duplication) | 3 | 0 (`I1N9P9` in tree) | Legume-specific `ATG9` duplication paralog (*Glycine max* `I1N9P9`, `K7KFE6`; *Medicago truncatula* `A0A072UDM3`); full 6-segment scramblase core (`3/3` intact) |

---

## 3. Cryo-EM 6-Segment Membrane Topology vs Legacy 6-TM Hydropathy Predictions

Early hydropathy-based topology models (and legacy UniProt `FT TRANSMEM` / MOD prose annotations) predicted six full-span transmembrane helices. High-resolution cryo-EM structures of human `ATG9A` (`PMID:32610138`, `PMID:33106659`) and *S. pombe* / *Arabidopsis* `Atg9` (`PMID:33106658`) established that each protomer of the obligate **homotrimer** instead comprises **four full-span transmembrane alpha-helices (`TM1`–`TM4`) plus two membrane-reentrant (wedged) hairpins (`Reentrant_H1`, `Reentrant_H2`)** whose conserved prolines kink each hairpin within the cytosolic leaflet so both the N-terminus and C-terminus remain cytosolic:

| Segment | Human `ATG9A` (`Q7Z3C6`, `SV=3`) Coordinates & Sequence | Structural Role in Homotrimeric Scramblase |
|---|---|---|
| `TM1` | `62-MLIGEIFELMQFLFVVAFTTFLV-84` (`23 aa`) | Peripheral transmembrane helix 1 (`N-cytosolic -> luminal`) |
| `TM2` | `129-NGSLITILVIAGVFWIHRLIKFIYNI-154` (`26 aa`) | Peripheral transmembrane helix 2 (`luminal -> cytosolic`) |
| `Reentrant_H1` | `291-LWIGIANFLLCPLILIWQILYAFFSYAEVLKREPGALG-328` (`38 aa`) | Membrane-wedged hairpin 1 kinked at `Pro302` (`291..318`) + lateral-pore amphipathic helix (`320-LKREPGALG-328`) lining the cytosolic-leaflet lateral lipid portal |
| `TM3` | `372-LLTLLAKNGAFFAGSILAVLIALTIY-397` (`26 aa`) | Central trimer-interface helix (`cytosolic -> luminal`) capped at the luminal mouth by acidic patch `398-DED-400` (`Asp398`/`Glu399`/`Asp400`) |
| `TM4` | `407-VLTTVTLLGVTVTVCRSF-424` (`18 aa`) | Central/lateral pore-lining transmembrane helix (`luminal -> cytosolic`) forming the transbilayer lipid groove (`Thr412`, `Gly415`, `Thr419`, `Arg422`) and domain-swapped trimer lock |
| `Reentrant_H2` | `471-YKAVFILEELLSPIVTPLILIF-492` (`22 aa`) | Second membrane-wedged hairpin kinked at `Pro483`/`Pro487` flanking the lateral lipid groove |
| `Cterm_VGDTC` | `515-VGDTC-519` (`5 aa`; `Gly516` in `514-GVGDT-518`) | Conserved C-terminal cytosolic platform turn immediately downstream of `Reentrant_H2`; `Gly516` (yeast `Gly767` in `766-LGYVC-770`) is essential for ER-to-Golgi/vesicle export |

### Completeness Across the PANTHER 19.0 Tree and Swiss-Prot Entries

- **PANTHER 19.0 tree (`144` leaves)**: **`138/144` (`95.8%`)** retain `>=50%` aligned residue coverage across all six membrane segments (`TM1`–`TM4`, `Reentrant_H1`, `Reentrant_H2`), and **`144/144` (`100%`)** retain `18/18` aligned columns of pore-forming `TM4`. Only `6/144` leaves exhibit partial gene-model deletions (`A0A8I3Q0F1` `CANLF` `10/23` `TM1`; `E3L9N0` `PUCGT` `0/22` `Reentrant_H2`; `Q5B6U6` `EMENI` `5/38` `Reentrant_H1`; `H3H8T9` `PHYRM` `347 aa` fragment `0/23` `TM1` and `0/25` `TM2`; `A0A078FCQ8` `BRANA` `4/26` `TM3`; `H9GDM9` `ANOCA` `0/23` `TM1`).
- **Swiss-Prot `PTHR13038-entries.csv` (`42` entries)**: **`40/42` (`95.2%`)** retain `>=50%` coverage across all six segments, and **`42/42` (`100%`)** retain full `18/18` `TM4` coverage (the two partial exceptions are `Q5B6U6` `EMENI` with `5/38` `Reentrant_H1` and non-tree *Fusarium graminearum* `I1S9X9` with `10/23` `TM1`).

---

## 4. Conservation of Lipid-Translocation Groove, Platform & Trafficking Motifs

Across the `144` PANTHER 19.0 leaves, key functional positions anchored on human `ATG9A` (`UniProtKB:Q7Z3C6`, `SV=3`) show the following evolutionary profiles:

1. **Central/Lateral Pore Junction `Arg422` (`TM4`, `420-VCRSF-424`)**: Basic in **`136/144` (`94.4%`)** leaves (`Arg`: `131`, `Lys`: `5`; `His`: `1`), sitting at the cytosolic junction between the vertical central pore and lateral branch (`PMID:33106659`, `PMID:32610138`).
2. **Steric-Clearance Groove `Gly415` (`TM4`, `413-LLGVT-417`)**: Small side chain (`Gly` or `Ala`) in **`134/144` (`93.1%`)** leaves (`Gly`: `130`, `Ala`: `4`, `Thr`: `7`, `Ser`: `1`), creating the narrow polar/steric saddle along `TM4` where phospholipid headgroups traverse between leaflets (`M4` mutant `T412W/L413F/G415W/T419W` in `PMID:33106659` reduces dithionite-assayed scrambling and blocks autophagic flux).
3. **Luminal Pore-Mouth Acidic Patch `Asp398`/`Glu399` (`TM3`–`TM4` loop, `396-IYDED-400`)**: Acidic (`Asp`/`Glu`) at `pos 398` in **`123/144` (`85.4%`)** leaves (`Asp`: `80`, `Glu`: `43`) and at `pos 399` in **`124/144` (`86.1%`)** leaves (`Glu`: `122`, `Asp`: `2`; `Asp-Pro-Glu` `D643-P644-E645` in *S. cerevisiae* `Q12142` and `D523-P524-E525` in *S. pombe* `O74312`), forming an electronegative funnel at the luminal mouth of the central pore.
4. **C-Terminal Cytosolic Platform `Gly516` (`514-GVGDT-518` / `515-VGDTC-519`)**: Invariant `Gly` in **`142/144` (`98.6%`)** leaves (absent only in `2` C-terminally truncated models); corresponds to *S. cerevisiae* `Gly767` (`766-LGYVC-770`), whose mutation traps Atg9 in the ER and abolishes Atg9 vesicle biogenesis.
5. **Vertebrate AP-4 Sorting Motif `YXX[LIVM]E` (`8-YQRLE-12` in `Q7Z3C6`)**: Absent (`0/105`) across all non-vertebrate `SF10`, `SF18`, and `SF19` leaves, where TGN export instead utilizes fungal `Atg23`–`Atg27` or invertebrate/plant clathrin-adaptor sorting signals. Present in **`19/20` (`95.0%`)** `SF13` (`ATG9A`) leaves as invariant `YQRLE` (`8-YQRLE-12` in human `Q7Z3C6`, mouse `Q68FE2`, rat `Q5FWU3`, bovine `Q3T904`, zebrafish `A2RV24`, and *Xenopus* `A0A6I8SDC7`; missing only in N-terminally truncated horse `F6UM46` `778 aa`) and in **`17/19` (`89.5%`)** `SF14` (`ATG9B`) leaves (`10-YQRLE-14` in *Xenopus* `F6VMF8`, `10-YQRIE-14` in spotted gar `W5MSE4`, `6-YHRVE-10` in chicken `A0A1D5PVN2`, and `151-YERLE-155` in human `Q674R7` / `150-YERLE-154` in mouse `Q6EBV9`), demonstrating that `YXX[LIVM]E`-mediated AP-4 recognition arose in the jawed-vertebrate ancestor prior to the `ATG9A`/`ATG9B` duplication (`PTN000315586`) and was retained by both vertebrate paralogs (`PMID:29180427`).

### Exact 1-Based Residue Coordinates Across 12 Clade & Subfamily Representatives

| Accession | Gene / Species | Subfamily | SV | Length | AP-4 Motif | Luminal Acidic Patch (`D398/E399/D400` eq.) | `TM4` Window (`407..424` eq.) | `T412` eq. | `G415` eq. | `T419` eq. | `R422` eq. | `G516` eq. |
|---|---|---|---:|---:|---|---|---|---|---|---|---|---|
| `Q7Z3C6` | `ATG9A` (*H. sapiens*) | `SF13` | 3 | 839 | `8-YQRLE-12` (`Y8`) | `D398`/`E399`/`D400` (`396-IYDED-400`) | `407-VLTTVTLLGVTVTVCRSF-424` | `T412` | `G415` | `T419` | `R422` | `G516` (`514-GVGDT-518`) |
| `Q68FE2` | `Atg9a` (*M. musculus*) | `SF13` | 2 | 839 | `8-YQRLE-12` (`Y8`) | `D398`/`E399`/`D400` (`396-IYDED-400`) | `407-VLTTVTLLGVTVTVCRSF-424` | `T412` | `G415` | `T419` | `R422` | `G516` (`514-GVGDT-518`) |
| `Q674R7` | `ATG9B` (*H. sapiens*) | `SF14` | 1 | 924 | `151-YERLE-155` (`Y151`) | `D549`/`E550`/`D551` (`547-VYDED-551`) | `558-VLTAMTALGVTATVARSF-575` | `T563` | `G566` | `T570` | `R573` | `G667` (`665-GVGDI-669`) |
| `Q6EBV9` | `Atg9b` (*M. musculus*) | `SF14` | 2 | 922 | `150-YERLE-154` (`Y150`) | `D548`/`E549`/`D550` (`546-IYDED-550`) | `557-VLTTMTALGVTATVARSF-574` | `T562` | `G565` | `T569` | `R572` | `G667` (`665-GVGDI-669`) |
| `A0A0B4KF86` | `Atg9` (*D. melanogaster*) | `SF10` | 1 | 852 | `-` | `E443`/`E444`/`H445` (`441-IYEEH-445`) | `452-LLAILAGLGAIGVVCRTL-469` | `A457` | `G460` | `V464` | `R467` | `G561` (`559-GVGNV-563`) |
| `Q9TXN6` | `atg-9` (*C. elegans*) | `SF10` | 2 | 921 | `-` | `D459`/`E460`/`D461` (`457-AWDED-461`) | `468-VITVLTICGIVVLVCRGM-485` | `T473` | `G476` | `L480` | `R483` | `G577` (`575-GLGDV-579`) |
| `Q12142` | `ATG9` (*S. cerevisiae*) | `SF10` | 1 | 997 | `-` | `D643`/`P644`/`E645` (`641-VFDPE-645`) | `658-VIFYITILGAIWSVSRNT-675` | `T663` | `G666` | `S670` | `R673` | `G767` (`765-GLGYV-769`) |
| `O74312` | `atg9` (*S. pombe*) | `SF10` | 1 | 702 | `-` | `D523`/`P524`/`E525` (`521-VFDPE-525`) | `538-VLFYLGLFGSLIAVSRSI-555` | `G543` | `G546` | `A550` | `R553` | `G647` (`645-GVGYV-649`) |
| `Q54NA3` | `atg9` (*D. discoideum*) | `SF10` | 1 | 699 | `-` | `S408`/`D409`/`H410` (`406-IVSDH-410`) | `422-PIWYIGILGTIVAITRSL-439` | `G427` | `G430` | `A434` | `R437` | `G531` (`529-GVGPI-533`) |
| `Q8RUS5` | `ATG9` (*A. thaliana*) | `SF10` | 1 | 866 | `-` | `E428`/`E429`/`S430` (`426-FLEES-430`) | `441-LFWYAAVFGTITAISRAA-458` | `A446` | `G449` | `A453` | `R456` | `G550` (`548-GVGHV-552`) |
| `I1N9P9` | `ATG9` (*G. max*) | `SF18` | 2 | 869 | `-` | `E426`/`E427`/`S428` (`424-FLEES-428`) | `439-LFWYAAVFGTITAISRAA-456` | `A444` | `G447` | `A451` | `R454` | `G548` (`546-GVGHV-550`) |
| `Q10A37` | `ATG9B` (*O. sativa*) | `SF19` | 1 | 927 | `-` | `G426`/`E427`/`S428` (`424-FLGES-428`) | `439-LLWYTIVFGTIATVSRNV-456` | `I444` | `G447` | `T451` | `R454` | `G548` (`546-GVGDV-550`) |

---

## 5. Alternative Splice Isoforms & Accession Cross-Mapping

1. **Human `ATG9A` (`UniProtKB:Q7Z3C6`, `SV=3`, canonical `Q7Z3C6-1` = `839 aa`)**:
   - `Q7Z3C6-2` (`778 aa`, missing `1..61`): Retains all six membrane segments (`TM1` begins at `Met62`), `TM4` (`Arg422`), and `Gly516`, so its homotrimeric scramblase core is intact, **but it lacks the cytosolic N-terminal `8-YQRLE-12` AP-4 sorting signal**, altering TGN export efficiency.
   - `Q7Z3C6-3` (`528 aa`, replacing `455..528` and missing `529..839`): Lacks `Reentrant_H2` (`471..492`), the `515-VGDTC-519` (`Gly516`) motif, and the entire C-terminal cytosolic trimerization/ATG2A-interaction platform; predicted scramblase-incompetent or trafficking-defective.
2. **Mouse `Atg9a` (`UniProtKB:Q68FE2`, `SV=2`, canonical `Q68FE2-1` = `839 aa`)**:
   - `Q68FE2-2` (`551 aa`, replacing `455..551` and missing `552..839`): Orthologous C-terminally truncated splice variant to human `Q7Z3C6-3`, likewise lacking `Reentrant_H2` (`471..492`), `Gly516`, and the C-terminal cytosolic platform.
3. **Human `ATG9B` (`UniProtKB:Q674R7`, `SV=1`, canonical `Q674R7-1` = `924 aa`)**:
   - `Q674R7-2` (`410 aa`, missing `1..514` and substituting `515..572`) and `Q674R7-3` (`340 aa`, substituting `322..340` and missing `341..924`): Both lack multiple core transmembrane/reentrant segments (`TM1`–`TM3` and `Reentrant_H1` in `Q674R7-2`; `Reentrant_H1`, `TM3`, `TM4`, and `Reentrant_H2` in `Q674R7-3`) and cannot assemble a functional homotrimeric scramblase pore.
4. ***Drosophila melanogaster* `Atg9` (`FBgn0034110`) Accession Mapping**:
   - Both QuickGO (`fetch-gene DROME Atg9`) and PANTHER 19.0 (`PTN002294340`, `DROME|FlyBase=FBgn0034110|UniProtKB=A0A0B4KF86`) index the full-length `852 aa` reference-proteome entry `UniProtKB:A0A0B4KF86` (`SV=1`, TrEMBL `Atg9-PA`). An older `845 aa` TrEMBL entry `Q7K4Q0` exists for `CG3615`/`Atg9` outside `PTHR13038-entries.csv`; all residue coordinates in this survey and in `DROME/Atg9` are anchored transparently to `UniProtKB:A0A0B4KF86` (`SV=1`, `852 aa`).

---

## 6. Implications for PAINT Node `PANTHER:PTN000315580` (`Eukaryota`)

- **Core catalytic and macroautophagic membrane-delivery terms are conserved family-wide (`SOUND` at `PTN000315580`)**: Because `138/144` (`95.8%`) tree leaves and `40/42` Swiss-Prot members across `SF10`, `SF13`, `SF14`, `SF18`, and `SF19` preserve the complete 4-TM + 2-reentrant homotrimeric scramblase fold and conserved `TM4` lipid-translocation groove (`Gly415`, `Arg422`) and `Gly516` platform turn—and experimental cryo-EM/scramblase and autophagosome-biogenesis assays span human `ATG9A` (`PMID:33106659`, `PMID:32610138`), human/mouse `ATG9B` (`PMID:28740555`), *Drosophila* `Atg9` (`PMID:29144896`), *C. elegans* `atg-9` (`PMID:40202485`), *S. cerevisiae* `ATG9` (`PMID:10662773`, `PMID:33106658`), *S. pombe* `atg9` (`PMID:33106658`), and *Arabidopsis* `ATG9` (`PMID:33106658`, `PMID:24805779`, `PMID:31276439`)—root propagation of `GO:0017128` (`phospholipid scramblase activity`), `GO:0000407` (`phagophore assembly site`), `GO:0005776` (`autophagosome`), `GO:0034497` (`protein localization to phagophore assembly site`), `GO:0000423` (`mitophagy`), and `GO:0061709` (`reticulophagy`) at `PTN000315580` is `SOUND`.
- **`GO:0034727` (`piecemeal microautophagy of the nucleus`) is over-propagated at `PTN000315580` (`TOO_DEEP` -> `MOVE_IBD` to `PANTHER:PTN000315655`, `Saccharomycetaceae`)**: Piecemeal microautophagy of the nucleus occurs at the yeast nucleus-vacuole junction (`NVJ`, mediated by `Nvj1`–`Vac8`) and is seeded solely by *S. cerevisiae* `SGD:S000002308` (`Q12142`, `PMID:18701704`). Moving the IBD from `PTN000315580` (`Eukaryota`) to `PANTHER:PTN000315655` (`NCBITaxon:4893`, `Saccharomycetaceae`) restricts propagation to the budding-yeast NVJ clade and eliminates false-positive IBA propagation to metazoan (`SF10`, `SF13`, `SF14`) and plant (`SF10`, `SF18`, `SF19`) orthologs.
