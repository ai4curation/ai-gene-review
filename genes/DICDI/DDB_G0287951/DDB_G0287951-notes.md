# Curation Notes: Dictyostelium discoideum DDB_G0287951 (`UniProtKB:Q54JM6`)

## Literature Search Receipt
- Queries checked across cached corpus, UniProtKB (`Q54JM6`), and PubMed/Europe PMC metadata: `"DDB_G0287951"`, `"DDB0219027"`, `"Q54JM6"`, and `("Dictyostelium" AND ("Sgf11" OR "ATXN7L3" OR "SCA7"))`.
- UniProt `Q54JM6` cites only the *Dictyostelium discoideum* chromosome 2 sequencing paper (`PMID:12097910`) and whole-genome paper (`PMID:15875012`) (`PE = 4: Predicted`).
- Result: no publication names, purifies, assays or mutates Dictyostelium DDB_G0287951 (Q54JM6) beyond the chromosome and genome sequencing reports.

## Resolution of PANTHER 19.0 MSA Alignment Artifact (`PTHR46367-bioinformatics/`)
- In `DDB_G0287951-phylo.yaml`, PANTHER 19.0 reports only `14.2%` MSA identity to human `Q14CW9` (`alignment: 1447 aa; 44.3% gap`), raising a potential domain-loss question at first glance.
- Full-sequence motif analysis in `interpro/panther/PTHR46367/PTHR46367-bioinformatics/survey.tsv` and `RESULTS.md` demonstrates that this low identity is an artifact of an uncharacterized 1,079-residue N-terminal Asn/Gln/Ser-rich low-complexity extension (`1..1079`, typical of *Dictyostelium* nuclear proteins) that shifts the homologous DUBm region out of the PANTHER 19.0 MSA columns.
- Within its C-terminal 368 residues (`1080..1447`), `Q54JM6` preserves every defining functional element of the `PTHR46367` Sgf11/ATXN7L3 family (matching the sister social amoeba *Dictyostelium purpureum* `F0ZIF9`, 1,144 aa):
  1. Conserved `1127:PGLDIFG` Sgf73/ATXN7-linker motif.
  2. Intact `ZnF-Sgf11` C2HC zinc finger at `Cys1145`, `Cys1148`, `His1160`, `Cys1164` (`1145-1164:CIKCNGSVISSRYAPHLEKC`) retaining two of the three basic acidic-patch-contacting positions (`Arg1156` and `Lys1163`, aligned to yeast `Arg84`/`Arg91`, with `Gly1150` at the yeast `Arg78` position; `GO:0031491` `nucleosome binding` is therefore withheld under the family's `RESIDUE_DETERMINED` rule pending direct binding assays).
  3. Intact C-terminal `SCA7` atypical C3H zinc finger at `Cys1315`, `Cys1326`, `Cys1332`, `His1335` (`1315-1335:CGVVSNNTGKMCTKTLKCPQH`), confirming that the dual `ZnF-Sgf11` + `SCA7` architecture was already present in the Unikont/Amorphean ancestor (`PTN002309338`) prior to the Amoebozoa-Opisthokonta split.

## Existing Annotation Decisions (9 GOA Rows)
- **3 `ND` Rows (`GO:0003674` `molecular_function`, `GO:0005575` `cellular_component`, `GO:0008150` `biological_process`, `GO_REF:0000015`)**:
  - `ACCEPT` with `nd_case: INFERABLE`. Under GO evidence-code guidelines (`projects/NO_DATA.md`), dictyBase's `ND` annotations accurately record that zero species-specific experimental literature exists on `DDB_G0287951` in *D. discoideum*, while `IBA` and `IEA` inferences are not species-specific literature and do not render `ND` stale; `nd_case: INFERABLE` reflects that the core SAGA DUBm functions are defensibly inferred by the accepted phylogenetic (`IBA`) and sequence-feature (`IEA`) annotations.
- **5 `IBA` Rows (`PTN002309338`) + 1 `IEA` Row**:
  - `GO:0000124` (`SAGA complex`, `IBA`), `GO:0071819` (`DUBm complex`, `IBA`), `GO:0003713` (`transcription coactivator activity`, `IBA`), `GO:0006357` (`regulation of transcription by RNA polymerase II`, `IBA`), `GO:0045893` (`positive regulation of DNA-templated transcription`, `IBA`), and `GO:0005634` (`nucleus`, `IEA` `SL-0191`) -> all `ACCEPT`, supported by full C-terminal conservation of `PGLDIFG`, `ZnF-Sgf11`, and `SCA7` (`survey.tsv`).
- **Residual Biology Knowledge Gap**:
  - Recorded as `RESIDUAL_SUBGAP` (`BIOLOGY`, `OPEN`) for the uncharacterized 1,079-residue N-terminal low-complexity region (`1..1079`) and whether *D. discoideum* `DDB_G0287951` forms only canonical SAGA DUBm or also SAGA-independent DUB complexes in vivo.
