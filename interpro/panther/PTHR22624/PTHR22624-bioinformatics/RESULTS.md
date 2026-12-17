# Bioinformatics Survey of `PANTHER:PTHR22624` (`CYSTEINE PROTEASE ATG4`)

## 1. Scope and Reproducibility

`PANTHER:PTHR22624` (*CYSTEINE PROTEASE ATG4*; MEROPS peptidase family C54, `InterPro:IPR005078` / `IPR046792`, `Pfam:PF03416`) encodes the eukaryotic ubiquitin-like processing and deconjugating cysteine proteases specific for Atg8-family modifiers (`Atg8` in fungi/plants, `LGG-1`/`LGG-2` in nematodes, `Atg8a`/`Atg8b` in *Drosophila*, and the six `LC3A`/`LC3B`/`LC3C` and `GABARAP`/`GABARAPL1`/`GABARAPL2` paralogs in mammals).

`survey_pthr22624.py` audited:
1. All **224** reference-proteome leaves across **97** eukaryotic species and **11** PANTHER subfamilies in the pinned PANTHER 19.0 alignment and phylogenetic tree (`PANTHER19.0.sqlite`), anchored to the human `ATG4B` crystal-structure reference sequence (`UniProtKB:Q9Y4P1`, sequence version `2`, `393` aa; free enzyme `PDB:2CY7` and `LC3B`-bound complexes `PDB:2Z0D` / `PDB:2Z0E`).
2. All **67** reviewed `UniProtKB/Swiss-Prot` entries in `PTHR22624-entries.csv` plus the two unreviewed *Drosophila melanogaster* paralogs (`Atg4b` / `CG6194` `UniProtKB:Q9VF80`, SV=2, `668` aa; `Atg4a` / `CG4428` `UniProtKB:Q9VPW2`, SV=1, `411` aa), emitted to `member_architectures.tsv` (`69` rows).
3. Annotated `FT VAR_SEQ` alternative splice isoforms across human `ATG4A` (`Q8WYN0`), `ATG4B` (`Q9Y4P1`), `ATG4C` (`Q96DT6`), `ATG4D` (`Q86TL0`), and *Arabidopsis thaliana* `ATG4B` (`Q9M1Y0`).

---

## 2. Conservation of the Peptidase C54 Catalytic Triad (`Cys74`–`Asp278`–`His280`) and Absence of Natural Pseudoenzymes

In human `ATG4B` (`UniProtKB:Q9Y4P1`, SV=2, `393` aa), catalysis proceeds via a canonical papain-fold cysteine protease triad comprising nucleophile `Cys74` (`70-TGWGCMLRCGQM-81`), polarizing `Asp278`, and general base/acid `His280` (`274-LIYLDPHTTQP-284`), assisted by oxyanion-hole `Tyr54` (`50-LWFTYRKNF-58`), substrate-recognition `Arg229` (`225-LIPLRLGLT-233`), and the Atg8 C-terminal clamp `Trp142` (`138-SIGQWYGPN-146`). In free `ATG4B` (`PDB:2CY7`), the active-site cleft is autoinhibited by the N-terminal tail and the flexible regulatory loop (`256-IGGKPNSAHY-265`, spanning `259-KPNS-262`), which undergoes a large open conformational transition upon `LC3B` binding (`PDB:2Z0D`/`2Z0E`, `PMID:19339990`).

### 2.1 PANTHER 19.0 Reference-Proteome Leaves (`224` total)

- **220 of 224 leaves (`98.2%`, and `100%` of full-length leaves) retain the intact `Cys`–`Asp`–`His` catalytic triad.** No eukaryotic clade or subfamily in `PTHR22624` has evolved into an enzymatically inactive pseudoenzyme.
- All **4** non-intact PANTHER 19.0 leaves are unreviewed partial gene-model fragments truncated at either the N-terminus or C-terminus of the C54 domain:
  - `DICPU|EnsemblGenome=DICPUDRAFT_99299|UniProtKB=F0ZY21` (`465` aa, *Dictyostelium purpureum*): N-terminally truncated across `Tyr54`/`Cys74`, retaining `Trp115` and `Asp276`/`His278`.
  - `DICPU|EnsemblGenome=DICPUDRAFT_85404|UniProtKB=F1A5M2` (`266` aa, *Dictyostelium purpureum*): C-terminally truncated after `Tyr225`/`Cys245`, missing `Trp142`/`Asp278`/`His280`.
  - `MAIZE|EnsemblGenome=Zm00001eb419970|UniProtKB=A0A804RHW1` (`291` aa, *Zea mays*): N-terminally truncated across `Tyr54`/`Cys74`, retaining `Trp68` and `Asp197`/`His199`.
  - `ERYGU|Gene_ORFName=MIMGU_mgv1a011057mg|UniProtKB=A0A022R6T3` (`293` aa, *Erythranthe guttata*): C-terminally truncated after `Tyr172`/`Cys192`/`Trp260`, missing `Asp278`/`His280`.
- Among the **220** triad-intact leaves, oxyanion-hole `Tyr54` is `Tyr` in **219/220** leaves (only feline Ensembl prediction `A0A5F5Y7L8` carries `Gly33`), and substrate-clamp `Trp142` is `Trp` in **211/220** leaves (`95.9%`), including all metazoan (`ATG4A`–`D`, *Drosophila*, *C. elegans*), fungal, and core Viridiplantae orthologs; substitutions at the `Trp142`-equivalent column occur only in divergent unicellular eukaryotes (*Entamoeba histolytica* `C4M5F6`/`C4M7A8`/`C4LYR2`/`C4LTI3`, *Leishmania major* `Q4Q4N3`/`Q4Q7T2`, *Trypanosoma brucei* `Q585P2`, *Monosiga brevicollis* `A9UX30`) and one maize paralog (`A0A804PRF2`).

### 2.2 Reviewed Swiss-Prot Entries (`67` total in `PTHR22624-entries.csv`)

- **66 of 67 reviewed Swiss-Prot entries (`98.5%`) conserve the complete `Cys`–`Asp`–`His` catalytic triad**, including large insertion-bearing fungal and apicomplexan orthologs such as *Cryptococcus deneoformans* `ATG4` (`UniProtKB:P0CQ10`, `1193` aa: `Cys570`, `Trp655`, `Asp789`/`His791`) and *Toxoplasma gondii* `TgAtg4` (`UniProtKB:A0A7J6K805`, `3753` aa: `Cys1187` in `1183-VGWGCTVRA-1191` and `Asp3189`/`His3191` in `3185-LLYLDPHSGIQ-3195`).
- The sole apparent exception in `PTHR22624-entries.csv` is *Komagataella pastoris* `ATG4` / `PAZ8` (`UniProtKB:Q8NJJ3`, SV=1, `533` aa, translated from the 2002 genomic clone `EMBL:AY058220` / `AAL25849.1`), which retains `Tyr77`, `Cys118` (`114-AGWGCMIRT-122`), and `Trp187` (`183-KPGEWFGPS-191`) but diverges immediately after `286-GFQGDYLFY-294` into `295-LIPTFPKKALTFG-307` before snapping back into frame at `375-KLHLSHMDPSMLIGFL-390`. Comparison against the *Komagataella pastoris* ATCC 28485 reference-proteome entry `UniProtKB:A0A1B2JEC3` (`UP000094565`, `531` aa) demonstrates that `AY058220` (`Q8NJJ3`) contains compensating frameshifts spanning ~80 codons and that authentic *K. pastoris* Atg4 restores the canonical `Asp`–`Pro`–`His` dyad (`GFQGDYLFYLDPHLPQ`).

---

## 3. Exact Residue Mapping and Numbering Offsets Across Key Curated Members

| Species / Gene | UniProt (SV, length) | Subfamily | Oxyanion `Tyr` | Catalytic `Cys` (`start-SEQ-end`) | `+4` Pos (`Cys78` eq.) | Clamp `Trp` (`start-SEQ-end`) | Catalytic `Asp`/`His` (`start-SEQ-end`) | N-term `DEVD` | C-term LIR |
|---|---|---|---|---|---|---|---|---|---|
| Human `ATG4B` (anchor) | `Q9Y4P1` (SV=2, 393 aa) | `PTHR22624:SF39` | `Tyr54` (`50-LWFTYRKNF-58`) | `Cys74` (`70-TGWGCMLRCGQM-81`) | `Cys78` | `Trp142` (`138-SIGQWYGPN-146`) | `Asp278` / `His280` (`274-LIYLDPHTTQP-284`) | `-` | `388-FEIL-391` (`383-SEDEDFEILSL-393`) |
| Mouse `Atg4b` | `Q8BGE6` (SV=2, 393 aa) | `PTHR22624:SF39` | `Tyr54` | `Cys74` (`70-TGWGCMLRC-78`) | `Cys78` | `Trp142` (`138-SIGQWYGPN-146`) | `Asp278` / `His280` (`274-LIYLDPHTTQP-284`) | `-` | `388-FEIL-391` |
| Human `ATG4A` | `Q8WYN0` (SV=1, 398 aa) | `PTHR22624:SF35` | `Tyr57` (`53-LWFTYRRKF-61`) | `Cys77` (`73-AGWGCMLRCGQM-84`) | `Cys81` | `Trp145` (`141-SIGEWFGPN-149`) | `Asp279` / `His281` (`275-LIFLDPHTTQT-285`) | `-` | `393-FEIL-396` (`388-DLEEDFEILSV-398`) |
| Human `ATG4C` | `Q96DT6` (SV=1, 458 aa) | `PTHR22624:SF38` | `Tyr91` | `Cys111` (`107-CGWGCTLRT-115`) | `Thr115` | `Trp231` (`227-KAGDWYGPA-235`) | `Asp345` / `His347` (`341-LIYMDPHYCQS-351`) | `7-DEVD-10` | `455-FVLL-458` |
| Human `ATG4D` | `Q86TL0` (SV=1, 474 aa) | `PTHR22624:SF36` | `Tyr124` | `Cys144` (`140-CGWGCMLRS-148`) | `Ser148` | `Trp246` (`242-KAGDWYGPS-250`) | `Asp356` / `His358` (`352-LLYLDPHYCQP-362`) | `60-DEVD-63` | `471-FVFL-474` |
| *Drosophila* `Atg4a` (`CG4428`) | `Q9VPW2` (SV=1, 411 aa) | `PTHR22624:SF49` | `Tyr78` | `Cys98` (`94-KGWGCMLRC-102`) | `Cys102` | `Trp165` (`161-AVGEWLGPN-169`) | `Asp271` / `His273` (`267-VLYLDPHTTQR-277`) | `-` | `-` |
| *Drosophila* `Atg4b` (`CG6194`) | `Q9VF80` (SV=2, 668 aa) | `PTHR22624:SF52` | `Tyr278` | `Cys298` (`294-CGWGCMLRS-302`) | `Ser302` | `Trp373` (`369-KPGDWYGPA-377`) | `Asp510` / `His512` (`506-LIHLDPHYCQE-516`) | `-` | `665-FVLL-668` |
| *C. elegans* `atg-4.1` | `K8ESC5` (SV=1, 481 aa) | `PTHR22624:SF49` | `Tyr92` | `Cys112` (`108-QGWGCMLRC-116`) | `Cys116` | `Trp179` (`175-EVSKWFGPN-183`) | `Asp313` / `His315` (`309-LFYLDPHYCRP-319`) | `-` | `458-FEVL-461` |
| *C. elegans* `atg-4.2` | `Q9U1N6` (SV=1, 521 aa) | `PTHR22624:SF52` | `Tyr183` | `Cys203` (`199-CGWGCMIRT-207`) | `Thr207` | `Trp287` (`283-AVGSWYSPS-291`) | `Asp394` / `His396` (`390-IIYLDPHVAHE-400`) | `-` | `518-FEML-521` |
| *S. cerevisiae* `ATG4` | `P53867` (SV=2, 494 aa) | `PTHR22624:SF49` | `Tyr98` (`94-VNFTYRTRFVPIAR-107`) | `Cys147` (`143-IGWGCMIRT-151`) | `Thr151` | `Trp215` (`211-RPGEWFGPA-219`) | `Asp322` / `His324` (`318-FLHFDPHIPQP-328`) | `-` | `424-YVDI-427` (`422-GDYVDIGA-429`) |
| *A. thaliana* `ATG4A` | `Q8S929` (SV=1, 467 aa) | `PTHR22624:SF49` | `Tyr150` | `Cys170` (`166-VNWGCMIRS-174`) | `Ser174` | `Trp237` (`233-AAGSWVGPY-241`) | `Asp364` / `His366` (`360-GFYLDPHEVQQ-370`) | `-` | `464-WQML-467` |
| *A. thaliana* `ATG4B` | `Q9M1Y0` (SV=1, 477 aa) | `PTHR22624:SF54` | `Tyr153` | `Cys173` (`169-VNWGCMLRS-177`) | `Ser177` | `Trp241` (`237-AAGSWVGPY-245`) | `Asp368` / `His370` (`364-GFYLDPHDVQQ-374`) | `-` | `474-WQLL-477` |

### Key Coordinate Notes
1. **Human `ATG4A` (`Q8WYN0`, `398` aa) vs `ATG4B` (`Q9Y4P1`, `393` aa)**: Although N-terminal residues of `ATG4A` are shifted by `+3` relative to `ATG4B` (`Tyr57` vs `Tyr54`, `Cys77` vs `Cys74`, `Cys81` vs `Cys78`, `Trp145` vs `Trp142`), a 2-residue internal length difference between `Trp145` and the C-terminal half brings `ATG4A`'s catalytic dyad to **`Asp279` and `His281`** (`275-LIFLDPHTTQT-285`), only `+1` relative to `ATG4B` (`Asp278`/`His280`).
2. **Yeast `ATG4` (`P53867`, SV=2, `494` aa) `+12` Legacy Numbering Offset**: Early *S. cerevisiae* `APG4`/`AUT2` papers (`PMID:11038174`) numbered residues on the `506`-aa GenBank translation `CAA93375.1`, which initiated `12` codons upstream of the true start codon later corrected by comparative genomics (`PMID:12748633`, producing `P53867` SV=2, `494` aa). Consequently, the published active-site mutants `Apg4C159S` and `Apg4C159A` (`PMID:11038174`) map to **`Cys147`** (`143-IGWGCMIRT-151`) in canonical `P53867` SV=2.

---

## 4. Subfamily-Specific Regulatory Motifs

1. **Adjacent `+4` Redox Cysteine (`Cys78` in `ATG4B` / `Cys81` in `ATG4A`) vs Intramolecular Disulfide**:
   - Vertebrate `ATG4A` (`PTHR22624:SF35`, `Cys81`) and `ATG4B` (`PTHR22624:SF39`, `Cys78`), together with their metazoan `ATG4A`/`ATG4B`-clade orthologs (*C. elegans* `atg-4.1` `K8ESC5` `Cys116`; *Drosophila* `Atg4a` `Q9VPW2` `Cys102`), conserve a cysteine at `+4` from the catalytic nucleophile (`C-M-L-R-C`). In human `ATG4A` and `ATG4B`, `H2O2`-dependent oxidative modification at `Cys81`/`Cys78` reversibly attenuates Atg8–PE delipidation during starvation (`PMID:17347651`).
   - By contrast, the vertebrate `ATG4C` (`SF38`, `Thr115`) / `ATG4D` (`SF36`, `Ser148`) clade, the ecdysozoan `SF52` clade (*Drosophila* `Atg4b` `Q9VF80` `Ser302`; *C. elegans* `atg-4.2` `Q9U1N6` `Thr207`), fungal `ATG4` (`P53867` `Thr151`), and plant `ATG4A`/`ATG4B` (`Q8S929` `Ser174`, `Q9M1Y0` `Ser177`) carry `Ser` or `Thr` at `+4`. Yeast `Atg4` instead regulates activity via a thioredoxin (`Trx1`/`Trx2`)-reversible disulfide bond between `Cys338` (`334-FVESCHTSK-342`) and `Cys394` (`390-FDVSCSMDD-398`) (`PMID:25483965`).
2. **N-Terminal Caspase-3 Cleavage Motif (`DEVD`)**:
   - Vertebrate `ATG4D` (`PTHR22624:SF36`, `60-DEVD-63` in `Q86TL0`) and `ATG4C` (`PTHR22624:SF38`, `7-DEVD-10` in `Q96DT6`) carry an N-terminal `DEVD` motif upstream of the C54 catalytic core; caspase-3 cleavage of latent `ATG4D` after `Asp63` relieves N-terminal autoinhibition to unmask strong `GABARAPL1` processing/delipidation activity (`PMID:19549723`).
   - Neither `ATG4A` (`SF35`) nor `ATG4B` (`SF39`), nor invertebrate/fungal/plant orthologs, contains an N-terminal `DEVD` motif; instead, `ATG4B` and `ATG4A` are constitutively active in the cytosol (`ATG4B` broadly across `LC3A`/`B`/`C` and `GABARAP`/`L1`/`L2`; `ATG4A` preferentially toward the `GABARAP` subfamily, especially `GABARAPL2`/`GATE-16`, `PMID:21177865`) and are tuned by C-terminal phosphorylation (`ULK1` at `Ser316` in `312-ELDPSIAVG-320`, `PMID:28821708`; `MST4` at `Ser383` and `Ser392` in `383-SEDEDFEILSL-393`, `PMID:29232556`).
3. **C-Terminal LIR Motif (`[WFY]xx[LIV]`)**:
   - A C-terminal LC3-interacting region (LIR) that stabilizes Atg8 substrate engagement and maintains cellular GABARAP/LC3 pools (`PMID:28287329`; `PMID:28330855`) is present across human `ATG4B` (`388-FEIL-391`), `ATG4A` (`393-FEIL-396`), `ATG4C` (`455-FVLL-458`), and `ATG4D` (`471-FVFL-474`), with candidate extreme-C-terminal `[WFY]xx[LIV]` matches in *Drosophila* `Atg4b` (`665-FVLL-668`), *C. elegans* `atg-4.1` (`458-FEVL-461`) and `atg-4.2` (`518-FEML-521`), and *Arabidopsis* `ATG4A` (`464-WQML-467`) and `ATG4B` (`474-WQLL-477`). *S. cerevisiae* `ATG4` carries an experimentally validated internal C-tail cLIR (`424-YVDI-427` in `422-GDYVDIGA-429`, located 67 aa upstream of the C-terminus and retrieved via an explicit motif allowlist in `survey_pthr22624.py` rather than the 25-aa tail regex, complemented by the N-terminal APEAR Atg8-PE-binding site `102-FVPI-105` in `94-VNFTYRTRFVPIAR-107`; `PMID:28287329`, `PMID:28330855`). Note that unvalidated `[WFY]xx[LIV]` hits in a 25-aa window are sequence candidates rather than standalone proof of LIR function.

---

## 5. Alternative Splice Isoforms Disrupting Catalytic Residues or the C-Terminal LIR

Several UniProt `VAR_SEQ` splice isoforms in human `ATG4B`, human `ATG4A`, human `ATG4D`, and *Arabidopsis* `ATG4B` delete essential active-site or LIR segments:

- **Human `ATG4B` (`UniProtKB:Q9Y4P1`, 5 named isoforms)**:
  - `Q9Y4P1-1` (`393` aa, canonical): Intact `Tyr54`, `Cys74`–`Asp278`–`His280`, `Trp142`, and C-terminal LIR `388-FEIL-391`.
  - `Q9Y4P1-2` (`VSP_013029` N-terminal extension + `VSP_013034` replacing `370..393 -> GESCQVQILLM`) and `Q9Y4P1-6` (`VSP_013034` replacing `370..393 -> GESCQVQILLM`): Retain the `Cys74`–`Asp278`–`His280` catalytic triad, `Tyr54`, and `Trp142`, but **lack the C-terminal LIR (`388-FEIL-391`) and phospho-regulatory `Ser383`/`Ser392`**.
  - `Q9Y4P1-3` (`VSP_013028` missing `1..74`, `VSP_013031` replacing `321..354`, `VSP_013032` missing `355..393`) and `Q9Y4P1-4` (`VSP_013028` missing `1..74`, `VSP_013033` `369 L -> LGESCQVQVGSLG`): **Catalytically inactive** due to deletion of residues `1..74` encompassing oxyanion-hole `Tyr54` and nucleophile `Cys74` (with `Q9Y4P1-3` additionally lacking the C-terminal LIR).
- **Human `ATG4A` (`UniProtKB:Q8WYN0`, 4 named isoforms)**:
  - `Q8WYN0-1` (`398` aa, canonical): Intact `Tyr57`, `Cys77`–`Asp279`–`His281`, `Trp145`, and C-terminal LIR `393-FEIL-396`.
  - `Q8WYN0-2` (`VSP_013025` missing `211..272`): Deletes `62` residues of the core C54 fold including `Arg229`-equivalent substrate-binding determinants and the active-site regulatory loop immediately preceding `Asp279`/`His281`.
  - `Q8WYN0-3` (`VSP_025902` missing `1..77`): **Catalytically inactive**, lacking both oxyanion-hole `Tyr57` and catalytic nucleophile `Cys77`.
  - `Q8WYN0-5` (named isoform 4; `VSP_030499` missing `41..64`): Deletes oxyanion-hole `Tyr57` (`53-LWFTYRRKF-61`).
- **Human `ATG4D` (`UniProtKB:Q86TL0`, 2 named isoforms)**:
  - `Q86TL0-2` (`VSP_056671` missing `1..333`): **Catalytically inactive**, lacking `Tyr124`, `Cys144`, and `Trp246`.
- ***Arabidopsis thaliana* `ATG4B` (`UniProtKB:Q9M1Y0`, 2 named isoforms)**:
  - `Q9M1Y0-2` (`VSP_025233` missing `1..86`, `VSP_025234` replacing `329..353`, `VSP_025235` missing `354..477`): **Catalytically inactive**, lacking `Asp368`, `His370`, and C-terminal LIR `474-WQLL-477`.
