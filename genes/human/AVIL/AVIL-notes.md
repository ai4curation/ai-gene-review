# Curation Notes: Human `AVIL` (`UniProtKB:O75366`, `PANTHER:PTHR11977:SF33`)

## 1. Architecture, Active-Site Conservation, and Full Villin-Like Activity Repertoire
- Human `AVIL` (`819 aa`, sequence version 3) is a canonical `6G+VHP` villin/advillin paralog (`63%` identity over `90%` length to `VIL1`) retaining the G1 Ca2+-severing triad (`Asp41 / Glu71 / Asp83`), G2 Ca2+-activation dyad (`Asp161 / Glu183`), polybasic PIP2-binding motifs (`aa 109-116`, `135-143`), and VHP basic F-actin-binding patch (`Lys781`, `Trp807`; `AVIL-phylo.yaml`).
- Rao et al. 2017 (`PMID:29058690`) identified biallelic `AVIL` mutations in autosomal-recessive steroid-resistant nephrotic syndrome (`NPHS21`), directly demonstrating that human `AVIL` binds, **bundles** (`NEW` `GO:0051017`), and **severs** (`GO:0051014`) F-actin and associates with `PLCE1` and the `ARP2/3` complex (`GO:0071933`) to drive podocyte lamellipodia assembly (`GO:0010592`).
- All 6 PANTHER `IBA` annotations (`GO:0015629`, `GO:0051015`, `GO:0008154`, `GO:0051014`, `GO:0051016`, `GO:0005546`) are `ACCEPT`ed.

## 2. Smoking-Gun UniProt Coordinate Defect (`FT MUTAGEN 62` vs `Trp807`)
- `AVIL-uniprot.txt` records `FT   MUTAGEN         62` (`W->A: Reduces interaction with F-actin`, `PubMed:15096633`). Vermeulen et al. 2004 (`PMID:15096633`) mutated **`Trp 64`** numbered within the 76-residue C-terminal headpiece (`aa 744-819`, in the `PXWK` motif `FAALPGWKQL` = full-length **`Trp807`**!), which UniProt mis-mapped onto G1 residue `Trp62` (`offset = +743`). Recorded in both `PMID:15096633` `residue_mappings` and `AVIL-uniprot.txt` `source_defects` (`SEQUENCE_MISMAPPING`).
