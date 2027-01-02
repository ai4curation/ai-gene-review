# Bioinformatics Survey of `PANTHER:PTHR13385` (*AUTOPHAGY PROTEIN 12* / Ubiquitin-Like Modifier ATG12)

## 1. Scope and Reproducibility

All sequence lengths, sequence versions (`SV`), 1-based residue coordinates, 7-mer/hexapeptide sequence windows (`start-SEQ-end`), splice-isoform edits, and phylogenetic node counts in this report were computed programmatically by [`survey_pthr13385.py`](survey_pthr13385.py) from:
1. Committed UniProtKB flatfiles (`genes/human/ATG12/ATG12-uniprot.txt`, `genes/mouse/Atg12/Atg12-uniprot.txt`, `genes/DROME/Atg12/Atg12-uniprot.txt`, `genes/worm/lgg-3/lgg-3-uniprot.txt`, `genes/yeast/ATG12/ATG12-uniprot.txt`, `genes/ARATH/ATG12B/ATG12B-uniprot.txt`) and UniProtKB records for all 46 Swiss-Prot members listed in `interpro/panther/PTHR13385/PTHR13385-entries.csv` (tabulated in [`member_architectures.tsv`](member_architectures.tsv)).
2. The `PANTHER 19.0` family tree, HMM match-state alignment, and leaf sequences for `PTHR13385` (`106` leaves across `91` species, `5` subfamilies; see `interpro/panther/PTHR13385/PTHR13385-tree-nodes.yaml`).

To regenerate `member_architectures.tsv` and verify all assertions:

```bash
python interpro/panther/PTHR13385/PTHR13385-bioinformatics/survey_pthr13385.py
```

---

## 2. Family Architecture, Subfamilies, and Phylogenetic Structure

### 2.1 Swiss-Prot Member Inventory (`PTHR13385-entries.csv`, `n = 46`)
- **Total reviewed UniProtKB/Swiss-Prot entries**: `46` (`21/46` present as reference-proteome leaves in the `PANTHER 19.0` tree; `25/46` additional fungal, plant, primate, and apicomplexan strains/species outside the 91-species `PANTHER 19.0` reference tree).
- **Polypeptide length distribution**: `93 aa` (*Oryza sativa* `A2YAG8` and `Q69NP0`) to `681 aa` (*Toxoplasma gondii* `ATG12`, `A0A7J6KF92`), with median `160–164 aa`. The conserved C-terminal ubiquitin-like (`UBL`) beta-grasp core spans ~`85–90 aa` (residues `52–140` in human `O94817`; `100–186` in *S. cerevisiae* `P38316`; `8–94` in *A. thaliana* `ATG12B` `Q9LVK3`), preceded by a lineage-variable N-terminal region (`~7 aa` in land plants, `~24–27 aa` in *Drosophila* and *C. elegans*, `~51–52 aa` in mammals, `~99 aa` in *S. cerevisiae*, and `~590 aa` in *Toxoplasma gondii*).
- **Subfamily partition across `PANTHER 19.0` (`106` tree leaves) vs UniProtKB/InterPro (`PTHR13385-entries.csv`)**:
  - `PANTHER:PTHR13385:SF0` (`UBIQUITIN-LIKE PROTEIN ATG12`): `94` leaves in the `PANTHER 19.0` tree (`43/46` entries in `PTHR13385-entries.csv`), spanning Unikonta (`PANTHER:PTN000333040`, `52` leaves: Metazoa, Fungi, *Dictyostelium*) and `SAR/HA_supergroup` + Viridiplantae (`PANTHER:PTN008347280`, `54` leaves, including *Arabidopsis thaliana* `ATG12A` `Q8S924` at `PANTHER:PTN008548616` and *Plasmodium falciparum* `PF3D7_1470000` `C6S3K2` at leaf `PANTHER:PTN001001686`).
  - `PANTHER:PTHR13385:SF3` (`UBIQUITIN-LIKE PROTEIN ATG12`, clade `PANTHER:PTN001780494`, `BEP_clade` Poaceae): `4` leaves in `PANTHER 19.0` (`2/46` entries in `PTHR13385-entries.csv`: *Oryza sativa* subsp. *japonica* `Q69NP0`, `93 aa`, `SV=2`, ending `88-SSMAWG-93`; *Oryza sativa* subsp. *indica* `A2YAG8`, `93 aa`, `SV=2`, ending `88-SSMAWG-93`), representing a grass-specific `ATG12` paralog clade sister to Pooideae `SF0` (`PANTHER:PTN004419463`).
  - `PANTHER:PTHR13385:SF4` (`UBIQUITIN-LIKE PROTEIN ATG12`, clade `PANTHER:PTN007613482`, `Homininae`): `2` unreviewed great-ape leaves (`A0A2I3RF84` *Pan troglodytes* `124 aa`, `A0A2I2ZT88` *Gorilla gorilla* `151 aa`; `0` Swiss-Prot entries) arising from a Homininae duplication node (`PANTHER:PTN004419443`) in `PANTHER 19.0`.
  - `PANTHER:PTHR13385:SF5` (`UBIQUITIN-LIKE PROTEIN ATG12`, clade `PANTHER:PTN002667420`, `Homininae`): `3` leaves in `PANTHER 19.0` (`O94817` *Homo sapiens* `140 aa`, `H2R5G2` *Pan troglodytes* `181 aa`, `G3RL40` *Gorilla gorilla* `181 aa`). Note that UniProtKB `DR PANTHER;` and `PTHR13385-entries.csv` classify human `O94817` under `PTHR13385:SF0`, whereas `PANTHER 19.0`'s tree-based subfamily split assigns the `PTN002667420` Homininae branch to `PTHR13385:SF5`.
  - `PANTHER:PTHR13385:SF7` (`UBIQUITIN-LIKE PROTEIN ATG12B`, clade `PANTHER:PTN007613510`, `Brassicaceae`): `3` leaves in `PANTHER 19.0` (`Q9LVK3` *Arabidopsis thaliana* `ATG12B` `94 aa`, `A0A078IY18` *Brassica napus* `94 aa`, `M4EF20` *Brassica rapa* `89 aa`; `1/46` Swiss-Prot entries), arising from a Brassicaceae duplication (`PANTHER:PTN004419477`) sister to Brassicaceae `ATG12A` (`PANTHER:PTN008548616`, `SF0`, containing `Q8S924`, `96 aa`).

---

## 3. Catalytic C-Terminal Glycine Conservation and Non-Covalent Clades

### 3.1 Direct C-Terminal Glycine Exposure (No Atg4 Propeptide Cleavage)
- **`45/46` (`97.8%`)** reviewed Swiss-Prot proteins in `PTHR13385-entries.csv` (including `21/21` in-tree Swiss-Prot proteins and all `6` curated target orthologs) terminate **directly** at the invariant isopeptide-forming C-terminal glycine (`[AW/AF/AY]G*`, `MSA_col=104`):
  - Human `ATG12` (`O94817`, `140 aa`, `SV=1`): `Gly140` in `135-KSQAWG-140` (`137-QAWG-140`)
  - Mouse `Atg12` (`Q9CQY1`, `141 aa`, `SV=1`): `Gly141` in `136-KSQAWG-141` (`138-QAWG-141`)
  - *Drosophila melanogaster* `Atg12` (`Q9VTU1`, `111 aa`, `SV=3`): `Gly111` in `106-KNQAWG-111` (`108-QAWG-111`) — note that `Q9VTU1` `CC -!- PTM` in UniProtKB still contains a stale sequence-version coordinate (`G-112`), whereas `SV=3` is `111 aa` ending at `Gly111`.
  - *Caenorhabditis elegans* `LGG-3` (`Q10931`, `118 aa`, `SV=1`): `Gly118` in `113-ITPAYG-118` (`115-PAYG-118`)
  - *Saccharomyces cerevisiae* `Atg12` (`P38316`, `186 aa`, `SV=1`): `Gly186` in `181-ASVAFG-186` (`183-VAFG-186`)
  - *Arabidopsis thaliana* `ATG12B` (`Q9LVK3`, `94 aa`, `SV=1`): `Gly94` in `89-CSMAWG-94` (`91-MAWG-94`)
  - *Arabidopsis thaliana* `ATG12A` (`Q8S924`, `96 aa`, `SV=1`): `Gly96` in `91-CSMAWG-96`
  - *Oryza sativa* `ATG12` (`Q69NP0` / `A2YAG8`, `93 aa`, `SV=2`): `Gly93` in `88-SSMAWG-93`
- Unlike `ATG8`/`LC3`/`GABARAP` precursors, canonical `ATG12` orthologs across animals, fungi, amoebozoans, and land plants carry **zero** C-terminal extension residues past this catalytic glycine and therefore require no `ATG4`-family cysteine-protease processing before adenylation by `ATG7` (`E1`) and thioester transfer via `ATG10` (`E2`) to the target lysine of `ATG5` (or mammalian `ATG3`, `PMID:20723759`).

### 3.2 Evolutionary Loss of C-Terminal Glycine in Apicomplexa (Non-Covalent `ATG12–ATG5` E3 Complex)
- The **sole** Swiss-Prot member lacking a C-terminal glycine is *Toxoplasma gondii* `ATG12` (`UniProtKB:A0A7J6KF92`, `681 aa`, `SV=1`), which ends at `Tyr681` (`676-CYTPAY-681`; `662-FKAFGVGGSLMVSYCYTPAY-681`).
- In the `PANTHER 19.0` reference tree (`98/106` leaves ending in `Gly` at `MSA_col=104`), its apicomplexan ortholog *Plasmodium falciparum* `PF3D7_1470000` (`UniProtKB:C6S3K2`, leaf `PANTHER:PTN001001686` under `PANTHER:PTN001001685`, `112 aa`) exhibits the identical 1-residue C-terminal deletion, ending at `Tyr112` (`108-FTPAY-112`, aligned to the `-1` aromatic residue `Tyr117` of *C. elegans* `113-ITPAYG-118` with a gap `-` at `MSA_col=104`).
- As demonstrated biochemically by Pang et al. (`PMID:30911187`), apicomplexan parasites (*T. gondii* and *P. falciparum*, as well as the yeast *Komagataella phaffii* outside this PANTHER slice) co-lost the `ATG12` C-terminal glycine together with the `ATG7`/`ATG10` conjugation enzymes; instead, `TgATG12` and `PfATG12` associate **non-covalently** with `ATG5` via the conserved UBL interface (`Phe108` equivalent) and retain full `Atg8-family ligase activity` (`GO:0019776`) without `protein tag activity` (`GO:0031386`).
- The remaining `7` non-`Gly`-ending leaves in the `PANTHER 19.0` tree (`W5MNA0` *Lepisosteus oculatus* `72 aa` ending `AFAYR`; `A0A0Q3H8W9` *Brachypodium distachyon* `111 aa` ending `CTTNF`; `A0A3B6SAJ5` *Triticum aestivum* `110 aa` ending `CPLQS`; `A0A1S3YZ11` *Nicotiana tabacum* `126 aa` ending `PWHQL`; `F6HXX7` *Vitis vinifera* `138 aa` ending `ILELV`; `B9S5R5` *Ricinus communis* `154 aa` ending `DGKDD`; `K7MEG9` *Glycine max* `95 aa` ending `FGTCI`) are unreviewed TrEMBL gene-model truncations or C-terminal splice/frameshift predictions in clades whose sister leaves retain canonical `-AWG` C-termini.

---

## 4. Conserved Structural and Functional Residue Sites (Anchored on Human `O94817`, `SV=1`)

Crystal structures of *Arabidopsis thaliana* `ATG12B` (`PDB:1WZ3` covering residues `9–94` in `ATG12B-uniprot.txt`; `PMID:16874047`), yeast `Atg12~Atg5–Atg16N` (`PDB:3W1S` covering `100–186`; `PMID:23238393`), and human `ATG12~ATG5–ATG16L1N` bound to the `ATG3` flexible-region peptide (`PDB:4GDK`, `PDB:4GDL`, `PDB:4NAW` covering `52–140`; `PMID:23202584`, `PMID:24191030`) define three functional surfaces on the `ATG12` UBL beta-grasp fold:

| Site / Role | Human `O94817` (`140 aa`, `SV=1`) | Mouse `Q9CQY1` (`141 aa`, `SV=1`) | Fly `Q9VTU1` (`111 aa`, `SV=3`) | Worm `Q10931` (`118 aa`, `SV=1`) | Yeast `P38316` (`186 aa`, `SV=1`) | *Arabidopsis* `ATG12B` `Q9LVK3` (`94 aa`, `SV=1`) | Conservation (`106` tree leaves) |
|---|---|---|---|---|---|---|---|
| **ATG3-binding pocket (`Lys54`)** | `K54` (`51-TKKKIDI-57`) | `K55` (`52-TKKKIDI-58`) | `K25` (`22-DGSKICI-28`) | `K28` (`25-KSDKVTV-31`) | `K103` (`100-NIQKIQI-106`) | `K11` (`8-SVQKIVV-14`) | `K: 94`, `R: 2`, `A/D/V: 3`, `-: 7` |
| **Continuous E3 patch (`Gly63`)** | `G63` (`60-KAVGDTP-66`) | `G64` (`61-KAVGDTP-67`) | `G34` (`31-NATGNVP-37`) | `A37` (`34-RNIADAP-40`) | `G112` (`109-QPIGSIG-115`) | `G20` (`17-RATGGAP-23`) | `G: 92`, `A: 10`, `P/S: 2`, `-: 2` |
| **ATG3-binding pocket (`Lys72`)** | `K72` (`69-KTKKWAV-75`) | `K73` (`70-KTKKWAV-76`) | `T43` (`40-KKRTWTV-46`) | `K46` (`43-KNKKMVV-49`) | `V121` (`118-KPSVCKI-124`) | `K29` (`26-KQSKFKV-32`) | `K: 88`, `V: 12`, `E/F/H/Q/T: 5`, `-: 1` |
| **ATG3-binding aromatic (`Trp73`)** | `W73` (`70-TKKWAVE-76`) | `W74` (`71-TKKWAVE-77`) | `W44` (`41-KRTWTVD-47`) | `M47` (`44-NKKMVVN-50`) | `C122` (`119-PSVCKIS-125`) | `F30` (`27-QSKFKVS-33`) | `F: 62`, `W: 33`, `V: 3`, `C: 2`, `L/M/S/Y/X: 5`, `-: 1` |
| **ATG5-interface hydrophobic patch (`Phe108`)** | `F108` (`105-NQSFAPS-111`) | `F109` (`106-NQSFAPS-112`) | `F79` (`76-NQTFAPA-82`) | `F82` (`79-DNTFAPS-85`) | `F154` (`151-NNSFAPS-157`) | `F62` (`59-NSAFSPN-65`) | `F: 105`, `I: 1` (`99.1%`) |
| **ATG5-interface polar contact (`Asp113`)** | `D113` (`110-PSPDQEV-116`) | `D114` (`111-PSPDQEV-117`) | `D84` (`81-PAPDQII-87`) | `D87` (`84-PSPDTTF-90`) | `Q159` (`156-PSPQQNI-162`) | `D67` (`64-PNPDESV-70`) | `D: 104`, `Q: 2` (`98.1%`) |
| **Junctional E3 aromatic (`Trp139`)** | `W139` (`136-SQAWG-140`) | `W140` (`137-SQAWG-141`) | `W110` (`107-NQAWG-111`) | `Y117` (`114-TPAYG-118`) | `F185` (`182-SVAFG-186`) | `W93` (`90-SMAWG-94`) | `W: 85`, `F: 11`, `Y: 3`, `-: 7` (`100%` of `99` aligned) |
| **Isopeptide C-terminal glycine (`Gly140`)** | `G140` (`137-QAWG-140`) | `G141` (`138-QAWG-141`) | `G111` (`108-QAWG-111`) | `G118` (`115-PAYG-118`) | `G186` (`183-VAFG-186`) | `G94` (`91-MAWG-94`) | `G: 98`, `-: 8` (`45/46` Swiss-Prot) |

### Key Structural-Evolutionary Conclusions
1. **Universal `ATG5`-interface hydrophobic patch (`Phe108` / `Asp113`) and junctional continuous E3 patch (`Gly63`, `Ala138`, `Trp139`/`Phe185`/`Tyr117`)**: `Phe108` (`105/106` tree leaves, `21/21` in-tree Swiss-Prot) buries directly against `ATG5` (`F108A`/`F108D`/`F108R` destabilize human `ATG12` whereas hydrophobic `F108I` remains stable and conjugates `ATG5` in `PMID:23202584`; equivalent to yeast `Phe154`, where `F154` hydrophobicity is essential for `Atg12–Atg5·Atg16` assembly and `Atg8–PE` lipidation in `PMID:16874032` and `PMID:23238393`). Together with `Asp113` (`104/106` leaves; `D113V` severely impairs E3 activity in `PMID:23202584`), `Gly63` (`92/106` `G`, `10/106` `A`; `G63D` abolishes in vitro `LC3` lipidation and impairs `LC3-II` formation in MEFs without affecting `ATG3` binding in `PMID:23202584`), `Ala138` (`98/106` leaves; `A138R` abolishes E3 activity in `PMID:23202584`), and the `-1` aromatic `Trp139`/`Phe185`/`Tyr117` (`99/99` aligned leaves; `W139F` and `W139Y` abolish human in vitro `LC3` lipidation in `PMID:23202584`), conjugation brings `ATG12` and `ATG5` into a rigid globular unit with a continuous E3-activating surface.
2. **Lineage remodeling of the `ATG3`-recruitment pocket (`Lys54`, `Lys72`, `Trp73`)**: Mammalian and plant `ATG12` proteins conserve an exposed basic/aromatic `ATG3`-binding triad (`Lys54`, `Lys72`, `Trp73`/`Phe30`; `W/F` in `95/106` leaves; `K54D` and `K72D` increase `ATG3` `Kd` >100-fold and `W73A` abolishes `ATG3` binding in `PMID:23202584`) that binds the short beta-strand/alpha-helix motif in the flexible region of `ATG3` (`PMID:24191030`), whereas Saccharomycetaceae (`P38316`: `Lys103`, `Val121`, `Cys122`) diverged at this `ATG3`-contacting surface (`PMID:23202584`, `PMID:24191030`).
3. **Mammalian unconjugated BH3-like interaction and human splice isoform `O94817-4`**:
   - Unconjugated mammalian `ATG12` binds and antagonizes anti-apoptotic `BCL2` and `MCL1` independently of `ATG5` or `ATG3` via a mammalian BH3-like motif (`PMID:22152474`, abstract cached), whereas the disordered N-terminal pre-`beta1` extension (`REGION 1..50` in `O94817`: `1-MAEEPQSVLQLPTSIAAGGEGLTDVSPETTTPEPPSSAAVSPGTEEPAGD-50`) varies widely in length and sequence outside Mammalia (`7–99 aa` across plants, invertebrates, and fungi).
   - Programmatic reconstruction of human alternative splice isoform 2 (`O94817-4`) from `ATG12-uniprot.txt` (`VSP_018104`: `56-DILLKAVGDTPIMKTKKWA-74 -> YLCESVLCSFPRPRSWNSL`; `VSP_018105`: `75..140` missing) yields a `74 aa` polypeptide (`1-MAEEPQSVLQLPTSIAAGGEGLTDVSPETTTPEPPSSAAVSPGTEEPAGDTKKKIYLCESVLCSFPRPRSWNSL-74`) that retains only the N-terminal `1..55` tail (`1-MAEEPQSVLQLPTSIAAGGEGLTDVSPETTTPEPPSSAAVSPGTEEPAGDTKKKI-55`) and lacks the entire UBL beta-grasp core (`Phe108`, `Asp113`, `Trp139`, and C-terminal `Gly140`), rendering `O94817-4` incompetent for `ATG5`/`ATG3` conjugation and E3 ligase activity.

---

## 5. Phylogenetic Audit of Root PAINT IBD Assertions (`PANTHER:PTN000333039`)

All `10` PAINT rows in `interpro/panther/PTHR13385/PTHR13385-paint.tsv` sit at the Eukaryota family root `PANTHER:PTN000333039` (`106` leaves across `Unikonts` `PTN000333040` [`52` leaves] and `SAR/HA_supergroup` + `Viridiplantae` `PTN008347280` [`54` leaves]):

1. **Conserved family-wide core autophagy terms (`SOUND` / `FAMILY_WIDE`)**:
   - `GO:0000045` (`autophagosome assembly`), `GO:0019776` (`Atg8-family ligase activity`), `GO:0034274` (`Atg12-Atg5-Atg16 complex`), `GO:0000421` (`autophagosome membrane`), `GO:0000422` (`autophagy of mitochondrion`), and `GO:0097352` (`autophagosome maturation`) hold across eukaryotic `ATG12` orthologs, including land plants (`PMID:20136727`) and non-covalent apicomplexan `ATG12–ATG5` E3 complexes (`PMID:30911187`).
2. **Residue-determined covalent modifier function (`GO:0031386` `protein tag activity`)**:
   - Holds across the `45/46` Swiss-Prot (`98/106` tree) members retaining C-terminal `Gly140`, but requires pruning (`NEEDS_PRUNING` -> `ADD_IKR` at *Plasmodium falciparum* leaf `PANTHER:PTN001001686`) for the apicomplexan clade (`C6S3K2`, `A0A7J6KF92`) that lost C-terminal `Gly` and `ATG7`/`ATG10` (`PMID:30911187`).
3. **Obsoleted cellular-component term (`GO:0034045` `phagophore assembly site membrane`)**:
   - Retired in live GO in favor of `GO:0061908` (`phagophore`); `WRONG_NODE` (`REMOVE_IBD`) at family level and `MODIFY -> GO:0061908` across member gene reviews.
4. **Over-deep selective-autophagy cargo terms (`TOO_DEEP`)**:
   - `GO:0034727` (`piecemeal microautophagy of the nucleus`, seeded solely by *S. cerevisiae* `SGD:S000000421`): requires the Saccharomycetaceae nucleus-vacuole junction (`Nvj1`–`Vac8`) apparatus (`PMID:18701704`) absent in animals and plants -> `MOVE_IBD` to `PANTHER:PTN000333077` (`Saccharomycetaceae`, `2` leaves).
   - `GO:0061723` (`glycophagy`, seeded solely by *Drosophila* `FB:FBgn0036255`, `PMID:24265594`): cytosolic glycogen autophagy holds across glycogen-storing Opisthokonts (`PANTHER:PTN000333041`, `50` leaves) but over-propagates to Viridiplantae (`PANTHER:PTN000333085`, `52` leaves, including `SF7` *Arabidopsis* `ATG12B` `Q9LVK3` and `SF0` `ATG12A` `Q8S924`), which store plastidic starch rather than cytosolic glycogen -> `MOVE_IBD` to `PANTHER:PTN000333041` (`Opisthokonts`).
