# PANTHER:PTHR13080 Non-Circular Sequence & Structural-Motif Survey

## 1. Scope & Non-Circularity Statement

`interpro/panther/PTHR13080/PTHR13080-bioinformatics/analyze.py` surveys all **58 unique proteins** associated with `PANTHER:PTHR13080` (*ATP SYNTHASE F CHAIN, MITOCHONDRIAL-RELATED*; InterPro `IPR019344`, Pfam `PF10206` `WRW`):
- All **56 reference-proteome leaves** in the PANTHER 19.0 phylogenetic tree (`PANTHER19.0.sqlite`), spanning 31 bilaterian species across 8 subfamilies (`SF10`, `SF11`, `SF12`, `SF13`, `SF16`, `SF17`, `SF19`, `SF20`).
- Both **additional reviewed Swiss-Prot entries** in `PTHR13080-entries.csv` outside the 56-leaf reference-proteome tree (`UniProtKB:Q5R6T5` *Pongo abelii* and `UniProtKB:Q95339` *Sus scrofa*), giving 8 reviewed Swiss-Prot entries in total (`P56134`, `P56135`, `D3ZAF6`, `Q28851`, `Q5R6T5`, `Q95339`, `Q9W141`, `Q22021`) plus focal reviewed/unreviewed zebrafish ortholog `UniProtKB:F6P873`.

To prevent circularity, `analyze.py` reads **zero** GO annotations (`*-goa.tsv`), **zero** PAINT assertions (`PTHR13080-paint.tsv`), and **zero** UniProt functional prose (`*-uniprot.txt`). Every metric in `survey.tsv` is computed strictly from native ungapped amino-acid sequences (1-based Met1-inclusive coordinates) and the PANTHER 19.0 sequence alignment and tree topology.

---

## 2. Conserved Tripartite Fo Subunit f Architecture (Anchored on Human `UniProtKB:P56134`)

Atomic cryo-EM structures of human monomeric/dimeric mitochondrial F1Fo ATP synthase (`PDB:8H9S`, `PDB:8H9V`, chain R, residues 2–94 of `UniProtKB:P56134`, sequence version 3, 94 aa) and dimeric bovine mitochondrial ATP synthase (`UniProtKB:Q28851`, 88 aa precursor / 87 aa mature after Met1 cleavage; bovine mature numbering = human `P56134` position minus 7) resolve three contiguous structural modules in subunit f:

1. **Matrix amphipathic Fo-wedge helices `fH1` and `fH2` (`P56134` residues 21–60; Pfam `PF10206` `WRW` region)**:
   - `fH1` (`21-VKLGELPSWILM-32` in `P56134`; mature `14–25` in bovine `Q28851`) lies along the matrix leaflet of the ~45° Fo peripheral-stalk membrane wedge and carries conserved `Lys22` (`K22`) and `Trp29` (`W29`; conserved as `W` in **52/56** PANTHER 19.0 tree leaves and **9/9** focal/Swiss-Prot orthologs).
   - `fH2` (`37-DFSPSGIFGAFQRGYYRYYNK-57` in `P56134`; mature `30–50` in `Q28851`) forms an aromatic-basic platform gathering around structural wedge cardiolipin `CDL3`. In bovine cryo-EM maps, the negatively charged phosphate headgroups of `CDL3` are coordinated by basic residues **`fArg-43` and `fLys-47`**, corresponding to **`Arg50` and `Lys54` in human `UniProtKB:P56134`** (`R44`/`K48` in mouse `P56135`, rat `D3ZAF6`, bovine `Q28851`, and porcine `Q95339`; `R45`/`K49` in zebrafish `F6P873`; `R63`/`K67` in *Drosophila* `Q9W141`; `R106`/`L110` in *C. elegans* `Q22021`), flanked by conserved `Tyr55` (`Y55` in `P56134`, invariant `Y` across all 9 focal/Swiss-Prot orthologs).
2. **Single tilted C-proximal transmembrane helix `fH3` (`P56134` residues 63–85)**:
   - Spans the inner mitochondrial membrane behind subunit a (`MT-ATP6`) and peripheral-stalk transmembrane helix `bH3`, sealing the back wall of the proton-inlet half-channel together with bound cardiolipins `CDL2` and `CDL3`.
   - Across canonical intact members, `fH3` exhibits a single hydrophobic 18-residue Kyte-Doolittle window (`KD18 = 1.156–1.978`; `1.706` at residues `63–80` in human `P56134`, `1.961` at `57–74` in mouse `P56135`, `1.811` at `57–74` in rat `D3ZAF6`, `1.806` at `57–74` in zebrafish `F6P873`, `1.606` at `76–93` in *Drosophila* `Q9W141`, and `1.517` at `121–138` in *C. elegans* `Q22021`).
3. **Short C-terminal intermembrane-space (IMS) hook (`P56134` residues 81–94, `SYKHLKHERLRKYH`)**:
   - Joins with the N-terminal hook of `MT-ATP8` (`A6L`) and the N-terminus of `MT-ATP6` at the thinned (~30 Å) monomer–monomer interface on the IMS face near the proton-inlet funnel.
   - Carries conserved `His87` (`H87` in `P56134` = bovine mature `fHis-80`; conserved in `P56134:H87`, `P56135:H81`, `D3ZAF6:H81`, `Q28851:H81`, `F6P873:H82`, and `Q9W141:H100`, but remodeled to `Asp145` in *C. elegans* `Q22021`, which lacks `MT-ATP8`) and a nearly invariant C-terminal aromatic-histidine cap `Tyr93`–`His94` (`-KYH` in vertebrates/arthropods; `-MYHW` at `Y151`–`H152`–`W153` in *Caenorhabditis*).

---

## 3. Subfamily Breakdown & Lineage-Specific Structural Remodeling

| Clade / Subfamily | PANTHER 19.0 Leaves | Length Range (aa) | Max 18-aa KD Range | `W29` (`W`) | `R50` (`R`/`K`) | `K54` (`R`/`K`) | `H87` (`H`) | `H94` (`H`) | Architectural Summary |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| `PTHR13080:SF16` (Tetrapod `ATP5MF` + mammalian retrocopies + 1 non-member contaminant) | 30 | 72–650 | 0.717–1.961 | 27/30 | 16/30 | 28/30 | 25/30 | 24/30 | Canonical tetrapod subunit f (88–110 aa; `A0A8V0ZQN7` has an unverified 94-aa N-terminal extension), plus mammalian intronless retrocopy expansions in cattle, cat, dog, and opossum, and 1 pure C2H2-ZnF non-member (`A0A5F8GXS2`) |
| `PTHR13080:SF17` (Actinopterygian `atp5mf` + 1 zebrafish chimera) | 4 | 86–477 | 1.667–1.900 | 4/4 | 3/4 | 4/4 | 2/4 | 3/4 | Canonical teleost/holostean subunit f (`F6P873` 89 aa, `W5MBK0` 93 aa, `H2MF65` 86 aa) plus 1 zebrafish `C17orf80`–`atp5mf` fusion model (`A0A8M9PX83`, 477 aa) |
| `PTHR13080:SF20` (Protostomia + invertebrate Deuterostomia) | 11 | 88–153 | 1.156–1.978 | 11/11 | 10/11 | 9/11 | 6/11 | 10/11 | Canonical bilaterian invertebrate subunit f: arthropods (`Q9W141` 107 aa, `RAWWRWQHKY`), ambulacrarians/cephalochordates/tunicates (88–116 aa), and *Caenorhabditis* (`Q22021` 153 aa, N-terminally extended matrix/IMS remodeling) |
| `PTHR13080:SF10` (Homininae retrocopy clade 1) | 2 | 89–95 | 1.928–1.967 | 2/2 | 2/2 | 2/2 | 2/2 | 0/2 | Chimpanzee (`A0A2I3SRW2`) and gorilla (`G3RNF2`) uncharacterized hominid retrocopies |
| `PTHR13080:SF11` (Homininae retrocopy clade 2) | 2 | 80–80 | 1.744–1.767 | 2/2 | 0/2 | 0/2 | 2/2 | 2/2 | Chimpanzee (`A0A2I3SC02`) and gorilla (`A0A2I2YN71`) 80-aa hominid retrocopies (`R50->W36`, `K54->Q40`) |
| `PTHR13080:SF12` (Homininae retrocopy clade 3) | 3 | 87–91 | 1.689–1.856 | 2/3 | 2/3 | 3/3 | 3/3 | 3/3 | Chimpanzee (`A0A2I3RU35`, `A0A2I3TQ91`) and gorilla (`G3RY15`) hominid retrocopies |
| `PTHR13080:SF13` (Neopterygian paralog clade) | 2 | 98–500 | 1.472–1.750 | 2/2 | 1/2 | 2/2 | 0/2 | 2/2 | Spotted gar divergent subunit-f paralog (`W5N557`, 98 aa) and medaka `C17orf80`–subunit-f chimeric model (`A0A3B3HJE6`, 500 aa) |
| `PTHR13080:SF19` (Tetrapod `C17orf80`–subunit-f chimeric clade) | 2 | 437–497 | 1.339–1.350 | 2/2 | 0/2 | 2/2 | 0/2 | 2/2 | Chicken (`A0A8V1AD71`, 437 aa) and *Xenopus tropicalis* (`A0A803JAU2`, 497 aa) gene models fusing an N-terminal `CP[HF]C..PFKRL[KR].HLPHCK` C2H2-like domain to a C-terminal Fo-subunit-f domain |

### Focal Ortholog Coordinate Map

| Accession | Symbol | Organism | Subfamily | Length | N-tail (`<fH1`) | Max 18-aa KD (Span) | `fH1` `K22` / `W29` | `fH2` `R50` / `K54` / `Y55` | `IMS` `H87` / `Y93` / `H94` | `fH2` 10-mer |
| --- | --- | --- | --- | ---: | ---: | --- | --- | --- | --- | --- |
| `UniProtKB:P56134` | `ATP5MF` | *Homo sapiens* | `PTHR13080:SF16` | 94 | 20 aa | `1.706` (`63–80`) | `K22` / `W29` | `R50` / `K54` / `Y55` | `H87` / `Y93` / `H94` | `RGYYRYYNKY` |
| `UniProtKB:P56135` | `Atp5mf` | *Mus musculus* | `PTHR13080:SF16` | 88 | 14 aa | `1.961` (`57–74`) | `K16` / `W23` | `R44` / `K48` / `Y49` | `H81` / `Y87` / `H88` | `RGYDRYYNKY` |
| `UniProtKB:D3ZAF6` | `Atp5mf` | *Rattus norvegicus* | `PTHR13080:SF16` | 88 | 14 aa | `1.811` (`57–74`) | `K16` / `W23` | `R44` / `K48` / `Y49` | `H81` / `Y87` / `H88` | `RGYDRYYNKY` |
| `UniProtKB:Q28851` | `ATP5MF` | *Bos taurus* | `PTHR13080:SF16` | 88 | 14 aa | `1.600` (`56–73`) | `K16` / `W23` | `R44` / `K48` / `Y49` | `H81` / `Y87` / `H88` | `RGYYRYYNKY` |
| `UniProtKB:F6P873` | `atp5mf` | *Danio rerio* | `PTHR13080:SF17` | 89 | 15 aa | `1.806` (`57–74`) | `K17` / `W24` | `R45` / `K49` / `Y50` | `H82` / `Y88` / `H89` | `GGYERYYNKY` |
| `UniProtKB:Q9W141` | `ATPsynF` | *Drosophila melanogaster* | `PTHR13080:SF20` | 107 | 33 aa | `1.606` (`76–93`) | `K35` / `W42` | `R63` / `K67` / `Y68` | `H100` / `Y106` / `H107` | `RAWWRWQHKY` |
| `UniProtKB:Q22021` | `R53.4` | *Caenorhabditis elegans* | `PTHR13080:SF20` | 153 | 76 aa | `1.517` (`121–138`) | `K78` / `W85` | `R106` / `L110` / `Y111` | `D145` / `Y151` / `H152` | `RNIWRVHNLY` |

*Nematode N-terminal remodeling (`Q22021`, `A8WP46`, 153 aa)*: Both *Caenorhabditis* orthologs carry a conserved 76-residue N-terminal extension (`MAWFRPPPPHTQLRPWVPDAIFIPISRAVERVGVFFYNRVLNKTEVGLFDKRWNKNVHGPYCHWRYYGKLDTKF...`) ahead of `fH1` (`V77–M88`), while retaining `Lys78`, `Trp85`, `Arg106`, `Tyr111`, the single hydrophobic `fH3` transmembrane helix (`121–138`, `KD18 = 1.517`), and the C-terminal `-MYHW` cap (`Y151–H152–W153`).

---

## 4. Non-Functional & Domain-Contaminant Exceptions Identified in `PTHR13080`

Pure sequence inspection of all 56 PANTHER 19.0 leaves identifies two clear loss-of-function / non-member exceptions inside `PTHR13080:SF16` (plus one sequence-version artifact in cattle):

1. **HMM-chimerism contaminant lacking the Fo subunit f domain entirely — `UniProtKB:A0A5F8GXS2` (*Monodelphis domestica* `C2H17orf80` / `ENSMODG00000006589.4`, `PANTHER:PTN000317607`, `PTHR13080:SF16`, 650 aa)**:
   - Four non-mammalian vertebrate entries in `PTHR13080` (`A0A8V1AD71` chicken, `A0A803JAU2` *X. tropicalis*, `A0A3B3HJE6` medaka, `A0A8M9PX83` zebrafish `si:dkey-21c1.4`; 437–500 aa) are chimeric gene models fusing an N-terminal `CP[FYH]C.{2}[KRPSTQ][FY]KRL[KR].H[LI]P[HY]CK` C2H2-like zinc-finger protein (`C17orf80` homolog) to a C-terminal Fo-subunit-f domain (`cterm55_kd18_score = 1.261–1.667`).
   - Because those four chimeras seeded N-terminal `C17orf80` columns into the `PTHR13080` profile HMM, opossum `UniProtKB:A0A5F8GXS2` (650 aa; carries `CPYCRKQFKRLKSHLPYCK` at residues 129–147) was recruited into `PTHR13080:SF16` despite possessing **zero** Fo subunit f homology: `A0A5F8GXS2` lacks a transmembrane helix (`tm_kd18_score = 0.844`, `cterm55_kd18_score = -0.417`), lacks `fH1` `Trp29` (`A336`), lacks cardiolipin-coordinating `Arg50` (`N387`), carries charged residues across the pseudo-aligned `fH3` region (`L427,K428` in `PEAEVLKLDYVR`), and lacks `His87` (`N442`) and `His94` (`-`). Meanwhile, *M. domestica* encodes canonical intact `ATP5MF` separately as `UniProtKB:F6QYI1` (`PANTHER:PTN001405843`, 93 aa, `tm_kd18_score = 1.689`).
2. **Transmembrane-disrupted canine processed retrocopy — `UniProtKB:A0A8I3N0R2` (*Canis lupus familiaris* `ENSCAFG00845009282.1`, `PANTHER:PTN000317604`, `PTHR13080:SF16`, 89 aa)**:
   - Dog carries a six-copy intronless duplication cluster under `PANTHER:PTN001405838`, led by canonical intact `ATP5MF` (`UniProtKB:A0A8I3N678`, `PTN001405839`, 88 aa, `R44`/`K48`/`H81`, `tm_kd18_score = 1.644`).
   - Paralog `UniProtKB:A0A8I3N0R2` (`PTN000317604`, 89 aa) accumulated both a `Arg50 -> Leu45` (`GYCLLYYNK`) substitution in the `CDL3`-binding wedge motif and a tandem `Leu-Phe -> Lys69-Arg70` (`AAYVKRNYCR`) di-basic substitution directly in the center of the `fH3` hydrophobic core, collapsing its maximum 18-residue Kyte-Doolittle hydropathy to `tm_kd18_score = 1.006` and triggering the `tm_dibasic` (`tm_core_rk_count = 2`, unique across all 58 surveyed proteins) degradation rule in `analyze.py`, rendering membrane insertion energetically unfavorable.
3. **Resolved PANTHER 19.0 sequence-version truncation note (`UniProtKB:A0A3Q1MCR1`, *Bos taurus* `ENSBTAG00000053636.1`, `PANTHER:PTN007602899`)**:
   - In `PANTHER19.0.sqlite` (`sequenceVersion = 1`, 72 aa), `A0A3Q1MCR1` had a 10-residue internal deletion yielding `tm_kd18_score = 0.717`; however, in current UniProtKB (`sequenceVersion = 2`, 82 aa), the updated gene model restores an intact hydrophobic transmembrane span (`GSIAGLSLVLAAYAVFSY`, `KD18 = 1.744`), so `A0A3Q1MCR1` is not flagged as a permanent loss-of-TM exception. (Conversely, bovine `UniProtKB:A0A3Q1N4G2` at `PTN007602897` has been retired/deleted upstream by Ensembl/UniProtKB.)
