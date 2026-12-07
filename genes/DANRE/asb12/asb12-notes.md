# asb12 / asb12a (Danio rerio, UniProtKB:A2CEZ8) Curation Notes

## Identity, Nomenclature & Sequence Architecture
- **Gene / Accession**: Zebrafish `asb12a` (`ZFIN:ZDB-GENE-030131-1647`, synonym `asb12`, `GeneID:322927`, chromosome 5), `UniProtKB:A2CEZ8` (`A2CEZ8_DANRE`, unreviewed TrEMBL, 305 aa, sequence version 1, `PE 4: Predicted`). Note that the repo gene-directory symbol is `asb12` (matching the GOA `DB_Object_Symbol` when fetched / synonym `asb12`), while ZFIN and `asb12-uniprot.txt` `GN Name=asb12a` distinguish teleost co-ortholog `asb12a` (`A2CEZ8`) from its whole-genome-duplication paralog `asb12b` (`UniProtKB:Q68EL0`, 308 aa).
- **Domain & repeat features (`asb12-uniprot.txt`)**:
  - N-terminal ankyrin-repeat solenoid: two PROSITE-ProRule `FT REPEAT` spans (`55..84` and `118..150`) within five tandem ankyrin repeats detected by SMART (`SM00248; ANK; 5`, matching the five-repeat architecture of mammalian `ASB12`).
  - C-terminal `SOCS box` (`FT DOMAIN 251..300` by `PROSITE:PS50225`; `InterPro:IPR001496`, `InterPro:IPR036036`, `Pfam:PF07525`, `SMART:SM00969`):
    - Elongin B/C-binding BC box: `259-SLASQCRLTIRRH-271` with invariant **Leu260** (plus internal `Cys264` and downstream `Cys280`).
    - Cul5-Rbx2-selective Cul5 box: `284-LEIPFRLINYL-294` with conserved central **Pro287** (paralog `asb12b` `Q68EL0` likewise retains BC-box **Leu270** and Cul5-box `294-LDIPQILKDYL-304` **Pro297**).
- **Database cross-reference anomalies**:
  1. **Misnamed InterPro signature `IPR051616` (`Cul2-RING_E3_ligase_SR`)**: `asb12-uniprot.txt` line 97 carries `DR InterPro; IPR051616; Cul2-RING_E3_ligase_SR.`. Sequence inspection confirms `A2CEZ8` possesses a canonical ASB-family Cul5 box (`284-LEIPFRLINYL-294`, `Pro287`)—not a VHL-type Cul2 box—and its ARBA `CC -!- SUBUNIT` line correctly predicts `Interacts with CUL5 and RNF7.` (`PMID:15601820`, `PMID:16325183`).
  2. **PANTHER release drift**: In PANTHER 19.0 (`PTHR24120-entries.csv` and PAINT `PTN002791126`), both `A2CEZ8` (`asb12a`) and `Q68EL0` (`asb12b`) belong to `PANTHER:PTHR24120:SF8`; UniProt release 2026_01 shifted `A2CEZ8`'s `DR PANTHER` cross-reference to `PTHR46224:SF6`.

## Literature & Annotation Review
- **Direct zebrafish studies**: None of the five RefSeq-linked nucleotide/transcriptome papers listed in `asb12-uniprot.txt` (`PMID:20063411`, `PMID:24307675`, `PMID:25869932`, `PMID:31053140`, `PMID:37001786`) functionally characterizes `asb12a`, and PubMed searches (`"asb12"[tiab]`, `"asb12a"[tiab]`, `"A2CEZ8"`, `"fb77b07"`) find zero experimental studies on zebrafish `asb12a`.
- **GOA & proposed annotations**:
  - `GO:0000151` (`ubiquitin ligase complex`, `IBA` from `PANTHER:PTN002791126` seeded by human `Q8WXK4`, `PMID:16325183`): **MODIFY** -> `GO:0031466` (`Cul5-RING ubiquitin ligase complex`), supported by conservation of BC-box `Leu260` and Cul5-box `Pro287` inside `FT DOMAIN 251..300` and human seed `PMID:16325183`.
  - `GO:0061630` (`ubiquitin protein ligase activity`, `contributes_to`, `IBA` from `PANTHER:PTN002791126` / `Q8WXK4`): **ACCEPT**.
  - `GO:0016567` (`protein ubiquitination`, `IEA` `GO_REF:0000041` / `UniPathway:UPA00143`): **ACCEPT**.
  - `GO:0035556` (`intracellular signal transduction`, `IEA` `GO_REF:0000002` / `InterPro:IPR036036`): **MARK_AS_OVER_ANNOTATED**, with an `INTERPRO` `source_defects` record on `InterPro:IPR036036`.
  - `GO:1990756` (`ubiquitin-like ligase-substrate adaptor activity`, `enables`): **NEW** (`ISS`, `GO_REF:0000024` from `UniProtKB:Q96Q27` `ASB2`, citing `PMID:15590664`, `PMID:21737450`, `PMID:16325183`, and `asb12-uniprot.txt`).
