# PTHR16551 (AGOUTI RELATED): Inhibitor Cystine Knot (ICK) Architecture, Pharmacophore Loop, and Subfamily Divergence Survey

## Methods and Reproducibility

`member_survey.py` dynamically discovers all PANTHER 19.0 `PTHR16551` accessions (zero hardcoded member dictionaries) from the union of:
1. `interpro/panther/PTHR16551/PTHR16551-entries.csv` (48 reviewed Swiss-Prot entries),
2. `.cache/panther/panther-members-19.0.tsv` (when present), and
3. `.cache/panther_trees/19.0/PTHR16551.json.gz` or live PANTHER 19.0 `treeinfo` API fallback (45 reference-proteome tree leaves across 20 bony-vertebrate species).

It reads committed `genes/*/*/*-uniprot.txt` records first, caches remaining active UniProtKB flatfiles in `.cache/uniprot_txt/` (and sequence/version pairs in `.cache/uniprot_seq/`), and writes `member_architectures.tsv`. Run from the repository root:

```bash
uv run python interpro/panther/PTHR16551/PTHR16551-bioinformatics/member_survey.py
```

## Summary of Findings (`member_architectures.tsv`)

Across the **78 dynamically discovered accessions** (`53` `PTHR16551:SF1`, `21` `PTHR16551:SF4`, `4` `PTHR16551:SF5`), **75 are active UniProtKB entries** (`48` reviewed Swiss-Prot, `27` unreviewed TrEMBL) and `3` are retired TrEMBL accessions (`A0A2I2UIB8`, `A0A2I2UFI3`, `D2CNK1`) retained in PANTHER 19.0 reference proteomes.

1. **Family-Wide Conservation of the 10-Cysteine Inhibitor Cystine Knot (`ICK`) Fold (`74/75` active entries, `98.7%`)**:
   - All active vertebrate paracrine and neuroendocrine members carry the `IPR007733` / `IPR027300` / `IPR036836` C-terminal Agouti ICK domain containing **10 conserved cysteines that form 5 disulfide bonds**:
     - Human `ASIP` (`UniProtKB:P42127`, `SV=1`, 132 aa; signal peptide `1..22`, secreted chain `23..132`, `110 aa`): `ICK` span `93..132` (`Cys93-Cys108`, `Cys100-Cys114`, `Cys107-Cys125`, `Cys111-Cys132`, `Cys116-Cys123`; `PDB:1Y7J`, `PDB:2KZA`).
     - Human `AGRP` (`UniProtKB:O00253`, `SV=1`, 132 aa; signal peptide `1..20`, propeptide `21..82`, secreted mature peptide `83..132`, `50 aa`): `ICK` span `87..129` (`Cys87-Cys102`, `Cys94-Cys108`, `Cys101-Cys119`, `Cys105-Cys129`, `Cys110-Cys117`; `PDB:1HYK`).
     - Mouse `Asip` (`UniProtKB:Q03288`, `SV=2`, 131 aa) and rat `Asip` (`UniProtKB:Q99JA2`, `SV=1`, 131 aa): signal peptide `1..22`, secreted chain `23..131` (`109 aa`), `ICK` span `92..131` with all `10` cysteines (`92-107`, `99-113`, `106-124`, `110-131`, `115-122`).
     - Mouse `Agrp` (`UniProtKB:P56473`, `SV=1`, 131 aa): signal peptide `1..20`, propeptide `21..81`, mature peptide `82..131` (`50 aa`), `ICK` span `86..128` with all `10` cysteines (`86-101`, `93-107`, `100-118`, `104-128`, `109-116`).
     - Zebrafish `asip2b` / `AgRP2` (`UniProtKB:J3JQX9`, `SV=1`, 136 aa, `PTHR16551:SF5`): signal peptide `1..22`, secreted chain `23..136` (`114 aa`), `ICK` span `94..132` with **all `10` canonical cysteines intact** (`Cys94`, `Cys101`, `Cys107`, `Cys108`, `Cys111`, `Cys114`, `Cys116`, `Cys123`, `Cys125`, `Cys132`). All four `SF5` members (`J3JQX9`, `J3A6D1`, `A0A3B3HFH2`, `J3AMA0`) carry a **5-residue `Cys II–Cys III` spacer** (`cys2_cys3_spacer=5`, `SSLTP` at `102..106` in `J3JQX9`) rather than 6 residues, explaining why PROSITE pattern `PS60024` (`C-x(6)-C-x(6)-C-C`) emits a false `PRU00494` residue-loss caution on `J3JQX9-uniprot.txt` despite full disulfide conservation.
   - The **sole degenerate member** across all 75 active entries is unreviewed *Xenopus laevis* allotetraploid paralog `UniProtKB:A0A1L8EU36` (`LOC121398138`, `PTHR16551:SF1`, 124 aa), which retains only `9/10` cysteines and substitutes the essential active-loop arginine with glutamine (`Q109/L110/F111`, `QLF`).

2. **Active-Loop Melanocortin-Receptor-Binding Pharmacophore (`Arg-Phe-Phe` / `Arg-Leu-Phe`) and C-Terminal Loop Selectivity**:
   - Immediately following `Cys VII` (`Cys110` in `O00253`; `Cys116` in `P42127` and `J3JQX9`; `Cys115` in `Q03288` and `Q99JA2`), the 6-residue active loop (`Cys VII–x(6)–Cys VIII`) presents the competitive melanocortin-receptor pore-occluding tripeptide:
     - **`PTHR16551:SF4` (`AGOUTI-RELATED PROTEIN`, `19/19` active = `100%` `RFF`)**: `R111/F112/F113 (RFF)` in human `O00253`, `R110/F111/F112 (RFF)` in mouse `P56473`, `R107/F108/F109 (RFF)` in rat `F1MAG1`, and `R113/F114/F115 (RFF)` in bovine `P56413`. Eutherian `SF4` orthologs carry an expanded **9–10 residue C-terminal loop (`Cys IX–Cys X`)** (`cys9_cys10_spacer=9` in `O00253`, `P56473`, `P56413`; `10` in `F1MAG1`) that restricts binding to central `MC3R`/`MC4R` (and `MC5R` in vitro) while sterically/electrostatically excluding `MC1R` (`PMID:9892020`, `PMID:15701517`).
     - **`PTHR16551:SF1` (`AGOUTI-SIGNALING PROTEIN`, `47/52` active `RFF`, plus `2` `RLF`, `1` `RIF`, `1` `RLL`, and `1` degenerate `QLF`)**: `R117/F118/F119 (RFF)` in human `P42127` and all eutherian `ASIP` orthologs (`R116/F117/F118` in mouse `Q03288` and rat `Q99JA2`); conservative aliphatic substitutions at the middle hydrophobic position occur in non-mammalian `SF1` (`R121/L122/F123 (RLF)` in *Anolis* `A0A803TJ35`, `R116/L117/F118 (RLF)` in gar `W5MJZ4`, `R124/I125/F126 (RIF)` in chicken `A0A8V1A1V6`, `R110/L111/L112 (RLL)` in zebrafish `asip1` `B3DGI7`). All 51 intact `SF1` members carry a compact **6-residue `Cys IX–Cys X` C-terminal loop** (`cys9_cys10_spacer=6`) ending directly at the C-terminal cysteine, enabling high-affinity `MC1R` (and ectopic `MC4R`) antagonism (`PMID:7935841`, `PMID:15701517`).
     - **`PTHR16551:SF5` (`AGOUTI-RELATED PEPTIDE 2`, `4/4` active)**: Basal holostean gar `J3AMA0` (`R111/F112/F113 (RFF)`) and medaka `asip2a` `A0A3B3HFH2` (`R113/F114/F115 (RFF)`) retain ancestral `RFF`, whereas teleost `asip2b` (`AgRP2`) orthologs in zebrafish `J3JQX9` (`R117/L118/F119 (RLF)`) and medaka `J3A6D1` (`R95/L96/F97 (RLF)`) carry the conservative `Phe -> Leu` hydrophobic substitution while retaining nanomolar `Mc1r` and `Mc4r` antagonism (`PMID:20980662`). Crucially, all four `SF5` members share the compact **6-residue `Cys IX–Cys X` loop** (`cys9_cys10_spacer=6`) with `SF1` `ASIP`, concordant with synteny showing teleost `asip2a`/`asip2b` arose from vertebrate *Asip2* rather than *Agrp* (`PMID:22815886`) and explaining why `SF5` binds `MC1R` whereas mammalian `SF4` `AGRP` does not.

3. **Divergence of N-Terminal Accessory-Receptor vs Proprotein-Convertase Modules**:
   - **`SF1` (`ASIP`) Uncleaved Basic + Proline-Rich N-Terminal Domain**: Mammalian `ASIP` orthologs retain an uncleaved basic N-terminal domain (`nterm_kr_frac=0.26` in `P42127`, `Q03288`, `Q99JA2`; `5–13` prolines) that binds the transmembrane accessory coreceptor **Attractin (`ATRN` / Mahogany)** required for paracrine hair-follicle `MC1R` antagonism in vivo (`PMID:11137996`).
   - **`SF4` (`AGRP`) `PCSK1`-Cleaved Propeptide**: Eutherian `AGRP` precursors have a much less basic N-terminal prodomain (`nterm_kr_frac=0.14` in human `O00253`, `0.17` in mouse `P56473`, `0.13` in bovine `P56413`), do **not** bind Attractin (`PMID:11137996`), and instead conserve an intracellular proprotein convertase `PCSK1` cleavage motif (`REPR:79..82` in human `O00253`, `RESR:78..81` in mouse `P56473`, `RESR:75..78` in rat `F1MAG1`, `RKPR:81..84` in bovine `P56413`) that excises the N-terminal propeptide to release potent neuroendocrine `AGRP(83-132)` (`PMID:16384863`).
