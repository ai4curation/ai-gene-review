# PTHR43213 (Maf nucleotide pyrophosphatase family & vertebrate ASMTL fusion): domain-architecture, fusion-boundary, and active-site survey

Script: `member_survey.py` (this folder); output table: `member_architectures.tsv`.
Run from repository root:

```bash
uv run --project interpro/panther/PTHR43213/PTHR43213-bioinformatics python interpro/panther/PTHR43213/PTHR43213-bioinformatics/member_survey.py
```

## Question

PANTHER family `PTHR43213` (*BIFUNCTIONAL DTTP/UTP PYROPHOSPHATASE/METHYLTRANSFERASE PROTEIN-RELATED*, root node `PANTHER:PTN000202055`) unites 506 reviewed Swiss-Prot proteins (`PTHR43213-entries.csv`) and 219 reference-proteome tree leaves across seven PANTHER 19.0 subfamilies (`SF5`, `SF10`, `SF4`, `SF14`, `SF3`, `SF15`, `SF13`), including 27 focal reference-proteome members in `panther-members-19.0.tsv`. Because the family name derives from human pseudoautosomal fusion protein `ASMTL` (`UniProtKB:O95671`) while PAINT node `PTN000202055` propagates `GO:0047429` (`nucleoside triphosphate diphosphatase activity`) across the entire tree, this survey quantifies:

1. Exact taxonomic and subfamily boundaries of the C-terminal `ASMT`-like methyltransferase fusion (`IPR001077`/`IPR016461`/`IPR012967`) versus single-domain `Maf` proteins (`IPR003697`), including murid rodent PAR1 erosion;
2. Conservation of the seven catalytic-pocket Maf residues (`Ser19`, `Ser21`, `Arg24`, `Glu44`, `Lys65`, `Asp88`, `Lys100` in human `ASMTL` `O95671`, `SV=3`; `Ser9`, `Ser11`, `Arg14`, `Glu34`, `Lys53`, `Asp70`, `Lys82` in *B. subtilis* `Maf` `Q02169`, `SV=1`);
3. Divergence of the nucleobase-recognition triad between the `YhdE`/`SF5` pyrimidine diphosphatase clade (`Arg23`/`Thr89`/`Gln179` in `O95671`) and the `YceF`/`SF10` + basal `SF4` 7-methyl-GTP diphosphatase clade (`Trp12`/`Gln70`/`Glu154` in *E. coli* `YceF` `P0A729`, `SV=1`);
4. Conservation versus active-site substitution in the C-terminal `ASMT`-like domain of jawed-vertebrate `ASMTL` relative to catalytically active human acetylserotonin O-methyltransferase `ASMT` (`UniProtKB:P46597`, `SV=1`, `PDB:4PSN`).

## Summary of Findings (`member_architectures.tsv` & `PTHR43213-entries.csv`)

### 1. Sharp domain-fusion boundary inside `PTHR43213:SF5` and murid PAR1 erosion

- **Reviewed Swiss-Prot census (`PTHR43213-entries.csv`, 506 entries: 440 `SF5`, 65 `SF10`, 1 `SF4`)**:
  - **504 of 506 reviewed entries (99.6%)** are standalone single-domain `Maf` proteins (`181–241 aa`, `IPR003697` + `IPR029001` only) completely lacking any methyltransferase or dimerization fusion domain.
  - Only **2 of 506 reviewed entries** exceed `260 aa`:
    1. Human `ASMTL` (`UniProtKB:O95671`, `621 aa`, `PTHR43213:SF5`), fusing an N-terminal Maf domain (`aa 11–223`, `IPR003697`) via a disordered linker (`aa 235–279`) to a C-terminal `ASMT`-like region (`aa 277–621`, `IPR012967` + `IPR001077` + `IPR016461`).
    2. *Bifidobacterium longum* `BL1276` (`UniProtKB:Q8G4U8`, `482 aa`, `PTHR43213:SF5`), an independent bacterial house-cleaning fusion pairing an N-terminal Maf domain (`S9/S11/R14/E34/K65/D167/K179`) with a C-terminal Nudix hydrolase domain (`aa 338–475`, `IPR000086`), with no methyltransferase homology (`has_asmt_fusion=False`).
- **Focal reference-proteome survey (`member_architectures.tsv`, 31 surveyed accessions across all 7 subfamilies)**:
  - The `Maf+ASMT_fusion` architecture (`612–655 aa`, carrying `IPR003697` + `IPR012967` + `IPR001077` + `IPR016461`) is **strictly restricted to non-murid jawed vertebrates inside `PTHR43213:SF5`**: human `O95671` (`621 aa`), cattle `G3MY50` (`612 aa`), chicken `E1BY36` (`634 aa`), *Xenopus tropicalis* `A0A8J1J1S7` (`655 aa`), *Xenopus laevis* `Q6GNW7` (`625 aa`), and zebrafish `Q7SXW8` (`632 aa`).
  - **Murid rodent PAR1 loss and truncation**: Following erosion and translocation of the mammalian pseudoautosomal region 1 (PAR1) in murid rodents, *Mus musculus* completely lost `Asmtl` (absent from `PTHR19.0_mouse` and UniProtKB), whereas *Rattus norvegicus* `Asmtl` (`UniProtKB:A0A8I6AKB0`, `263 aa`, `PTHR43213:SF5`) retains **only** the N-terminal single-domain Maf module (`IPR003697`; catalytic pocket `S19/S21/R24/E44/K65/D125/K137` and specificity triad `R23/T126/Q216`) and has completely lost the C-terminal `ASMT`-like domain (`has_asmt_fusion=False`).
  - Every invertebrate metazoan (`Drosophila` `Q86BM0`, `209 aa`; *C. elegans* `dod-18` `Q18851`, `197 aa`), amoebozoan (`Q55G28`, `216 aa`), fungal (`S. cerevisiae` `YOR111W` `Q99210`, `232 aa`; *S. pombe* `O14141`, `241 aa`; *C. albicans* `A0A1D8PQN9`, `213 aa`), and bacterial (`Q02169` `189 aa`, `P25536` `197 aa`, `P58630` `197 aa`, `P9WK27` `222 aa`, `Q9HVU3` `201 aa`) member of `SF5`, as well as **all** members of `SF10` (`P0A729` `194 aa`, `P58627` `194 aa`, `Q9HZN2` `192 aa`), `SF4` (`Q54TC5` `197 aa`, `A0A1P8BDL4` `238 aa`, `B9HF02` `218 aa`, truncated fragment `Q9SKJ9` `98 aa`), `SF14` (`F4K330` `233 aa`, `B9IBF9` `233 aa`), `SF15` (`K4AF44` `209 aa`), `SF3` (`Q10DP6` `322 aa`), and `SF13` (`A0A078GZV2` `199 aa`), lacks any methyltransferase domain.

### 2. Family-wide conservation of the Maf NTP diphosphatase catalytic core

| Subfamily | Representative (`UniProtKB`) | Length (aa) | Architecture | Maf Catalytic Core (`O95671` `S19/S21/R24/E44/K65/D88/K100`) | Base-Specificity Triad (`O95671` `R23/T89/Q179`) |
|---|---|---:|---|---|---|
| `PTHR43213:SF5` | Human `ASMTL` (`O95671`, `SV=3`) | 621 | `Maf+ASMT_fusion` | `S19/S21/R24/E44/K65/D88/K100` | `R23/T89/Q179` (`R-T-Q`) |
| `PTHR43213:SF5` | Rat `Asmtl` (`A0A8I6AKB0`, `SV=1`) | 263 | `single_domain_Maf` | `S19/S21/R24/E44/K65/D125/K137` | `R23/T126/Q216` (`R-T-Q`) |
| `PTHR43213:SF5` | Zebrafish `asmtl` (`Q7SXW8`, `SV=1`) | 632 | `Maf+ASMT_fusion` | `S19/S21/R24/E44/K65/D88/K100` | `R23/T89/Q180` (`R-T-Q`) |
| `PTHR43213:SF5` | *Drosophila* `CG9515` (`Q86BM0`, `SV=1`) | 209 | `single_domain_Maf` | `S18/S20/R23/E43/K64/D87/K99` | `R22/T88/Q170` (`R-T-Q`) |
| `PTHR43213:SF5` | *C. elegans* `dod-18` (`Q18851`, `SV=2`) | 197 | `single_domain_Maf` | `S10/S12/R15/E36/K55/D77/K89` | `N14/T78/G162` (diverged `N-T-G`) |
| `PTHR43213:SF5` | *S. cerevisiae* `YOR111W` (`Q99210`, `SV=1`) | 232 | `single_domain_Maf` | `S25/S27/R30/E52/K74/D103/K116` | `R29/T104/Q196` (`R-T-Q`) |
| `PTHR43213:SF5` | *B. subtilis* `maf` (`Q02169`, `SV=1`) | 189 | `single_domain_Maf` | `S9/S11/R14/E34/K53/D70/K82` | `R13/T71/Q153` (`R-T-Q`) |
| `PTHR43213:SF5` | *E. coli* `yhdE` (`P25536`, `SV=1`) | 197 | `single_domain_Maf` | `S8/S10/R13/E33/K52/D70/K82` | `R12/T71/Q153` (`R-T-Q`) |
| `PTHR43213:SF10` | *E. coli* `yceF` (`P0A729`, `SV=1`) | 194 | `single_domain_Maf` | `S8/S10/R13/E33/K52/D69/K81` | `W12/Q70/E154` (`W-Q-E`) |
| `PTHR43213:SF10` | *S. typhimurium* `yceF` (`P58627`, `SV=1`) | 194 | `single_domain_Maf` | `S8/S10/R13/E33/K52/D69/K81` | `W12/Q70/E154` (`W-Q-E`) |
| `PTHR43213:SF10` | *P. aeruginosa* `PA2972` (`Q9HZN2`, `SV=1`) | 192 | `single_domain_Maf` | `S8/S10/R13/E33/K52/D69/K81` | `Y12/Q70/E154` (`Y-Q-E`) |
| `PTHR43213:SF4` | *D. discoideum* `DDB_G0281937` (`Q54TC5`, `SV=1`) | 197 | `single_domain_Maf` | `S10/S12/R15/E35/K54/D79/K91` | `W14/Q80/E164` (`W-Q-E`) |
| `PTHR43213:SF4` | *P. trichocarpa* `B9HF02` (`SV=2`) | 218 | `single_domain_Maf` | `S24/S26/R29/E49/K68/D95/K107` | `A28/T96/E180` (`A-T-E`) |
| `PTHR43213:SF4` | *A. thaliana* `At2g25500` (`Q9SKJ9`, `SV=2`) | 98 | `truncated_Maf_fragment` | `S16/S18/R21/E41/K60/D87/-` | `A20/T88/-` (C-term truncated) |
| `PTHR43213:SF14` | *A. thaliana* `At5g67270` (`F4K330`, `SV=1`) | 233 | `single_domain_Maf` | `S14/S16/R19/E39/K58/D111/K123` | `A18/Q112/E206` (`A-Q-E`) |

- All six focal target genes (`O95671`, `Q86BM0`, `Q18851`, `Q99210`, `Q02169`, `P0A729`) strictly conserve the complete 7-residue catalytic machinery (`GS`-loop phosphate/ribose-coordinating serines `S19`/`S21`, triphosphate-coordinating basic triad `R24`/`K65`/`K100`, divalent-metal ligand `E44`, and general-base/metal-coordinating `D88` in `O95671`).
- Three minor structural outliers appear among non-focal plant entries: *Arabidopsis* `Q9SKJ9` (`At2g25500`, `98 aa`, `SF4`) is a C-terminally truncated fragment terminating immediately after `D87`/`T88` (missing `K100` and the entire C-terminal nucleobase-binding lobe), *Oryza* `Q10DP6` (`SF3`) substitutes `Lys100 -> Arg105`, and *Brassica* `A0A078GZV2` (`SF13`) substitutes the N-terminal `GS`-loop serines (`M3/V5`) while retaining `R14/E34/K53/D80/K92`.

### 3. Nucleobase-specificity switch (`R-T-Q` pyrimidine vs `[W/Y]-Q-E` 7-methyl-GTP vs diverged clades)

- **`PTHR43213:SF5` (`YhdE`/pyrimidine diphosphatase clade)**: Conserves `R-T-Q` (`R23/T89/Q179` in `O95671`; `R13/T71/Q153` in `Q02169`; `R29/T104/Q196` in `Q99210`; `R22/T88/Q170` in `Q86BM0`; `R22/S87/Q175` in *Dictyostelium* `Q55G28`), matching the experimentally verified `dTTP`/`UTP`/`5-methyl-UTP`/`pseudo-UTP`/`5-methyl-CTP` substrate profile (`PMID:24210219`). Two notable `SF5` exceptions are *C. elegans* `dod-18` (`Q18851`, `N14/T78/G162`) and *M. tuberculosis* `Rv3282` (`P9WK27`, `G12/S83/D170`), both of which retain the full NTP diphosphatase catalytic core (`GO:0047429`) while remodeling the nucleobase-binding pocket.
- **`PTHR43213:SF10` and basal eukaryotic `PTHR43213:SF4` (`YceF`/7-methyl-GTP diphosphatase clade)**: Bacterial `SF10` (`P0A729` `W12/Q70/E154`, `P58627` `W12/Q70/E154`, `Q9HZN2` `Y12/Q70/E154`) and amoebozoan `SF4` (`Q54TC5` `W14/Q80/E164`) conserve the `[W/Y]-Q-E` triad that recognizes the N7-methylguanine base (`RHEA:58744`, `PMID:24210219`). Land-plant `SF4` (`B9HF02` `A28/T96/E180`) and eudicot `SF14` (`F4K330` `A18/Q112/E206`, `B9IBF9` `S17/Q115/E199`) lose the N-terminal aromatic residue (`W -> A/S`) while generally retaining the guanine-recognizing glutamate (`E180`/`E206`/`E199`), indicating an uncharacterized plant-specific substrate pocket.

### 4. Divergence of the vertebrate `ASMTL` C-terminal `ASMT`-like pocket from active `ASMT` (`P46597`)

- Pairwise alignment of the C-terminal methyltransferase-like regions of all six jawed-vertebrate `ASMTL` orthologs against human `ASMT` (`P46597`, `PDB:4PSN`) shows retention of the core Rossmann-fold SAM-binding carboxylate (`ASMT` `D210` -> `ASMTL` `D482` in human, `D477` in zebrafish, `D490` in chicken; `A473` in cattle), glycine-rich loop (`G235` -> `G508`), and the canonical `His255–Asp256` catalytic dyad (`H528–D529` in human `O95671`).
- However, key substrate-binding residues lining the *N*-acetylserotonin (NAS) and SAM cleft of active human `ASMT` (`PDB:4PSN`) carry non-conservative substitutions in `ASMTL`:
  - `ASMT` `Tyr108` -> `His379` in human `O95671` and `His374` in zebrafish `Q7SXW8`;
  - `ASMT` `Ile146` -> bulky `Tyr418` in human `O95671` and `Tyr426` in chicken `E1BY36`;
  - `ASMT` `Gln233` -> small hydrophobic/polar `Ala506` (human), `Val500`/`Val514`/`Val497` (zebrafish/chicken/cattle), or `Thr515`/`Thr545` (*Xenopus*);
  - `ASMT` `Gly260` (adjacent to the `His255–Asp256` catalytic dyad) -> negatively charged `Asp533`/`Asp524` (human/cattle) or `Glu527`/`Glu541`/`Glu542`/`Glu572` (zebrafish/chicken/*Xenopus*);
  - `ASMT` `Arg327` -> `His600` (human), `Gln591` (cattle), or `Thr591`/`Thr605`/`Thr606`/`Thr636` (zebrafish/chicken/*Xenopus*).
- Consistent with these active-site remodelings and ubiquitous non-pineal expression (`PMID:9736779`, `PMID:28974055`), no *O*-methyltransferase catalytic activity has ever been experimentally demonstrated for `ASMTL` in any vertebrate.
