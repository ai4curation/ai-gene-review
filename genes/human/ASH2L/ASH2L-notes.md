# Curation Notes: human ASH2L (`UniProtKB:Q9UBL3`)

## Identity & Nomenclature
- **UniProtKB**: `Q9UBL3` (`ASH2L_HUMAN`, `SV=1`, 628 aa; isoforms `Q9UBL3-1` [ASH2L1, canonical 628 aa], `Q9UBL3-2` [ASH2L2], `Q9UBL3-3` [534 aa, missing residues 1-94]).
- **HGNC**: `HGNC:744`, symbol `ASH2L`, UniProt `GN` synonym `ASH2L1`.
- **PANTHER**: `PANTHER:PTHR10598` / `PANTHER:PTHR10598:SF0` (`SET1/ASH2 HISTONE METHYLTRANSFERASE COMPLEX SUBUNIT ASH2`).
- **Isoform Numbering Offset (`+94`)**: Crystal structures of the human ASH2L N-terminal PHD-WH module (`PMID:21660059`, *EMBO Rep*, `PDB:3RSN`) and C-terminal SPRY complex (`PMID:26886794`, *Nature*, `PDB:5F6K`) number residues on 534-aa isoform `Q9UBL3-3` (`K99`, `K131`, `K135` in WH; `R343`, `R367` in SPRY), which map by `+94` to `K193`, `K225`, `K229` and `R437`, `R461` in canonical 628-aa `Q9UBL3` (`SV=1`). Both sets of mappings are recorded in `references[].findings[].residue_mappings` and verified against `.cache/uniprot_seq/`.

## External Deep-Research Audit (`ASH2L-deep-research-affinage.md`)
- Assessed as `relevance: HIGH`, `correctness: LOW_QUALITY` with a `CONFIRMED` `AFFINAGE` `WRONG_STATEMENT` `source_defects` entry on `slot: molecular_activity`:
  1. Affinage assigns `GO:0140096` (`catalytic activity, acting on a protein`) to `ASH2L`, misattributing SETD1/KMT2 methyltransferase catalysis to a non-catalytic WRAD regulatory subunit that lacks any SET domain (`PMID:26886794`).
  2. Affinage assigns `GO:0042393` (`histone binding`), whereas `PMID:21660059` explicitly demonstrated that ASH2L's atypical PHD finger lacks histone tail-binding activity.
  3. Narrative bullets mix mouse (`Ash2l`, `PMID:20463296`, `PMID:31164666`, `PMID:31315048`, `PMID:39992154`) and *Xenopus* (`PMID:36162552`) studies with human `ASH2L` and leave `Q9UBL3-3` residue numbers (`K99`, `K131`) unmapped.
- Never cited in `supported_by` on positive claims.

## Summary of Annotation Decisions
- **ACCEPT**: `GO:0048188` (`Set1C/COMPASS complex`), `GO:0044665` (`MLL1/2 complex`), `GO:0071339` (`MLL1 complex`), `GO:0044666` (`MLL3/4 complex`), `GO:0005634` (`nucleus`), `GO:0005654` (`nucleoplasm`), `GO:0045815` (`transcription initiation-coupled chromatin remodeling`).
- **MODIFY**: Three `IDA` rows on generic `GO:0035097` (`histone methyltransferase complex`) refined to the exact complex purified in each paper: `GO:0044666` (`MLL3/4 complex`, `PMID:17500065`), `GO:0071339` (`MLL1 complex`, `PMID:19556245`), and `GO:0048188` (`Set1C/COMPASS complex`, `PMID:17355966`).
- **TOO_GENERAL**: `GO:0010468` (`regulation of gene expression`, `IEA GO_REF:0000117`).
- **KEEP_AS_NON_CORE**: `GO:0008013` (`beta-catenin binding`, `PMID:22723415`), `GO:0008284` (`positive regulation of cell population proliferation`, `PMID:18245475`), `GO:0043627` (`response to estrogen`, `PMID:16603732`), `GO:0030097` (`hemopoiesis`, `PMID:11466562`).
- **MARK_AS_OVER_ANNOTATED**: `GO:0000976` (`transcription cis-regulatory region binding`, `IBA GO_REF:0000033` and `IDA PMID:16603732`, because promoter/enhancer targeting in `PMID:16603732` and `PMID:21642971` is conferred by partner factors such as ERalpha binding MLL2 LXXLL motifs and NF-E2 while isolated ASH2L NTD supplies only low-affinity generic duplex-DNA avidity, `Kd` = 12 uM ~1,000-fold weaker than FoxO1 in `PMID:21660059`) and `GO:0005886` (`plasma membrane`, HPA `GO_REF:0000052`).
- **REMOVE**: `GO:0006974` (`DNA damage response`, `IDA PMID:17500065`, with `CONFIRMED` `MGI` `source_defects` because `PMID:17500065` Fig. 2B immunodepletion proved ASH2L does not co-exist in PTIP's 53BP1 DNA-damage complex) and all 66 bare `GO:0005515` (`protein binding`) rows.
- **NEW**: `GO:0008047` (`enzyme activator activity`, `IDA PMID:26886794`), `GO:0003690` (`double-stranded DNA binding`, `IDA PMID:21660059`), and `GO:0045944` (`positive regulation of transcription by RNA polymerase II`, `IDA PMID:21642971`).
