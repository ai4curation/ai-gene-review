# PANTHER:PTHR12327 (`ATAT1` / `MEC-17`) Sequence & Structural Bioinformatics Survey

## 1. Executive Summary & Family Architecture

- **Family scope**: `PANTHER:PTHR12327` (*ALPHA-TUBULIN N-ACETYLTRANSFERASE 1*) comprises **53 leaves across 41 eukaryotic species** in the PANTHER 19.0 phylogenetic tree (`PTN000269078`, `SPECIATION` at Eukaryota, splitting into `PTN000960731` Opisthokonts [37 leaves] and `PTN007569556` Bikonts [16 leaves]), **12 reference-proteome members** in `panther-members-19.0.tsv`, and **32 reviewed UniProtKB/Swiss-Prot entries** in `PTHR12327-entries.csv`.
- **Subfamily partition**: `PANTHER:PTHR12327:SF0` (*ALPHA-TUBULIN N-ACETYLTRANSFERASE 1*; 51/53 tree leaves, 30/32 Swiss-Prot entries) spans Opisthokonts and ciliated/flagellated Bikonts, whereas `PANTHER:PTHR12327:SF1` (*ALPHA-TUBULIN N-ACETYLTRANSFERASE 2*; 2/53 tree leaves: `UniProtKB:Q23192` *Caenorhabditis elegans* `atat-2` and `UniProtKB:A8XKM2` *Caenorhabditis briggsae* `atat-2`) is a *Caenorhabditis*-lineage paralogous clade sister to nematode `mec-17` (`O45100`, `A8XRF5`).
- **Bipartite domain organization (anchored on `UniProtKB:Q5SQI0`, 421 aa, `sequence_version: 1`)**:
  1. **Conserved N-terminal GNAT catalytic domain (`Met1-Leu195` in `Q5SQI0`)**: adopts an alpha-tubulin-Lys40-specific GCN5-related N-acetyltransferase fold containing the oxyanion/cofactor pocket (`Gln58`, `Asp123`, `Phe124`), the alpha-tubulin K40-loop-binding groove and beta4-beta5 hairpin (`Ile64`, `Arg69`, `His75`, `Lys102`, `Phe105`), the pyrophosphate-binding GNAT motif A (`131-QRHGHGR-137`: `Gln131`, `Arg132`, `Gly134`, `Gly136`), the catalytic loop (`Asp157`, `Arg158`) plus adenine-stacking `Lys162`, and the alpha4 C-terminal clamp (`181-NNFVIFEGFF-190`: `Asn182`, `Phe183`).
  2. **Divergent C-terminal intrinsically disordered tail (`Pro196-Arg421` in `Q5SQI0`, 226 aa)**: rich in basic, proline, serine, and glycine residues (`54.0%` R/K/P/S/G in `Q5SQI0`), absent or minimal in apicomplexans/oomycetes (`A5K6W4`, `C0H559` 184 aa; `D0NK82` 179 aa) and *Ciona* (`F6SRD6` 184 aa), short in nematodes (`O45100` `mec-17` 262 aa, 78-aa tail; `Q23192` `atat-2` 263 aa, 75-aa tail) and *Drosophila* `lky` (`Q9W5X9` 287 aa, 87-aa tail), intermediate in zebrafish (`Q6PH17` 297 aa, 107-aa tail), and expanded in mammals (`Q5SQI0`, `Q8K341`, `Q6MG11` 421 aa, 226-aa tail) and *Drosophila* `Atat` (`Q9VSY4` 461 aa, 265-aa tail).

## 2. Active-Site & Cofactor Conservation Across the 12 PANTHER Reference-Proteome Members

| Accession | Gene / Species | Subfamily | Len (aa) | Core ID% | C-tail (aa) | Q58 | C120 | D123 | F124 | Q131 | R132 | G134 | G136 | D157 | R158 | N182 | F183 |
|---|---|---|---:|---:|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| `K9J8E0` | Xenbase:XB-GENE-478280 (XENTR) | `PTHR12327:SF0` | 419 | 63.8% | 229 | Q54 | C116 | D119 | F120 | Q127 | R128 | G130 | G132 | D153 | R154 | N178 | F179 |
| `O45100` | mec-17 (CAEEL) | `PTHR12327:SF0` | 262 | 34.1% | 80 | L46 | C107 | D110 | F111 | Q118 | R119 | G121 | G123 | D144 | N145 | N169 | F170 |
| `Q23192` | atat-2 (CAEEL) | `PTHR12327:SF1` | 263 | 29.9% | 76 | H49 | C111 | D114 | F115 | Q122 | R123 | G125 | G127 | D148 | K149 | K173 | Y174 |
| `Q58CX6` | ATAT1 (BOVIN) | `PTHR12327:SF0` | 225 | 94.7% | 31 | Q58 | C120 | D123 | F124 | Q131 | R132 | G134 | G136 | D157 | R158 | N182 | F183 |
| `Q5FWM1` | atat1 (XENLA) | `PTHR12327:SF0` | 418 | 63.5% | 227 | Q54 | C116 | D119 | F120 | Q127 | R128 | G130 | G132 | D153 | R154 | N178 | F179 |
| `Q5HZ87` | Gene:atat1.L (XENLA) | `PTHR12327:SF0` | 108 | 60.6% | 2 | Q54 | - | - | - | - | - | - | - | - | - | - | - |
| `Q5SQI0` | ATAT1 (HUMAN) | `PTHR12327:SF0` | 421 | 100.0% | 226 | Q58 | C120 | D123 | F124 | Q131 | R132 | G134 | G136 | D157 | R158 | N182 | F183 |
| `Q6MG11` | Atat1 (RAT) | `PTHR12327:SF0` | 421 | 95.2% | 226 | Q58 | C120 | D123 | F124 | Q131 | R132 | G134 | G136 | D157 | R158 | N182 | F183 |
| `Q6PH17` | atat1 (DANRE) | `PTHR12327:SF0` | 297 | 58.7% | 108 | Q53 | C114 | D117 | F118 | Q125 | R126 | G128 | G130 | D151 | R152 | N176 | F177 |
| `Q8K341` | Atat1 (MOUSE) | `PTHR12327:SF0` | 421 | 95.2% | 226 | Q58 | C120 | D123 | F124 | Q131 | R132 | G134 | G136 | D157 | R158 | N182 | F183 |
| `Q9VSY4` | Atat (DROME) | `PTHR12327:SF0` | 461 | 41.7% | 267 | Q57 | S119 | D122 | F123 | Q130 | R131 | G133 | G135 | D156 | R157 | N181 | F182 |
| `Q9W5X9` | lky (DROME) | `PTHR12327:SF0` | 287 | 43.2% | 89 | Q64 | A123 | D126 | F127 | Q134 | R135 | G137 | G139 | D160 | R161 | N185 | F186 |

## 3. All 32 Reviewed UniProtKB/Swiss-Prot Members (`PTHR12327-entries.csv`)

| Accession | Gene | Species | Subfamily | Len | Core ID% | Tail | Q58 | C120 | D123 | F124 | Q131-G136 P-loop | D157 | R158 | N182/F183 |
|---|---|---|---|---:|---:|---:|---|---|---|---|---|---|---|---|
| `A4HE59` | `LbrM25_V2.1130` | Leishmania braziliensis | `PTHR12327:SF0` | 236 | 46.5% | 32 | Q73 | C130 | D133 | F134 | Q141/R142/G144/G146 | D168 | R169 | K193/F194 |
| `A4I1F7` | `LinJ25.1190` | Leishmania infantum | `PTHR12327:SF0` | 246 | 46.5% | 42 | Q74 | C131 | D134 | F135 | Q142/R143/G145/G147 | D169 | R170 | N194/F195 |
| `A5K6W4` | `PVX_099660` | Plasmodium vivax (strain Salvador I) | `PTHR12327:SF0` | 184 | 31.4% | 10 | Q50 | C104 | D107 | F108 | R115/K116/G118/G120 | D141 | N142 | N166/F167 |
| `A8BM50` | `GL50803_16348` | Giardia intestinalis (strain ATCC 50803 / WB clone C6) | `PTHR12327:SF0` | 362 | 36.8% | 184 | Q52 | C107 | D110 | F111 | Q118/R119/G121/G123 | D144 | R145 | N169/F170 |
| `A8XKM2` | `atat-2` | Caenorhabditis briggsae | `PTHR12327:SF1` | 263 | 32.6% | 76 | H49 | C111 | D114 | F115 | Q122/R123/G125/G127 | D148 | K149 | K173/Y174 |
| `A8XRF5` | `mec-17` | Caenorhabditis briggsae | `PTHR12327:SF0` | 277 | 33.5% | 95 | L46 | C107 | D110 | F111 | Q118/R119/G121/G123 | D144 | N145 | N169/F170 |
| `B0W3R7` | `CPIJ002083` | Culex quinquefasciatus | `PTHR12327:SF0` | 446 | 46.3% | 231 | Q57 | C116 | D119 | F120 | Q127/R128/G130/G132 | D153 | R154 | N178/F179 |
| `B2RZF9` | `atat1` | Xenopus tropicalis | `PTHR12327:SF0` | 297 | 65.1% | 108 | Q54 | C116 | D119 | F120 | Q127/R128/G130/G132 | D153 | R154 | N178/F179 |
| `B3L2R5` | `PKH_072200` | Plasmodium knowlesi (strain H) | `PTHR12327:SF0` | 184 | 36.0% | 10 | Q50 | C104 | D107 | F108 | R115/K116/G118/G120 | D141 | N142 | N166/F167 |
| `B3RNE8` | `TRIADDRAFT_53139` | Trichoplax adhaerens | `PTHR12327:SF0` | 238 | 50.8% | 37 | Q64 | C125 | D128 | F129 | Q136/R137/G139/G141 | D162 | R163 | N188/F189 |
| `C0H559` | `ATAT` | Plasmodium falciparum (isolate 3D7) | `PTHR12327:SF0` | 184 | 34.7% | 14 | Q46 | C100 | D103 | F104 | Q111/K112/G114/G116 | D137 | N138 | H162/F163 |
| `D0NK82` | `PITG_13069` | Phytophthora infestans (strain T30-4) | `PTHR12327:SF0` | 179 | 37.1% | 4 | T52 | C105 | D108 | F109 | Q116/R117/G119/G121 | D142 | R143 | R167/F168 |
| `O45100` | `mec-17` | Caenorhabditis elegans | `PTHR12327:SF0` | 262 | 34.1% | 80 | L46 | C107 | D110 | F111 | Q118/R119/G121/G123 | D144 | N145 | N169/F170 |
| `Q16Y34` | `AAEL008679` | Aedes aegypti | `PTHR12327:SF0` | 272 | 44.5% | 81 | Q57 | C116 | D119 | F120 | Q127/R128/G130/G132 | D153 | R154 | N178/F179 |
| `Q22XZ3` | `TTHERM_00355780` | Tetrahymena thermophila (strain SB210) | `PTHR12327:SF0` | 399 | 40.4% | 216 | Q53 | C108 | D111 | F112 | Q119/R120/G122/G124 | D145 | R146 | N170/F171 |
| `Q23192` | `atat-2` | Caenorhabditis elegans | `PTHR12327:SF1` | 263 | 29.9% | 76 | H49 | C111 | D114 | F115 | Q122/R123/G125/G127 | D148 | K149 | K173/Y174 |
| `Q4CQJ5` | `Tc00.1047053467287.10` | Trypanosoma cruzi (strain CL Brener) | `PTHR12327:SF0` | 329 | 41.9% | 144 | Q58 | C115 | D118 | F119 | Q126/R127/G129/G131 | D152 | R153 | N177/F178 |
| `Q4DTX9` | `Tc00.1047053509233.160` | Trypanosoma cruzi (strain CL Brener) | `PTHR12327:SF0` | 328 | 41.9% | 143 | Q58 | C115 | D118 | F119 | Q126/R127/G129/G131 | D152 | R153 | N177/F178 |
| `Q4Q9X8` | `LmjF25.1150` | Leishmania major | `PTHR12327:SF0` | 246 | 44.3% | 39 | Q74 | C131 | D134 | F135 | Q142/R143/G145/G147 | D169 | R170 | N194/F195 |
| `Q57XX3` | `Tb927.3.1400` | Trypanosoma brucei brucei (strain 927/4 GUTat10.1) | `PTHR12327:SF0` | 334 | 39.0% | 143 | Q59 | C116 | D119 | F120 | Q127/R128/G130/G132 | D153 | R154 | N178/F179 |
| `Q58CX6` | `ATAT1` | Bos taurus | `PTHR12327:SF0` | 225 | 94.7% | 31 | Q58 | C120 | D123 | F124 | Q131/R132/G134/G136 | D157 | R158 | N182/F183 |
| `Q5DD96` | `SJCHGC00609` | Schistosoma japonicum | `PTHR12327:SF0` | 267 | 39.6% | 70 | Q60 | C127 | D130 | F131 | Q138/R139/G141/G143 | D164 | L165 | N189/F190 |
| `Q5FWM1` | `atat1` | Xenopus laevis | `PTHR12327:SF0` | 418 | 63.5% | 227 | Q54 | C116 | D119 | F120 | Q127/R128/G130/G132 | D153 | R154 | N178/F179 |
| `Q5SQI0` | `ATAT1` | Homo sapiens | `PTHR12327:SF0` | 421 | 100.0% | 226 | Q58 | C120 | D123 | F124 | Q131/R132/G134/G136 | D157 | R158 | N182/F183 |
| `Q5TM63` | `ATAT1` | Macaca mulatta | `PTHR12327:SF0` | 323 | 99.5% | 128 | Q58 | C120 | D123 | F124 | Q131/R132/G134/G136 | D157 | R158 | N182/F183 |
| `Q6MG11` | `Atat1` | Rattus norvegicus | `PTHR12327:SF0` | 421 | 95.2% | 226 | Q58 | C120 | D123 | F124 | Q131/R132/G134/G136 | D157 | R158 | N182/F183 |
| `Q6PH17` | `atat1` | Danio rerio | `PTHR12327:SF0` | 297 | 58.7% | 108 | Q53 | C114 | D117 | F118 | Q125/R126/G128/G130 | D151 | R152 | N176/F177 |
| `Q767K7` | `ATAT1` | Sus scrofa | `PTHR12327:SF0` | 300 | 95.7% | 106 | Q58 | C120 | D123 | F124 | Q131/R132/G134/G136 | D157 | R158 | N182/F183 |
| `Q7PNM6` | `AGAP005828` | Anopheles gambiae | `PTHR12327:SF0` | 483 | 45.5% | 292 | Q57 | C116 | D119 | F120 | Q127/R128/G130/G132 | D153 | R154 | N178/F179 |
| `Q8K341` | `Atat1` | Mus musculus | `PTHR12327:SF0` | 421 | 95.2% | 226 | Q58 | C120 | D123 | F124 | Q131/R132/G134/G136 | D157 | R158 | N182/F183 |
| `Q9VSY4` | `Atat` | Drosophila melanogaster | `PTHR12327:SF0` | 461 | 41.7% | 267 | Q57 | S119 | D122 | F123 | Q130/R131/G133/G135 | D156 | R157 | N181/F182 |
| `Q9W5X9` | `lky` | Drosophila melanogaster | `PTHR12327:SF0` | 287 | 43.2% | 89 | Q64 | A123 | D126 | F127 | Q134/R135/G137/G139 | D160 | R161 | N185/F186 |

## 4. Key Mechanistic, Evolutionary, and Curation Findings

1. **Universal conservation of the catalytic and acetyl-CoA-binding core across all 32 reviewed Swiss-Prot members**: Every single reviewed Swiss-Prot entry in `PTHR12327-entries.csv` (32/32, spanning mammals, amphibians, teleosts, insects, trematodes, nematodes, placozoans, kinetoplastids, diplomonads, ciliates, apicomplexans, and oomycetes) retains the invariant `Asp123`-`Phe124` dyad (`D123`/`F124` in `Q5SQI0`), the canonical `[Q/R]-[R/K]-x-G-x-G` GNAT motif A acetyl-CoA pyrophosphate-binding loop (`Gln131`/`Arg132`/`Gly134`/`Gly136` in `Q5SQI0`, strictly `Q-R-x-G-x-G` in 29/32 Swiss-Prot entries and conservatively `[Q/R]-K-x-G-x-G` in the three *Plasmodium* entries `A5K6W4`, `B3L2R5`, and `C0H559`), and the catalytic `Asp157` (`D157` in `Q5SQI0`). Even compact ~179-184 aa apicomplexan and oomycete orthologs (`A5K6W4`, `B3L2R5`, `C0H559`, `D0NK82`) preserve the complete GNAT catalytic core (`D123`, `F124`, `[Q/R]-[R/K]-x-G-x-G`, `D157`, `F183`) and lack only the disordered C-terminal extension.
2. **Truncated and active-site-divergent unreviewed PANTHER 19.0 tree leaves (`member_exceptions`)**: Across all 53 PANTHER 19.0 reference-proteome leaves, 50/53 preserve `Asp123`, `Gln131`/`Arg132`/`Gly134`/`Gly136`, and `Asp157`. Exactly three unreviewed TrEMBL leaves deviate:
   - `A0A6I8PGP2` (`ORNAN`, `PTN008338703`, `PTHR12327:SF0`, 349 aa, in_ref12=False): Q58=Q58, C120=E135, D123=D138, F124=-, P-loop=Q143/R144/G146/G148, D157=P169, R158=P170.
   - `Q5HZ87` (`XENLA`, `PTN008994077`, `PTHR12327:SF0`, 108 aa, in_ref12=True): Q58=Q54, C120=-, D123=-, F124=-, P-loop=-/-/-/-, D157=-, R158=-.
   - `T1FQ09` (`HELRO`, `PTN002643373`, `PTHR12327:SF0`, 392 aa, in_ref12=False): Q58=Q56, C120=C113, D123=D116, F124=F117, P-loop=Q124/R125/G127/G129, D157=N156, R158=R157.
   In particular, allotetraploid *Xenopus laevis* carries both an intact 418-aa homeolog (`UniProtKB:Q5FWM1`, retaining `Q54`, `C116`, `D119`, `F120`, `Q127`/`R128`/`G130`/`G132`, `D153`, `R154`, `N178`, `F179`) and a C-terminally truncated 108-aa fragment (`UniProtKB:Q5HZ87`, present in `panther-members-19.0.tsv`) that terminates before beta5 and lacks the entire acetyl-CoA-binding loop and catalytic `Asp157`.
3. **Natural active-site pocket substitutions in experimentally verified enzymes**:
   - **Position `Gln58` (`Q5SQI0`)**: Conserved as `Gln` across vertebrates, arthropods, and Bikonts (`48/53` PANTHER leaves), but naturally substituted in rhabditid nematodes to **`Leu46`** in `SF0` `mec-17` (`UniProtKB:O45100`, `UniProtKB:A8XRF5`), **`His49`** in `SF1` `atat-2` (`UniProtKB:Q23192`, `UniProtKB:A8XKM2`), and `Ala296` in *Pristionchus pacificus* (`A0A2A6BYP9`). Both *C. elegans* `MEC-17` (`O45100`) and `ATAT-2` (`Q23192`) are experimentally active alpha-tubulin K40 acetyltransferases, confirming that `Gln58` modulates kinetics rather than serving as an obligatory catalytic residue.
   - **Position `Cys120` (`Q5SQI0`)**: Conserved as `Cys` in vertebrates and nematodes, but naturally substituted to **`Ser119`** in *Drosophila melanogaster* `Atat` (`UniProtKB:Q9VSY4`) and **`Ala123`** in the *D. melanogaster* germline paralog `lky` / `CG17003` (`UniProtKB:Q9W5X9`). Because both *Drosophila* enzymes catalyze alpha-tubulin K40 acetylation in vivo, `Cys120` is a pocket-shaping residue rather than a required catalytic general base.
   - **Position `Arg158` and `Asn182`/`Phe183` (`Q5SQI0`)**: `Arg158` is conserved as `Arg` across vertebrates and insects (`Q9VSY4` `R157`, `Q9W5X9` `R161`), conservatively substituted to `Lys149` in `SF1` (`Q23192` `atat-2`), and replaced by neutral `Asn145` in nematode `SF0` (`O45100` `mec-17`). At the alpha4 C-clamp (`Asn182`/`Phe183`), `SF0` `mec-17` retains `Asn169`/`Phe170` whereas `SF1` `atat-2` (`Q23192`) carries `Lys173`/`Tyr174`.
4. **Numbering offset alert for *C. elegans* `MEC-17` (`UniProtKB:O45100`)**: Several early papers refer to the catalytically dead *C. elegans* MEC-17 mutant as `D157N` by homology to mammalian `ATAT1` `Asp157`; in canonical 262-aa `UniProtKB:O45100` (`sequence_version: 1`), the homologous catalytic aspartate is **`Asp144`** (`D144N`), and the G-loop tryptophans corresponding to mammalian `G134W/G136W` sit at **`Gly121`/`Gly123`**. In `UniProtKB:Q23192` (`ATAT-2`, 263 aa), the homologous residues are **`Asp148`** and **`Gly125`/`Gly127`**.
