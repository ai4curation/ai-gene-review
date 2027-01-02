# Non-Circular Sequence and Domain-Architecture Survey of `PANTHER:PTHR46105`

## 1. Scope and Non-Circular Methodology

`interpro/panther/PTHR46105/PTHR46105-bioinformatics/analyze.py` performs a purely sequence-, alignment-, and phylogeny-based analysis of **`PANTHER:PTHR46105`** (*official `panther.obo` name: `AGAP004733-PA`*; InterPro family title: *Zinc finger and BTB domain-containing*) directly from the release-pinned SQLite bundle `.cache/panther_release/PANTHER19.0.sqlite` (`303` reference-tree leaves across `25` species and `26` subfamilies, `508` match columns). To cross-verify exact residue coordinates and sequence versions for curated reference proteins, the script reads only the raw `SQ` sequence blocks and `DT ... sequence version` lines of committed `genes/*/*/*-uniprot.txt` records (`BACH1` `O14867` sv=2, `BACH2` `Q9BYV9` sv=1, mouse `Bach2` `P97303` sv=3, `NACC1` `Q96RE7` sv=1, `NACC2` `Q96BF6` sv=1, `ZBTB7A` `O95365` sv=1, and `ZBTB7B` `O15156` sv=2). Zero GOA, PAINT, Ensembl, InterPro2GO, or UniProt functional/feature annotations are read as inputs. Per-leaf quantitative outputs are written to `member_motifs.tsv`.

All seven curated UniProtKB flatfile sequences match their `PANTHER19.0.sqlite` full-length sequences at `100.0%` amino-acid identity (`O14867` `736 aa` sv=2, `Q9BYV9` `841 aa` sv=1, `P97303` `839 aa` sv=3, `Q96RE7` `527 aa` sv=1, `Q96BF6` `587 aa` sv=1, `O95365` `584 aa` sv=1, `O15156` `539 aa` sv=2).

---

## 2. Family-Wide Conservation of the N-Terminal BTB/POZ Domain

Across all `303` reference-tree leaves (`25` bilaterian/chordate species, rooted at speciation node `PANTHER:PTN002918884` in `Bilateria`), `PANTHER:PTHR46105` members share a homologous N-terminal **BTB/POZ ( Bric-a-brac, Tramtrack, Broad-complex / Poxvirus and Zinc finger ) homodimerization and corepressor-recruitment domain** (~residues `15–130`). Anchoring `embed_row` alignment columns on human `BACH1` (`UniProtKB:O14867`, sv=2) across an 8-position structural panel (`Asn25`, `Asp35`, `His48`, `Arg49`, `Leu52`, `Tyr58`, `Phe59`, `Tyr92`) demonstrates near-universal conservation across all three C-terminal effector classes:

- **Full 8-position N-terminal alignment coverage**: `296/303` leaves (`97.7%`) have zero gaps across all 8 tracked BTB columns, and `298/303` leaves (`98.3%`) conserve `>=6/8` tracked BTB core/pocket residues (the remaining `3–4` gapped leaves are N-terminally incomplete unreviewed gene models).
- **Conserved BTB charged-pocket triad (`Asp35` / `His48` / `Arg49` on `BACH1` `O14867`)**:
  - **`Asp35`-equivalent (`beta1` `CDV[TSL]` aspartate)**: conserved as `Asp` (`D`) in `298/299` aligned leaves (`99.7%`; gapped in `4` N-terminally truncated models), mapping to `Asp35` in `BACH1` (`O14867`), `Asp38` in human `BACH2` (`Q9BYV9`) and mouse `Bach2` (`P97303`), `Asp31` in `NACC1` (`Q96RE7`) and `NACC2` (`Q96BF6`), and `Asp35` in `ZBTB7A` (`O95365`), `ZBTB7B` (`O15156`), and `ZBTB7C` (`A1YPR0`).
  - **`His48`-equivalent (`alpha1` `[AT]HR[AS]VLAA` pocket histidine)**: strictly invariant as `His` (`H`) in `300/300` aligned leaves (`100.0%`; gapped in `3` N-terminally truncated models), mapping to `His48` in `BACH1`/`ZBTB7A`/`ZBTB7B`, `His51` in `BACH2`/`Bach2`, and `His44` in `NACC1`/`NACC2`.
  - **`Arg49`-equivalent (`alpha1` basic pocket residue)**: conserved as a basic residue (`Arg` or `Lys`) in `290/300` aligned leaves (`96.7%`: `214 Arg` + `76 Lys`), mapping to `Arg49` in `BACH1`/`ZBTB7A`/`ZBTB7B`, `Arg52` in `BACH2`/`Bach2`, `Arg45` in `NACC1`/`NACC2`, `Lys63` in `ZBTB9` (`Q96C00`), and `Lys48` in `ZBTB43` (`O43298`).

---

## 3. Three Mutually Exclusive C-Terminal DNA-Binding and Ligand-Sensing Architectures

Downstream of the shared N-terminal BTB/POZ domain, `PANTHER:PTHR46105` bifurcates into **three non-overlapping C-terminal effector architectures** across its `26` subfamilies (`303` leaves):

| Architectural Class | Subfamilies (`n` leaves) | Ancestral Clade Node(s) | CNC-bZIP (`[NR]..AA..[CS]R[KR]`) | Non-ZF C-Terminal `CP` Motifs (`>=2`) | BEN Core (`IPR018379` Helix-Turn-Helix) | `C2H2`/`C2HC` ZnFs (`>=1` Relaxed) |
|---|---|---|---|---|---|---|
| **Class I: CNC-bZIP + `CP` Heme Sensor** | `SF1`, `SF8`, `SF23` (`44` leaves) | `PANTHER:PTN002918886` (`Euteleostomi`, `44` leaves) | `44/44` (`100.0%`) | `42/44` (`95.5%`; `>=3` in `41/44`) | `0/44` (`0.0%`) | `0/44` (`0.0%`) |
| **Class II: BEN Alpha-Helical Domain** | `SF2` (`23`), `SF3` (`21`) (`44` leaves) | `PANTHER:PTN002918899` (`SF2`), `PANTHER:PTN002918906` (`SF3`) | `0/44` (`0.0%`) | `0/44` (`0.0%`) | `44/44` (`100.0%`) | `0/44` (`0.0%`) |
| **Class III: `C2H2`/`C2HC` Zinc-Finger Array** | `21` `ZBTB` subfamilies (`215` leaves) | Multiple (`SF4`–`SF7`, `SF12`–`SF15`, `SF19`–`SF22`, `SF24`–`SF32`) | `0/215` (`0.0%`) | `3/215` (`1.4%`) | `0/215` (`0.0%`) | `204/215` (`94.9%`) |

### 3.1 Class I: CNC-bZIP + Disordered `CP` Heme-Sensor Clade (`SF1`, `SF8`, `SF23` — `44` leaves)

All `44` leaves descending from bony-vertebrate speciation node `PANTHER:PTN002918886` (`SF1` `BACH1`, `18` tetrapod leaves; `SF8` `BACH2`, `23` euteleostome leaves; `SF23` `bach1b`, `3` neopterygian leaves) lack both `C2H2`/`C2HC` zinc fingers (`0/44`) and `BEN` domains (`0/44`), and instead carry:

1. **Invariant C-terminal CNC-bZIP basic DNA-contact and small-Maf heterodimerization domain (`44/44`, `100.0%`)**: In human `BACH1` (`O14867`, sv=2), the conserved basic motif `NRIAAQRCRKRK` spans residues `567–578` (`Asn567`, `Ala570`, `Ala571`, `Cys574`, `Arg575`); in human `BACH2` (`Q9BYV9`, sv=1) it spans `656–667` (`NRIAAQRCRKRK`); and in mouse `Bach2` (`P97303`, sv=3) it spans `655–666` (`NRIAAQRCRKRK`), immediately followed by the heptad leucine-zipper coiled coil that pairs with small Maf proteins (`MAFK`, `MAFG`, `MAFF`).
2. **Clustered disordered cysteine-proline (`CP`) heme-regulatory motifs (`42/44` leaves with `>=2` non-BTB/non-ZF `CP` motifs)**:
   - `SF1` (`BACH1`, `18` tetrapod leaves): `18/18` leaves retain `6–8` C-terminal/IDR `CP` dipeptides (`7` in human `BACH1` `O14867` at `Cys140-Pro141`, `Cys224-Pro225`, `Cys299-Pro300`, `Cys435-Pro436`, `Cys461-Pro462`, `Cys492-Pro493`, and `Cys646-Pro647`).
   - `SF23` (`bach1b`, `3` teleost/holostean leaves): `3/3` leaves retain `2–6` `CP` motifs (`2` in medaka `H2LI01` at `Cys220`/`Cys655`; `6` in zebrafish and spotted gar).
   - `SF8` (`BACH2`, `23` euteleostome leaves): `21/23` leaves retain `>=3` C-terminal/IDR `CP` motifs, including `6` in human `BACH2` (`Q9BYV9`: `Cys180-Pro181`, `Cys370-Pro371`, `Cys500-Pro501`, `Cys507-Pro508`, `Cys604-Pro605`, `Cys730-Pro731`) and `5` in mouse `Bach2` (`P97303`: `Cys369-Pro370`, `Cys499-Pro500`, `Cys506-Pro507`, `Cys603-Pro604`, `Cys729-Pro730`). Notably, two teleost `SF8` paralogs have lost most or all canonical `CP` dipeptides while keeping an intact CNC-bZIP domain: medaka `Oryzias latipes` `H2M634` (`705 aa`, `0` `CP` motifs) and zebrafish `Danio rerio` `X1WCB1` (`761 aa`, `1` `CP` motif at `Cys457-Pro458`).
   - Because `0/259` leaves outside `PTN002918886` combine a CNC-bZIP domain with heme-regulatory `CP` arrays, **`GO:0020037` (`heme binding`) and `GO:0098531` (`ligand-modulated transcription factor activity`) are strictly clade-restricted (`SUBFAMILY_ONLY`) to `SF1`/`SF8`/`SF23`** (with member exceptions on `CP`-depleted teleost `SF8` orthologs `H2M634` and `X1WCB1`).

### 3.2 Class II: BEN Alpha-Helical DNA/Chromatin-Binding Clades (`SF2` `NACC2` and `SF3` `NACC1` — `44` leaves)

All `23` leaves of `PANTHER:PTHR46105:SF2` (`NACC2` / `RBB`, rooted at euteleostome speciation node `PANTHER:PTN002918899`) and all `21` leaves of `PANTHER:PTHR46105:SF3` (`NACC1` / `NAC1`, rooted at euteleostome speciation node `PANTHER:PTN002918906`) completely lack `C2H2`/`C2HC` zinc fingers (`0/44`), lack `CNC-bZIP` domains (`0/44`), and lack `CP` heme-binding arrays (`0/23` `SF2` leaves have any C-terminal `CP` dipeptide, and human `NACC1` `Q96RE7` and `NACC2` `Q96BF6` both have `0` C-terminal `CP` dipeptides). Instead, `44/44` (`100.0%`) carry the conserved C-terminal alpha-helical **BEN (`BANP, E5R, and Nac1`) domain**:

- In human `NACC1` (`Q96RE7`, sv=1, `527 aa`), the conserved BEN core spans residues `395–483` (`HKVLLRRLLASFFDRNTLANSCGTGIRSSTNDPRRKPLDSRVLHAVKYYCQNFAPNFKESEMNAIAADMCTNARRVVRKSWMPKVKVLK`, containing invariant `Tyr443-Cys444-Gln445-Asn446-Phe447-Ala448-Pro449` and the major-groove DNA-recognition helix `Asp462-Met463-Cys464-Thr465-Asn466-Ala467-Arg468-Arg469`).
- In human `NACC2` (`Q96BF6`, sv=1, `587 aa`), the colinear BEN core spans residues `372–474` (`HKVLLRRLLATFFDRNTLANSCGTGIRSSTSDPSRKPLDSRVLNAVKLYCQNFAPSFKESEMNVIAADMCTNARRVRKRWLPKIKSML`, containing `Tyr420-Cys421-Gln422-Asn423-Phe424-Ala425-Pro426` and `Asp439-Met440-Cys441-Thr442-Asn443-Ala444-Arg445-Arg446`).
- Because the BEN domain is an all-alpha-helical fold with zero structural Zn2+ ions, **`GO:0008270` (`zinc ion binding`) and `GO:0046872` (`metal ion binding`) must never be propagated to `SF2` (`NACC2`) or `SF3` (`NACC1`)**.

### 3.3 Class III: `C2H2`/`C2HC` Zinc-Finger Clades (`21` `ZBTB` Subfamilies — `215` leaves)

Across the `21` `ZBTB` subfamilies (`215` leaves, `0/215` CNC-bZIP, `0/215` BEN), `204/215` leaves (`94.9%`) carry `>=1` C-terminal `Cys2His2` or `Cys2HisCys` Zn2+-coordinating zinc finger (`203/215` carry `>=1` canonical `C-x(2,4)-C-x(12)-H-x(3,5)-H` finger). Crucially, filtering `CP` scans against `C2H2` spans shows that occasional `Cys-Pro` dinucleotide-encoded dipeptides in `ZBTB7A` (`Cys384-Pro385` in ZF1 `CPICEKVIQGAGKLPRHIRTH`) and `ZBTB7B` (`Cys348-Pro349` in ZF1 `CPVCHKIIHGAGKLPRHMRTH`, `Cys404-Pro405`/`Cys407-Pro408` in ZF3 `CPHCPARFLHSYDLKNHMHLH`) are structural `C-P-x-C` beta-hairpin Zn2+-chelation knuckles inside folded zinc fingers rather than disordered heme-regulatory `CP` motifs (`non_zf_CP=0` in both `ZBTB7A` and `ZBTB7B`).

Direct residue inspection across **all `7` human `ZBTB` paralogs** in `PANTHER:PTHR46105` confirms that **every human `ZBTB` member (`7/7`, `100%`) retains intact Zn2+-coordinating fingers**:

- **`ZBTB7B` (`O15156`, sv=2, `SF4`, `539 aa`)**: `4` Zn2+-coordinating fingers (`3` canonical `C2H2` at `348–368`, `376–396`, `404–424` + `1` C-terminal `C2HC` finger at `432–454` `CHLCHKAFAKEDHLQRHLKGQNC`).
- **`ZBTB7A` (`O95365`, sv=1, `SF6`, `584 aa`)**: `4` Zn2+-coordinating fingers (`3` canonical `C2H2` at `384–404` `Cys384/Cys387/His400/His404`, `412–432` `Cys412/Cys415/His428/His432`, `440–460` `Cys440/Cys443/His456/His460` + `1` C-terminal `C2HC` finger at `468–490` `Cys468/Cys471/His484/Cys490`).
- **`ZBTB7C` (`A1YPR0`, `SF7`, `619 aa`)**: `4` Zn2+-coordinating fingers (`3` canonical `C2H2` at `366–386`, `394–414`, `422–442` + `1` `C2HC` finger at `450–472`).
- **`ZBTB8A` (`Q96BR9`, `SF12`, `441 aa`)**: `2` canonical `C2H2` fingers (`284–304`, `312–333`).
- **`ZBTB9` (`Q96C00`, `SF13`, `473 aa`)**: carries a degenerate non-chelating N-terminal pseudo-finger (`386–407` `CLCGKRFAVKPKRDRHIMLTFS`, `Thr405` replacing the second `His`), followed by **`2` intact Zn2+-coordinating fingers** (`1` canonical `C2H2` ZF2 at `413–433` `CGICNKRFKLKHHLTEHMKTH` + `1` `C2HC` ZF3 at `440–460` `CPHCGRRFRVHACFLRHRDLC`), conserved across all `15/15` `SF13` tetrapod orthologs.
- **`ZBTB22` (`O15209`, `SF14`, `634 aa`)** and **`ZBTB43` (`O43298`, `SF15`, `467 aa`)**: each retain **`3` Zn2+-coordinating fingers** (`1` short-knuckle `C-x-C` `C2H2` ZF1 at `O15209` `488–507` / `O43298` `375–394`, `1` canonical `C2H2` ZF2 at `O15209` `515–535` / `O43298` `402–422`, and `1` `C2HC` ZF3 at `O15209` `543–563` / `O43298` `430–450`).

The `11` non-human `ZBTB`-clade leaves with `0` `C2H2`/`C2HC` matches split into two technical/evolutionary categories: (i) **`6` jawed-vertebrate C-terminally truncated or frameshifted unreviewed TrEMBL gene-model fragments** (`ANOCA` `H9GF05` `452 aa`, `ORYLA` `H2LKA9` `386 aa`, `GORGO` `G3RMS8` `384 aa` vs `441 aa` human `ZBTB8A`, `ORNAN` `A0A6I8P2E6` `546 aa`, `PIG` `A0A5G2QDW9` `222 aa` BTB-only fragment, `HORSE` `A0A9L0SNC9` `369 aa`), which reflect incomplete transcript/gene predictions rather than true biological domain losses and therefore do **not** warrant `ADD_IKR` (`NEEDS_PRUNING`); and (ii) **`5` basal non-vertebrate chordate (`Ciona intestinalis` `H2XKL6`, `F6W9P9`; `Branchiostoma floridae` `A0A9J7LXI0`, `A0A9J7KXG6`, `A0A9J7ML14`) outgroup BTB proteins** in `SF5` and `SF28` that diverge outside the jawed-vertebrate `ZBTB` duplications.
