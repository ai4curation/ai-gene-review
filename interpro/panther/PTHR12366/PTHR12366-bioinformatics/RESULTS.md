# PTHR12366 (ASPH Aspartyl/Asparaginyl Beta-Hydroxylase and Junctin/Junctate/Humbug Family): Domain-Architecture, Active-Site, and Luminal Ca2+-Motif Survey

Script: `member_survey.py` (this folder); output table: `member_architectures.tsv`.
Run from repository root:

```bash
uv run --project interpro/panther/PTHR12366/PTHR12366-bioinformatics python interpro/panther/PTHR12366/PTHR12366-bioinformatics/member_survey.py
```

## Question

`PTHR12366-entries.csv` records the 3 reviewed Swiss-Prot members of PANTHER family `PTHR12366` (`UniProtKB:Q12797` human `ASPH`, `UniProtKB:Q28056` bovine `ASPH`, and `UniProtKB:Q8BSY0` mouse `Asph`), whereas the PANTHER 19.0 phylogenetic tree (`PTHR12366-tree-nodes.yaml`) spans 32 reference-proteome leaves (31 active UniProtKB entries and 1 deleted *Felis catus* record `A0A2I2U3C8`) partitioned across three subfamilies: `PTHR12366:SF33` (17 leaves), `PTHR12366:SF32` (3 leaves), and `PTHR12366:SF29` (12 leaves). Because PAINT root node `PTN002644231` (`Eukaryota`) asserts `GO:0005783` (`endoplasmic reticulum`), `GO:0062101` (`peptidyl-aspartic acid 3-dioxygenase activity`), and `GO:0051480` (`regulation of cytosolic calcium ion concentration`) across the entire family, this survey quantifies for all 32 leaves:

1. Domain architecture across `SF33`, `SF32`, and `SF29`: N-terminal cytoplasmic tail + single-pass type II ER transmembrane helix (`FT TRANSMEM`, `IPR007943` `Asp_b-hydroxylase/Triadin_N`), luminal tetratricopeptide-repeat (`TPR`, `IPR011990`/`IPR019734`) EGFD-recognition domain, and C-terminal `IPR007803` (`Asp_Arg_Hydrox`) double-stranded beta-helix (DSBH) 2-oxoglutarate dioxygenase domain, including whether any canonical entry in `PTHR12366-entries.csv` or the PANTHER 19.0 tree lacks the C-terminal dioxygenase domain;
2. Exact 1-based sequence conservation of the atypical two-histidine Fe(II)-coordinating dyad (`His679` and `His725` in human `Q12797` `SV=3`, with `Gly681` occupying the canonical `HxD/E` carboxylate position in `679-HTG-681` and second-sphere `Asp721` stabilizing the metal-ligating water molecule; `PMID:31659163`, `PMID:38455014`, `PMID:41354343`) and the 2-oxoglutarate / substrate-binding pocket (`Ser668`, `Arg688`, `His690`, `Arg735`);
3. Lineage distribution of the luminal EF-hand-like acidic Ca2+-binding motif (`91-DADGDGDFDVDDAK-104` in human `Q12797`, retained by full-length ASPH and non-catalytic splice isoforms junctate and humbug; `PMID:11007777`, `PMID:22586105`) across vertebrate `SF33`/`SF32` versus non-vertebrate `SF29`.

## Summary of Findings (`member_architectures.tsv`)

1. **Vertebrate catalytic `ASPH` clade in `PTHR12366:SF33` (`PTN002644233`, 17 leaves: 16 active + 1 deleted *Felis catus* `A0A2I2U3C8`)**:
   - All 3 reviewed Swiss-Prot entries in `PTHR12366-entries.csv` (`Q12797` 758 aa, `Q28056` 754 aa, `Q8BSY0` 741 aa) and all 16/16 (`100%`) active `SF33` reference-proteome entries carry `IPR007803` (`Asp_Arg_Hydrox`) plus `IPR011990`/`IPR019734` (`TPR`) and strictly conserve all 8 active-site positions:
     - Human `Q12797` (`SV=3`, 758 aa): `S668/H679/G681/R688/H690/D721/H725/R735`
     - Bovine `Q28056` (`SV=1`, 754 aa): `S664/H675/G677/R684/H686/D717/H721/R731`
     - Mouse `Q8BSY0` (`SV=1`, 741 aa): `S651/H662/G664/R671/H673/D704/H708/R718`
     - Rat `A0A096MKE0` (`SV=1`, 737 aa): `S647/H658/G660/R667/H669/D700/H704/R714`
     - Chicken `A0A8V0XMH1` (`SV=1`, 767 aa): `S677/H688/G690/R697/H699/D730/H734/R744`
     - *Xenopus tropicalis* `A0A6I8QPT2` (`SV=2`, 1037 aa): `S947/H958/G960/R967/H969/D1000/H1004/R1014`
     - Medaka `H2LDM2` (`unm_hu7910`, `SV=2`, 689 aa): `S599/H610/G612/R619/H621/D652/H656/R666`
   - 15/16 active `SF33` entries preserve the full four-module architecture (`full_length_TM_Ca_motif_TPR_dioxygenase`): N-terminal cytoplasmic tail + single-pass ER `FT TRANSMEM` helix (`54..74` in `Q12797`, `57..77` in `Q28056`, `63..83` in `Q8BSY0`), `IPR007943` (`Asp_b-hydroxylase/Triadin_N`), the luminal EF-hand-like acidic Ca2+-binding 14-mer `D[A/T/S]DGDGDFDV[D/E]DAK` (`91-DADGDGDFDVDDAK-104` in `Q12797`, `109-DADGDGDFDVDDAK-122` in `Q28056`, `100-DADGDGDFDVDDAK-113` in `Q8BSY0`, `77-DSDGDGDFDVEDAK-90` in `H2LDM2`), TPR repeats, and `IPR007803`. Only N-terminally truncated spotted gar `W5MCE1` (433 aa) lacks the N-terminal exons (`ft_transmem=none`, `luminal_ef_like_ca_motif=absent`) while retaining TPR + `IPR007803` (`S343/H354/G356/R363/H365/D396/H400/R410`).
   - In mammals, non-catalytic **junctin** (`Q12797-3` 225 aa / `Q12797-4` 210 aa), **junctate** (`Q12797-8` 299 aa), and **humbug** (`Q12797-2` 313 aa) are alternative splice isoforms of the `ASPH` gene rather than separate canonical accessions in `PTHR12366-entries.csv`.

2. **Subfunctionalized non-catalytic vertebrate paralogs in `PTHR12366:SF32` (`PTN008536959` below vertebrate duplication `PTN008536958`, 3 leaves)**:
   - All 3/3 (`100%`) `SF32` leaves — *Danio rerio* `asph` (`UniProtKB:A0A8M2BAF4`, `PTN000271245`, 475 aa), *Oryzias latipes* `asph` (`UniProtKB:A0A3B3H6K5`, `PTN007571019`, 601 aa), and *Xenopus laevis* `LOC108695316` (`UniProtKB:A0A8J1L2N8`, `PTN008994610`, 589 aa) — completely lack `IPR007803` (`has_ipr007803_dioxygenase=False`), lack TPR repeats (`has_tpr_repeats=False`), and lack all 8 catalytic residues (`aligned_S668_H679_G681_R688_H690_D721_H725_R735=-/-/-/-/-/-/-/-`).
   - Conversely, all 3/3 (`100%`) conserve `IPR007943` (`Asp_b-hydroxylase/Triadin_N`), the single-pass type II ER/SR `FT TRANSMEM` helix (`37..61` in `A0A8M2BAF4`, `52..73` in `A0A3B3H6K5`, `34..55` in `A0A8J1L2N8`), and the vertebrate luminal EF-hand-like Ca2+-binding motif (`89-DADGDGDFDVEDAK-102` in `A0A8M2BAF4`, `104-DTDGDGDFDIEDAK-117` in `A0A3B3H6K5`, `71-DTDGDGDFDVDDAK-84` in `A0A8J1L2N8`). Thus `PTN008536958` represents a vertebrate duplication after which `SF33` retained the ancestral catalytic dioxygenase (e.g., medaka `H2LDM2` and zebrafish `unm_hu7910` / `A0A2R8QJF6`) while `SF32` subfunctionalized into a dedicated non-catalytic junctin/junctate-like ER/SR Ca2+-regulatory membrane paralog. Despite lacking `IPR007803`, all 3 `SF32` proteins still match the family-level `IPR039038` (`ASPH`) signature over their N-terminal `IPR007943` homology region, causing InterPro2GO (`InterPro:IPR039038 -> GO:0062101`) and unpruned PAINT (`PTN002644231`) to misannotate `SF32` with `GO:0062101`.

3. **Non-vertebrate metazoan and microbial-eukaryote enzymes in `PTHR12366:SF29` (12 leaves, plus one nematode pseudoenzyme)**:
   - All 12/12 (`100%`) `SF29` leaves carry `IPR007803` (`has_ipr007803_dioxygenase=True`), and **0/12 (`0%`)** contain the vertebrate luminal `DADGDGDFDVDDAK` EF-hand-like Ca2+-binding motif (`luminal_ef_like_ca_motif=absent` in all 12). Non-chordate `SF29` members also lack `IPR007943` (`Asp_b-hydroxylase/Triadin_N`) and vertebrate cardiac junctin splicing.
   - 11/12 (`91.7%`) `SF29` leaves strictly conserve the Fe(II)-coordinating dyad (`His679`, `His725`), `Gly681`, `Ser668`, `His690`, second-sphere `Asp721`, and 2OG-coordinating `Arg735`, including:
     - *Drosophila melanogaster* `Asph` (`UniProtKB:A0A0B4KFS5`, `PTN002285971`, 991 aa, `FT TRANSMEM 54..72`): `S900/H911/G913/R920/H922/D954/H958/R968`
     - *Caenorhabditis elegans* `K09A9.6` (`UniProtKB:A8WHT8`, `PTN000567223`, 920 aa, `FT TRANSMEM 94..111`): `S828/H839/G841/Q848/H850/D880/H884/R897`
     - *Branchiostoma floridae* `LOC118405073` (`UniProtKB:A0A9J7KHK6`, `PTN008994612`, 1451 aa): `S1361/H1372/G1374/R1381/H1383/D1414/H1418/R1428`
     - *Nematostella vectensis* `NEMVEDRAFT_v1g173452` (`UniProtKB:A7SR93`, `PTN000961836`, 442 aa): `S353/H364/G366/R373/H375/D405/H409/R419`
     - *Thalassiosira pseudonana* `THAPSDRAFT_8006` (`UniProtKB:B8C852`, `PTN000961845`, 529 aa, N-terminal `MYND-type:10..64` zinc finger instead of TPR repeats): `S413/H424/G426/T433/H435/D468/H472/R482`
   - **Single active-site loss in `SF29`**: *Pristionchus pacificus* `WBGene00304568` (`UniProtKB:A0A8R1V5Y8`, `PTN008994614`, 883 aa) retains TPR + `IPR007803` (`705..868`) and C-terminal `Asp841`/`His845`/`Arg858`, but substitutes the essential strand-II Fe(II) ligand `His679 -> Leu800` (`L800`), 2OG C-5 H-bond donor `Ser668 -> Val789` (`V789`), substrate/2OG pocket `Arg688 -> Val809` (`V809`), and 2OG C-1 ligand `His690 -> Glu811` (`E811`) (`V789/L800/G802/V809/E811/D841/H845/R858`), rendering it a catalytically substituted pseudoenzyme.
