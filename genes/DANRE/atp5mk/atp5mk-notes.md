# Curation Notes for Danio rerio `atp5mk` (`UniProtKB:H0WES8`)

## Identity and Nomenclature
- **Gene symbol**: `atp5mk` (`ZFIN:ZDB-GENE-110914-234`; synonyms `atp5md`, `USMG5`, `si:dkeyp-80c12.10`; referred to as `z-usmg5` / `DAPIT` in Nagata et al. 2017 [PMID:29234032]). Note that `atp5mk-goa.tsv` still carries legacy symbol `atp5md` in the `SYMBOL` column while UniProt `H0WES8_DANRE` (`GN Name=atp5mk`) and ZFIN use canonical `atp5mk`.
- **UniProtKB**: `H0WES8` (58 aa, sequence version 1, chromosome 1, `RefSeq:NP_001186962.1`).
- **PANTHER 19.0**: `PANTHER:PTHR34038` / `PTHR34038:SF1`, leaf `PTN002145703` under `Teleostei` (`PTN008021776`) -> `Neopterygii` (`PTN002854613`) -> `Euteleostomi` (`PTN002854605`) -> `Bilateria` (`PTN002145699`). Despite the teleost whole-genome duplication, *Danio rerio* retains a single `atp5mk` ortholog (`70.0%` identity across 50 aligned columns to human `Q96IX5`; `68.0%` to bovine `Q3ZBI7` and rat `Q9JJW3`).

## Sequence and Structural Architecture
- From `interpro/panther/PTHR34038/PTHR34038-bioinformatics/RESULTS.md` and `atp5mk-phylo.yaml`:
  - **N-terminal matrix-proximal segment (residues 1–25)**: Conserves `Lys16` (`K16`, `Tyr17` at position 17) and `Phe19-Asn20` (`GIAKYFNSYTIT`).
  - **Juxtamembrane N-cap**: Retains `Gly26-Arg27` (`R27` at `PANTHER:PTHR34038#ncap_arg27`, plus `Arg28`).
  - **Single-pass Fo transmembrane alpha-helix**: Conserves `Ala33-Thr34-Tyr35-Ala36` (`T34` at `#tm_entry_thr34`, `Y35` at `#tm_entry_tyr35`, teleost small-sidechain `Ala36`), central hydrophobic `Ile41` (`I41` at `#tm_core_ile41` within `ATYASIAAIILFF`), and aromatic IMS-exit `Phe44-Phe45` (`KD18 = 2.094` over residues 30–47; zero mid-span charged residues).
  - **IMS stop-transfer C-tail**: Polybasic `KLKPKKQKAVTSS` containing 5 basic residues (`Lys46`, `Lys48` conservative substitution for `Arg48` at `#ims_stop_transfer_arg48`, `Lys50`, `Lys51`, `Lys53`).

## Literature Synthesis
- **Zebrafish knockdown genetics (`PMID:29234032`)**: Nagata et al. 2017 (*Sci Rep*, published with title typo *"Heat Failure Phenotypes Induced by Knockdown of DAPIT in Zebrafish: A New Insight into Mechanism of Dilated Cardiomyopathy"*, corrected in erratum *Sci Rep* 2018;8:7768) disrupted endogenous `z-usmg5` (`atp5mk`) in zebrafish embryos using morpholino oligonucleotides (`"When endogenous z-usmg5 in zebrafish was disrupted using morpholino (MO) oligonucleotides, the pericardial sac and atrial areas were larger and ventricular fractional shortening was reduced compared to in the control MO group."`). Natriuretic peptide transcripts (`nppa`/`nppb`) were upregulated and calcium-signaling transcripts downregulated. Because morpholino knockdown impairs myocardial ATP supply indirectly via Complex V deficiency rather than revealing a dedicated cardiac-morphogenesis signaling activity, cardiac failure phenotypes are recorded in notes and `references` rather than over-annotated as core developmental GO biological processes.
- **Orthologous mammalian Complex V biochemistry, genetics, and cryo-EM**: Mammalian `ATP5MK`/`DAPIT` is quantitatively bound to native digitonin-solubilized F1Fo ATP synthase ([PMID:17575325], [PMID:17570365]), occupies the Fo peripheral-stalk membrane wedge and dimer-oligomer interface in dimeric Complex V cryo-EM structures ([PMID:32900941]), and is required for Complex V dimerization and coupled mitochondrial ATP synthesis ([PMID:29917077]).

## Annotation Review Decisions
- `GO:0045259` (`proton-transporting ATP synthase complex`, `IBA`, `GO_REF:0000033`): **ACCEPT** with `propagation_review` (`NO_FAILURE_CORE`) and all 5 family `residue_claims` (`R27`, `T34`, `Y35`, `I41` `RETAINED`; `K48` `SUBSTITUTED`).
- `GO:0031966` (`mitochondrial membrane`, `IEA`, `GO_REF:0000044`, `UniProtKB-SubCell:SL-0171`): **TOO_GENERAL** (electronic SubCell mapping stops at generic `mitochondrial membrane` and is subsumed by `NEW` `IC` `GO:0005743` `mitochondrial inner membrane` asserted here).
- `NEW` rows: `ISS` `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`), `ISS` `GO:0005198` (`structural molecule activity`), and `ISS` `contributes_to` `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`) from `UniProtKB:Q96IX5` (`GO_REF:0000024`), plus `IC` `GO:0005743` (`mitochondrial inner membrane`, `GO_REF:0000036` from `GO:0045259`).
