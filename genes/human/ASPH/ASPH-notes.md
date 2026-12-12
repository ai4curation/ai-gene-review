# ASPH (`UniProtKB:Q12797`, *Homo sapiens*) — Curation Notes

## Identity & Functional Splice-Isoform Classes
- **Gene / Accession**: `ASPH` (`UniProtKB:Q12797`, Swiss-Prot reviewed, `SV=3`, 758 aa; `HGNC:757`; `NCBITaxon:9606` *Homo sapiens*; `PANTHER:PTHR12366:SF33`).
- **Locus & UniProt Isoform Architecture (`PMID:10956665`, `PMID:11007777`, `ASPH-uniprot.txt`)**:
  - Single 24-exon ~200 kb locus on chromosome 8 generating four functional protein classes by alternative promoter usage and alternative 3' splicing:
  1. **`ASPH_CATALYTIC` (`Q12797-1`, 758 aa; `Q12797-10`, 729 aa)**: Full-length type II ER membrane enzymes containing the N-terminal cytoplasmic tail, single-pass ER transmembrane helix (`54..74`), luminal EF-hand-like acidic Ca2+-binding motif (`91-DADGDGDFDVDDAK-104`), five luminal TPR repeats (`341..557`), and C-terminal Fe(II)/2-oxoglutarate-dependent `Asp_Arg_Hydrox` DSBH dioxygenase domain (`IPR007803`). Catalyzes stereoselective `(3R)`-hydroxylation of specific `Asp` and `Asn` residues in non-canonical `Cys1-2, 3-4, 5-6` disulfide-bonded EGF-like domains (`EC 1.14.11.16`; `PMID:31659163`, `PMID:38455014`). Biallelic catalytic loss-of-function variants (including `p.Arg735Trp`) cause Traboulsi syndrome (`PMID:24768550`).
  2. **`ASPH_JUNCTIN` (`Q12797-3` cardiac junctin-1, 225 aa; `Q12797-4` junctin-2, 210 aa)**: Striated-muscle junctional sarcoplasmic reticulum membrane isoforms spliced onto basic KEKE-motif luminal exons (`VSP_039167`, `VSP_039168`), forming a quaternary Ca2+-release complex with `RYR1`/`RYR2`, triadin (`TRDN`), and calsequestrin (`CASQ1`/`CASQ2`) (`PMID:10767180`, `PMID:10974562`, `PMID:17150191`, `PMID:22123818`); rare heterozygous variants cause exertional heat illness and malignant hyperthermia susceptibility (`PMID:35697689`).
  3. **`ASPH_JUNCTATE` (`Q12797-8`, 299 aa)**: Cortical ER-plasma membrane junction Ca2+-sensing isoform (`VSP_039165`, `VSP_039166`, `VSP_039169`, `VSP_039170`), retaining the ER transmembrane anchor and luminal EF-hand-like Ca2+-binding motif (`77-DADGDGDFDVDDAK-90` in `Q12797-8`, corresponding to canonical `91-DADGDGDFDVDDAK-104`; `Kd = 217 +/- 20 uM`, `21.0 mol Ca2+/mol protein`, `PMID:11007777`; `FT MUTAGEN 91..93 DAD->AAA`, `PMID:22586105`) to recruit `STIM1` and activate `ORAI1` CRAC channels as well as `ITPR`/`TRPC3`-coupled Ca2+ entry (`PMID:15302852`, `PMID:21062895`, `PMID:22586105`).
  4. **`ASPH_HUMBUG` (`Q12797-2`, 313 aa; `Q12797-5`, 298 aa; `Q12797-6`, 270 aa; `Q12797-9`, 256 aa; `Q12797-11`, 294 aa; plus `Q12797-7`, 203 aa)**: Non-catalytic 3'-truncated ER membrane isoforms lacking the TPR and dioxygenase domains while retaining the luminal acidic Ca2+-binding region (`PMID:10956665`).
- **Active-Site Coordinates (`Q12797-1`, `SV=3`, 758 aa)**:
  - Atypical two-histidine Fe(II) dyad (`His679` on DSBH strand II in `679-HTG-681` and `His725` on strand VII) + second-sphere water-stabilizing `Asp721` (`PMID:31659163`, `PMID:38455014`).
  - 2-oxoglutarate & substrate pocket: `Ser668`, `Arg688`, `His690`, and `Arg735` (`p.Arg735Trp` in Traboulsi syndrome, `PMID:24768550`, `PMID:31659163`).

## Audit of Provider Deep-Research (`ASPH-deep-research-affinage.md`)
- Assessed as `relevance: HIGH`, `correctness: LOW_QUALITY` (never cited on positive claims):
  1. **`WRONG_STATEMENT` (`molecular_activity`)**: Grounds `ASPH` to `GO:0016787` (`hydrolase activity`) in its `goslim_generic` mechanism profile despite `ASPH` being an `EC 1.14.11.16` dioxygenase (`GO:0062101`, `GO:0036140`).
  2. **`MISSING_STATEMENT` (`localization`)**: Leaves `localization` blank (`*(none)*`) despite established `GO:0005789`, `GO:0033017`, and `GO:0032541` localization, omits junctate (`Q12797-8`, `PMID:11007777`, `PMID:22586105`) and human AspH crystal structures (`PMID:31659163`), and over-weights cancer overexpression co-IP claims.

## GO Disposition Summary
- **`ACCEPT` (core)**:
  - `GO:0062101` (`peptidyl-aspartic acid 3-dioxygenase activity`; `EXP`, `IBA`, `IEA`, `TAS`), `GO:0005509` (`calcium ion binding`; `IDA`, `NAS`, `TAS`), `GO:0032237` (`activation of store-operated calcium channel activity`; `IDA` on `Q12797-8`), `GO:0051480` (`regulation of cytosolic calcium ion concentration`; `IBA`), `GO:0005783` (`endoplasmic reticulum`; `IBA`, `IDA`, `TAS` — root organelle policy), `GO:0005789` (`endoplasmic reticulum membrane`; `IDA`, `IEA`, `NAS`, `TAS`), `GO:0032541` (`cortical endoplasmic reticulum`; `IDA`), `GO:0033017` (`sarcoplasmic reticulum membrane`; `IEA`).
- **`MODIFY`**:
  - `GO:0055074` (`calcium ion homeostasis`; `IDA` `PMID:22586105` on `Q12797-8`) -> `GO:0051480` (`regulation of cytosolic calcium ion concentration`), matching the direct cytosolic Ca2+ influx / CRAC-activation readout in `PMID:22586105`.
- **`KEEP_AS_NON_CORE`**:
  - `GO:0006936` (`muscle contraction`; `TAS` `Reactome:R-HSA-2855020`), `GO:0090316` (`positive regulation of intracellular protein transport`; `IDA` `PMID:22586105` for junctate-mediated STIM1 recruitment), `GO:1901879` (`regulation of protein depolymerization`; `IEA` `GO_REF:0000107` from mouse junctin-CASQ2 disassembly `PMID:22123818`).
- **`MARK_AS_OVER_ANNOTATED`**:
  - `GO:0045893` (`positive regulation of DNA-templated transcription`; `IMP` `PMID:22586105`): indirect downstream NFAT reporter activation downstream of junctate-mediated CRAC Ca2+ entry in Jurkat T cells.
- **`TOO_GENERAL`**:
  - `GO:0005737` (`cytoplasm`; `IEA` `GO_REF:0000107`) and `GO:0016020` (`membrane`; `IEA` `GO_REF:0000120`): true by subsumption, uninformative given `GO:0005789` and `GO:0033017`.
- **`REMOVE`**:
  - `GO:0005198` (`structural molecule activity`; `TAS` `PMID:11007777`, `PINC`), `GO:0008307` (`structural constituent of muscle`; `TAS` `PMID:10767180`, `PINC`), `GO:0009055` (`electron transfer activity`; `TAS` `PMID:7821814`, `PINC`), `GO:0005886` (`plasma membrane`; `IDA` `PMID:21062895` — cortical ER-PM junction conflation), `GO:0031647` (`regulation of protein stability`; `IEA` `GO_REF:0000107` — misprojected from mouse CASQ2 polymer disassembly `PMID:22123818`), `GO:0045862` (`positive regulation of proteolysis`; `IDA` `PMID:18387192` — unvalidated DEVD-GLUC overexpression screen hit), and 5 `IPI` `GO:0005515` (`protein binding`; `PMID:22586105`, `PMID:25416956`) rows per `protein_binding_policy`.
- **`NEW` (non-redundant)**:
  - `GO:0036140` (`[protein]-asparagine 3-dioxygenase activity`; `IDA` `PMID:31659163`, `PMID:38455014` on `Q12797-1`), `GO:0005506` (`iron ion binding`; `IDA` `PMID:31659163`, `PMID:38455014` on `Q12797-1`), `GO:0042264` (`peptidyl-aspartic acid hydroxylation`; `IDA` `PMID:11773073`, `PMID:38455014` on `Q12797-1`).
- **Upstream GOA curation defects noted**:
  - Human GOA omits `GO:0036140`, `GO:0005506`, and `GO:0042264` on `Q12797`, conflates catalytic `Q12797-1` with non-catalytic `Q12797-3/4` and `Q12797-8` on several un-isoform-qualified rows, and carries two duplicate malformed `IPI` `GO:0005515` rows (`PMID:22586105`) with `-8` transposed onto `With/From` (`UniProtKB:Q13586-8` and `UniProtKB:Q96D31-8`; recorded as `UNIPROT` `WRONG_WITH_FROM` / `IDENTIFIER_TRANSPOSITION` `source_defects`).
