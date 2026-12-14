# `PANTHER:PTHR13430` (`ATG13` / HORMA-Domain Autophagy-Initiating Adaptor Family) Non-Circular Bioinformatics Survey

## 1. Scope, Inputs, and Strict Non-Circularity

`survey_pthr13430.py` surveyed **186** `PTHR13430` proteins across three overlapping sets with **zero Gene Ontology (`DR   GO;`, QuickGO/GOA, or PAINT IBD/IBA) inputs**:

1. **All 161 leaves** (across **90 species**) of the PANTHER 19.0 phylogenetic tree (`PANTHER19.0.sqlite`, 739-column family MSA), reconciled 1-by-1 against current UniProt sequence versions (`member_architectures.tsv`, `source_set = panther19_tree`).
2. **All 35 Swiss-Prot entries** in `interpro/panther/PTHR13430/PTHR13430-entries.csv` (`18` present on the PANTHER 19.0 reference-proteome tree plus `17` reviewed non-reference-proteome entries).
3. **All 31 repo-indexed entries** in `interpro/panther/panther-members.tsv` (`23` on the PANTHER 19.0 tree plus `8` secondary/trembl accessions of human `O75143` and *S. pombe* `O36019`).

All domain calls, MSA residue coordinates, disorder fractions, and splice isoform comparisons derive exclusively from protein sequences, PANTHER 19.0 MSA column projections, InterPro/Pfam/Gene3D/PROSITE/SMART signatures (`PF10033`, `IPR018731`, `IPR036570`, `IPR040182`, `G3DSA:3.30.900.10`), MobiDB-lite disorder regions, UniProt `VAR_SEQ` coordinates, and solved macromolecular structures (`PDB:4J2G`, `PDB:5C50`, `PDB:3WAN`, `PDB:6HYN`, `PDB:4P1N`, `PDB:8DO8`, `PDB:8SOI`).

## 2. Family-Wide Absence of Catalytic Kinase Domains

Across all **186** surveyed proteins (`161` PANTHER 19.0 leaves + `25` non-tree entries):

- **Protein kinase signatures** (`PF00069`, `PF07714`, `IPR000719`, `IPR011009`, `PS50011`, `SM00220`): **0 / 186** (`0.0%`).
- **Phosphoinositide 3-kinase / PIKK catalytic or accessory signatures** (`PF00454`, `PF00613`, `IPR000403`, `PS50290`): **0 / 186** (`0.0%`).
- **`ATG13` N-terminal HORMA domain signatures** (`PF10033` / `IPR018731` / `G3DSA:3.30.900.10`): **175 / 177** live UniProt entries (`98.9%`, with only two N-terminally truncated *Brassica campestris* predictions `M4DN86` and without-N-half `M4E0Q6` missing the full N-terminal segment; all `9` UniProt-deleted PANTHER 19.0 leaves also retain the full HORMA MSA block across >=166 of 190 anchor columns).

Every canonical `PTHR13430` member is therefore a **non-catalytic bipartite adaptor/regulator** composed of a folded N-terminal HORMA (`HOP1`/`REV7`/`MAD2`) domain (`1..191` in human `UniProtKB:O75143`, `PDB:5C50`) followed by a long C-terminal intrinsically disordered region (`IDR`, `192..517` in `O75143`; family-wide tail length median ~395 aa, reaching >700 aa in filamentous and basidiomycete fungi) carrying short linear motifs (`SLiMs`) that scaffold the `Atg1`/`ULK1` initiation complex.

## 3. Subfamily Census and Tree Topology (`PANTHER 19.0`)

The PANTHER 19.0 tree splits at root `AN0` (`LUCA`) between a **2-leaf *Selaginella moellendorffii* outgroup (`AN310` / `PTHR13430:SF17`)** and the **159-leaf core crown-eukaryotic clade `AN1` (`PANTHER:PTN001268151`, `Eukaryota`)**:

| Subfamily | Official PANTHER Label | Tree Leaves (Species) | Length Range (Median aa) | Taxonomic Span & Structural Architecture |
|---|---|---|---|---|
| `PTHR13430:SF4` | `AUTOPHAGY-RELATED PROTEIN 13` | `101` (`86` spp.) + `25` non-tree | `317–1514` (`585`) | Pan-eukaryotic core `ATG13` (`Opisthokonta`, `Amoebozoa`, `SAR`/oomycetes, `Chlorophyta`, basal streptophytes, eudicot `ATG13A` clade including `ARATH` `ATG13A` `Q9SCK0`). Canonical N-terminal HORMA + C-terminal IDR (`75` canonical `ATG101`-heterodimerizing + `4` tree / `10` non-tree Saccharomycotina `ATG101`-independent + `14` `alphaC`-variant `S127->A/G/T` + `5` UniProt-deleted canonical + `1` partial `M4DN86` + `2` plant gene-model fusions `B9I2B5`, `A0A2C9WIR5`). |
| `PTHR13430:SF15` | `AUTOPHAGY-RELATED PROTEIN 13B` | `43` (`28` spp.) | `373–708` (`614`) | Mesangiosperm / angiosperm `ATG13B` paralog clade (`AN225` / `PTN002374351`, including *Arabidopsis thaliana* `ATG13B` `F4J8V5`, monocots, and eudicots). Retains canonical `ATG101`-heterodimerizing HORMA + C-terminal IDR (`37` live canonical + `4` UniProt-deleted canonical + `1` C-truncated `A0A251VMR4` + `1` N-truncated `M4E0Q6`). |
| `PTHR13430:SF18` | `AUTOPHAGY-RELATED PROTEIN 13A-LIKE` | `5` (`4` spp.) | `604–608` (`607`) | Solanaceae (`Nicotiana tabacum`, `Capsicum annuum`, `Solanum lycopersicum`, `Solanum tuberosum`) duplicate branch (`AN180` / `PTN004224937`) nested inside eudicot `ATG13A` (`SF4`). Full-length HORMA + IDR (`S127` in *Nicotiana*/*Capsicum*; `S127->A143` in *Solanum* `M0ZIN6`/`A0A3Q7FPR9` while retaining `W52`, `Y134`, `R149`). |
| `PTHR13430:SF19` | `OS02G0644500 PROTEIN` | `10` (`7` spp.) | `533–544` (`537`) | Poaceae / grass duplicate branch (`AN147` / `PTN002700626`: *Oryza sativa* `Q6Z8F2`, *Zea mays*, *Sorghum bicolor*, *Setaria italica*, *Hordeum vulgare*, *Brachypodium distachyon*) sister to grass `SF4` (`AN137`). 10/10 retain full canonical `ATG101`-heterodimerizing HORMA (`W`/`Y` groove + `S`/`R` `alphaC`) + IDR. |
| `PTHR13430:SF17` | `AUTOPHAGY-RELATED PROTEIN 13 N-TERMINAL DOMAIN-CONTAINING PROTEIN` | `2` (`1` sp.) | `416–431` (`431`) | Basal lycophyte *Selaginella moellendorffii* allelic/paralog pair (`D8QUB9`, `D8QUV7`) outside `PTN001268151` (`Selaginella` simultaneously retains canonical `SF4` `ATG13` `D8QUN8`/`D8R223`). Diverged HORMA lacking the `ATG9` groove (`W50->S51`, `Y118->M172`/`M174`) and with truncated/unaligned C-terminal tails (`only 10/58` MIM columns aligned). |

### Sequence Reconciliation and Gene-Model Anomalies

- **146 / 161** PANTHER 19.0 leaves match current UniProt sequences 100% identically; **6** have updated UniProt sequence versions (`A0A286Y0V2`, `A0A3Q7FPR9`, `A0A1S3X7W9`, `A0A2C9WBD3`, `B9I2B5`, `A0A2C9WIR5`); **9** TrEMBL proteomes (`FELCA` `A0A2I2U5Y7`, `IXOSC` `B7PJK6`, `TOBAC` `A0A1S4BUR9`, `EUCGR` `A0A059DDE9` and `A0A059B9A7`, `RICCO` `B9RPJ4`, `GOSHI` `A0A1U8PKY9` and `A0A1U8LZ62`, `MANES` `A0A2C9UQA0`) were retired in UniProt and analyzed directly from `PANTHER19.0.sqlite`.
- **2 TrEMBL plant readthrough gene-model fusions** occur in `SF4`: *Populus trichocarpa* `B9I2B5` (`619 aa` canonical `ATG13` in PANTHER 19.0 updated to `939 aa` in UniProt `SV=3` by C-terminal readthrough into `PF00560`/`PF08263`/`PF12799`/`PF13516`/`PF13855` leucine-rich repeats) and *Manihot esculenta* `A0A2C9WIR5` (`623 aa`, `PF02365` `NOZZLE`-domain annotation overlapping the C-terminal tail). Neither represents a conserved multi-species architecture.
- **3 fragmented TrEMBL plant predictions**: N-truncated *Brassica campestris* `M4DN86` (`SF4`, `317 aa`) and `M4E0Q6` (`SF15`, `434 aa`), and C-truncated *Helianthus annuus* `A0A251VMR4` (`SF15`, `373 aa`, HORMA-only lacking the C-terminal `MIM` tail).

## 4. Conserved HORMA Interfaces vs. Saccharomycotina Loss of `ATG101`

Projecting solved structural interfaces onto the 739-column `PTHR13430` MSA anchored on human `UniProtKB:O75143` (`SV=1`, `517 aa`) resolves two functionally distinct HORMA surfaces:

### A. `ATG101`-Heterodimerization `alphaC`–`beta4-beta5` Interface (`PDB:5C50`, Qi et al. 2015)

In human `O75143`, `Ser127`, `Ile131`, `Arg133`, and `Val134` (`125-LKSLLAITRVTP-136`; MSA columns `168`, `172`, `174`, `175`) pack directly against `ATG101` to form the obligate closed-`ATG13` / open-`ATG101` HORMA heterodimer (`S127H/R133D` abolishes `ATG101` binding).

- **Animals, plants, filamentous Pezizomycotina, Taphrinomycotina (*S. pombe*), basidiomycetes, and Amoebozoa** co-retain `ATG101` in their genomes and conserve the `ATG101`-facing `alphaC` dyad (`Ser127` / basic `Arg133`-`Lys`-`His`):
  - Human `O75143` (`SF4`): `125-LKSLLAITRVTP-136` (`S127`, `R133`)
  - Mouse `Q91YI1` (`SF4`): `125-LKSLLAITRVTP-136` (`S127`, `R133`)
  - Zebrafish `Q7SYE0` (`SF4`): `125-LKSLLAITRVTP-136` (`S127`, `R133`)
  - *Drosophila* `Q9VHR6` (`SF4`): `140-LKSLISLTRTTP-151` (`S142`, `R148`)
  - *C. elegans* `P34379` (`SF4`): `117-LRSAIVSARMTP-128` (`S119`, `R125`)
  - *S. pombe* `O36019` (`SF4`): `178-FRSLYTYTHLMP-189` (`S180`, `H186`)
  - *A. thaliana* `ATG13A` `Q9SCK0` (`SF4`): `152-LRSLYAQTRLLP-163` (`S154`, `R160`)
  - *A. thaliana* `ATG13B` `F4J8V5` (`SF15`): `187-LRSLFVMVRLLP-198` (`S189`, `R195`)
- **Secondary loss of `ATG101` in Saccharomycotina (`PTN001268154`)**: Budding yeasts lost the `ATG101` gene and remodeled the `alphaC` surface of `Atg13` into a monomerically stable cap (`PDB:4J2G`): in *Saccharomyces cerevisiae* `Q06628` (`153-FRYLLTLIQLLP-164`) and *Eremothecium gossypii* `Q758N2`, `S127->Y155`/`Y146` and `R133->Q161`/`Q152` replace both heterodimer-interface residues, and yeast `Atg13` compensates with a unique 9-residue `beta5-beta6` `Atg14`-interacting basic loop (`Arg205`/`Lys207`/`Arg213` in `Q06628`) absent from metazoan and plant `ATG13`.

### B. Hydrophobic `ATG9` Tail-Binding Groove (`PDB:8DO8`, Ren et al. 2023)

In human `O75143`, `Trp50` (`48-SDWFNLAI-55`, MSA col `58`) and `Tyr118` (`114-SYTVYNRLS-122`, MSA col `159`), together with `alphaA` `Lys15`/`Phe16`/`Lys18`/`Phe19` (`14-DKFIKFFA-21`) and `Tyr115`, form the hydrophobic groove at the `ATG13`–`ATG101` HORMA junction that binds the C-terminal `TLP` tail of `ATG9A` (`W50D` and `Y118D` abolish `ATG9A` binding):

- **`W50` + `Y118` aromatic groove conserved across metazoans, *S. pombe*, and streptophyte `SF4`/`SF15`/`SF18`/`SF19`**:
  - Human `O75143`: `48-SDWFNLAI-55` (`W50`), `114-SYTVYNRLS-122` (`Y118`)
  - Mouse `Q91YI1`: `48-SDWFNLAI-55` (`W50`), `114-SYTVYNRLS-122` (`Y118`)
  - Zebrafish `Q7SYE0`: `48-SDWFNLAI-55` (`W50`), `114-SYTVYNRLS-122` (`Y118`)
  - *Drosophila* `Q9VHR6`: `46-GSDWFNIA-53` (`W49`), `129-AHAIYNRMG-137` (`Y133`)
  - *C. elegans* `P34379`: `44-VDWFNMRI-51` (`W46`), `106-RNELYHDMS-114` (`Y110`)
  - *S. pombe* `O36019`: `74-NNKWFNLE-81` (`W77`), `167-LAVLYKKLV-175` (`Y171`)
  - *A. thaliana* `ATG13A` `Q9SCK0`: `55-SDKWFNLV-62` (`W58`), `141-YQKVYKKSI-149` (`Y145`)
  - *A. thaliana* `ATG13B` `F4J8V5`: `68-RDKWFNLA-75` (`W71`), `176-LQVMYKKAT-184` (`Y180`)
- **Substituted in *S. cerevisiae* `Q06628` and basal *Selaginella* `SF17`**: *S. cerevisiae* `Q06628` retains `Trp48` (`45-DDTWFEDH-52`) but substitutes `Y118->Ser146` (`140-TDVNELSKQL-149`) and `alphaA` `12-LQLIDSFF-19`, binding the N-terminal cytosolic domain of yeast `Atg9` via a distinct fungal HORMA surface (`Arg44`/`Lys83`/`Lys133`/`Lys244`). Both *Selaginella* `SF17` outgroup paralogs (`D8QUB9` `48-TNKSFNLV-55` / `168-WKKAMKMLS-176`; `D8QUV7` `48-ANKSFNLV-55` / `170-WKKAMKMLS-178`) substitute both `W50->S51` and `Y118->M172`/`M174`.

## 5. C-Terminal IDR Short Linear Motifs (`LIR`, `RB1CC1`/`Atg17`, `ULK1`/`Atg1` `MIM`)

Because intrinsically disordered regions evolve by rapid insertion/deletion and local motif turnover while preserving short linear binding epitopes, primary-sequence alignment across the `IDR` (`MSA columns 191..739`) stratifies cleanly by clade:

1. **Vertebrate `FVMI`/`FVMV` `LC3`-Interacting Region (`LIR`; `PDB:3WAN`, `PDB:6HYN`)**:
   - Conserved across jawed vertebrates at MSA columns `595..598`: human `O75143` `441-HDDFVMIDFK-450` (`F444`/`I447`), mouse `Q91YI1` `440-HDDFVMIDFK-449` (`F443`/`I446`), and zebrafish `Q7SYE0` `427-NDDFVMVDFK-436` (`F430`/`V433`).
   - Absent at the homologous MSA position in ecdysozoans (`Q9VHR6`, `P34379`), fungi (`Q06628` `K610`/`K613`; `O36019`), and plants (`Q9SCK0`, `F4J8V5` `D484`).
2. **C-Terminal `Atg1`/`ULK1` Microtubule-Interacting and Transport (`MIT`)-Interacting Motif (`MIM`; `PDB:4P1N`, `PDB:8SOI`)**:
   - In human `O75143` (`493-DSLPEKLAVHEKNVREFDAFVE-514`), mouse `Q91YI1` (`492-DSLPEKLAVHEKNVREFDAFVE-513`), and zebrafish `Q7SYE0` (`479-DSLPEKLAVYEKNIDEFDAF-498`), the hydrophobic `MIM(C)` anchor residues `L495`, `L499`, `F509`, and `F512` (`MSA cols 706, 710, 719, 722`) engage the tandem `MIT` domains of `ULK1`/`ULK2` (`L495D;L499D` and `F509D;F512D` abolish `ULK1` binding in `PDB:8SOI`).
   - Fungal and plant orthologs bind the `Atg1` `MIT` domain via functionally equivalent C-terminal amphipathic `MIM` helices whose primary-sequence register shifts relative to metazoans: *S. cerevisiae* `Q06628` uses `MIM(N)`/`MIM(C)` at `460-ESQEDLMDFVKLLEE-474` and `481-KKTSGNNPPNINISDSLIRYQNLKPS-506` (`PDB:4P1N`), plus separate `Atg17`-binding (`424-SKYSSSFGNIRRH-436` and `357-EPQSWQKKVYPIS-369`) and `Vac8`-binding (`640-KFKSSISPRSIDSISSSFIKS-660`) motifs (`708-NDAVGVMHNDEDDQDDDLVFFMS-730` at the C-terminus), while *A. thaliana* `ATG13A` (`573-SDALEELRNYKQLKDLLLSKSKS-595`) and `ATG13B` (`589-ADALEELRSYKEMKNHLLLGQSTS-612`) share a plant-conserved `ALEELR...DLLL`/`HLLL` C-terminal amphipathic motif.

## 6. Human–Mouse Residue Coordinate Offset and Human `ATG13` Splice Isoforms

### A. Exact `-1` Offset Between Human `O75143` (`517 aa`) and Mouse `Q91YI1` (`516 aa`)

Human `O75143` (`SV=1`, `517 aa`) and mouse `Q91YI1` (`SV=2`, `516 aa`) align **1:1 from `Met1` through `Ala234`**, including the `AMPK` phosphorylation site **`Ser224`** (`221-PSSSPMH-227` in both `O75143` and `Q91YI1`). Immediately downstream, human `O75143` carries an 8-residue segment `234-AGEDTGVI-241` whereas mouse `Q91YI1` carries a 7-residue segment `234-AEDAGVA-240` (lacking `Gly235`), shifting all C-terminal mouse coordinates by **`-1` residue** relative to canonical human `O75143-1`:

| Functional Site | Human `O75143-1` (`517 aa`) | Human `O75143-2` (`480 aa`, `Delta265..301`) | Mouse `Q91YI1-1` (`516 aa`) | Mouse `Q91YI1-2` (`479 aa`, `Delta263..299`) |
|---|---|---|---|---|
| `AMPK` phosphosite | `Ser224` (`221-PSSSPMH-227`) | `Ser224` | `Ser224` (`221-PSSSPMH-227`) | `Ser224` |
| `mTORC1` `SP` phosphosite | **`Ser259`** (`255-SFSTSP-260`; residue `258` is `Thr258`) | **`Ser259`** | **`Ser258`** (`254-SFSTSP-259`) | **`Ser258`** |
| `ULK1` mitophagy phosphosite | **`Ser355`** (`352-VSNSSE-357`) | **`Ser318`** | **`Ser354`** (`351-VSNSSE-356`) | **`Ser317`** |
| `RB1CC1`/`FIP200`-binding peptide | `384-QVTLTSLDIPF-394` | `347..357` | `383..393` | `346..356` |
| `LC3`/`GABARAP` `LIR` core | `Phe444`–`Ile447` (`441-HDDFVMIDFK-450`) | `Phe407`–`Ile410` | `Phe443`–`Ile446` (`440-HDDFVMIDFK-449`) | `Phe406`–`Ile409` |
| `ULK1`/`ULK2` `MIM` anchor | `Leu495`/`Leu499`/`Phe509`/`Phe512` (`493-DSLPEKLAVHEKNVREFDAFVE-514`) | `Leu458`/`Leu462`/`Phe472`/`Phe475` | `Leu494`/`Leu498`/`Phe508`/`Phe511` (`492-DSLPEKLAVHEKNVREFDAFVE-513`) | `Leu457`/`Leu461`/`Phe471`/`Phe474` |

### B. Human `ATG13` (`O75143`) Alternative Splice Isoforms (`FT   VAR_SEQ`)

UniProt `O75143` documents **five** human splice isoforms with distinct domain completeness:

1. **`O75143-1` (Canonical, `517 aa`)**: Intact N-terminal HORMA (`1..191`), `AMPK`/`mTORC1`/`ULK1` phosphoregulatory IDR, `LIR` (`444..447`), and C-terminal `ULK1`/`ULK2`-binding `MIM` (`460..517`).
2. **`O75143-2` (`VSP_002431`: `Delta265..301`, `480 aa`)**: Deletes a 37-residue central IDR exon while retaining the intact HORMA domain, `LIR`, and `ULK1` `MIM` (explaining the `-37` numbering offset in papers such as `PMID:21855797` reporting `Ser318` for canonical `Ser355`).
3. **`O75143-3` (`VSP_002431` + `VSP_002432` `428..442 -> PCSWPLPCLLSPSTV` + `VSP_002433` `Delta443..517`, `405 aa`)**: Retains the HORMA domain (`ATG101` binding) but **completely lacks both the `FVMI` `LIR` (`444..447`) and the entire C-terminal `ULK1`/`ULK2`-binding `MIM` (`460..517`)**, uncoupling HORMA scaffolding from `ULK1`/`ULK2` recruitment and activation.
4. **`O75143-4` (`VSP_044503` `Delta1..79` + `VSP_044504` `Delta263..299`, `401 aa`)**: Deletes the N-terminal 79 residues of the HORMA domain (eliminating `alphaA` `14-DKFIKFFA-21` and `Trp50` of the `ATG9A`-binding groove and disrupting the HORMA beta-sheet core) while retaining the C-terminal `LIR` and `ULK1` `MIM`.
5. **`O75143-5` (`VSP_044640`: `Ser262 -> 34-aa insertion`, `550 aa`)**: Inserts 33 residues in the central IDR while preserving the complete HORMA domain, `LIR`, and C-terminal `ULK1` `MIM`.
