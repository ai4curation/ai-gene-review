# Curation Notes: Human ASF1B (`UniProtKB:Q9NVP2`)

## 1. Gene & Family Identity
- **Approved HGNC Symbol**: `ASF1B` (*Anti-silencing function 1B histone chaperone*; aliases `CIA-II`; `UniProtKB:Q9NVP2`, 202 aa, `SV=1`, chromosome 19p13.12).
- **PANTHER 19.0 Subfamily**: `PANTHER:PTHR12040:SF22` (`HISTONE CHAPERONE ASF1B`) within `PANTHER:PTHR12040` (`ANTI-SILENCING PROTEIN 1`).
- **Domain Architecture & Key Functional Residues**:
  - Soluble 153-residue immunoglobulin-like beta-sandwich core (`IPR006818` / `IPR036747`, zero transmembrane helices) + 49-residue Ser/Thr-rich C-terminal tail (residues 154-202, phosphorylated by `TLK1`/`TLK2` at `Ser169` and `Ser198` [`PMID:20016786`, `PMID:35136069`]).
  - **Conserved H3-H4 heterodimer interface**: `Asp54`, `Val94` (`V94R` abolishes histone binding and proliferation induction [`PMID:27753532`]), `Arg108`, `Tyr112`, `Arg145`, and `Thr147` (`file:interpro/panther/PTHR12040/PTHR12040-bioinformatics/member_architectures.tsv`).
  - **Conserved B-domain docking cleft**: `Asp36`/`Asp37` and `Val62`-`Gly63`-`Pro64`; `D36A/D37A` abolishes `CAF-1` p60 (`CHAF1B`) and `Codanin-1` (`CDAN1`) binding [`PMID:16980972`, `PMID:22407294`].

## 2. Paralog Subfunctionalization (`ASF1B` vs `ASF1A`)
- Unlike ubiquitously expressed `ASF1A`, `ASF1B` transcription is E2F-regulated, peaks in S phase, vanishes in quiescent/senescent cells, and scales tightly with cellular proliferation [`PMID:21179005`, `PMID:27753532`].
- `ASF1B` binds newly synthesized and parental `H3.1-H4` and `H3.3-H4` dimers, hands off histones to `CAF-1` (`CHAF1B`) behind DNA replication forks, bridges `H3-H4` to the `MCM2-7` replicative helicase, is gated in the cytosol by `Codanin-1` (`CDAN1`), and is the human paralog that best complements yeast `asf1Delta` slow growth and replication-stress sensitivity [`PMID:16151251`, `PMID:16980972`, `PMID:18096807`, `PMID:21179005`, `PMID:22407294`].
- Critically, flanking regions outside the conserved B-domain cleft potentiate `HIRA`'s specificity for `ASF1A` over `ASF1B`, excluding full-length `ASF1B` from assembling into the quaternary `HUCA` (`HIRA`/`UBN1`/`CABIN1`/`ASF1A`) transcription-coupled replication-independent chromatin remodeling complex [`PMID:16980972`, `PMID:21807893`]. Even when `ASF1B` recruits `H3.3` in proliferating beta-cells or erythroblasts [`PMID:27753532`, `PMID:42100853`], UniProtKB itself notes (`ASF1B-uniprot.txt`) that `ASF1B` does not participate in `HIRA`-mediated replication-independent nucleosome deposition; therefore both `GO:0140673` (`transcription elongation-coupled chromatin remodeling`, `IDA` and `IEA`) rows are `REMOVE`d consistently with `PTHR12040-review.yaml` (`SUBFAMILY_ONLY` excluding `SF22`).

## 3. Audit of External Provider Report (`ASF1B-deep-research-affinage.md`)
- `ASF1B-deep-research-affinage.md` (`https://affinage.wi.mit.edu/api/gene/ASF1B`) is graded `correctness: DISPUTED` and is **never cited** in `supported_by`:
  1. **Malformed fabricated identifier (`WRONG_STATEMENT`)**: Under `Citations`, `Current model`, and `Dated findings`, Affinage emits `PMID:bio_10.1101_2024.08.08.607204`, an invalid `PMID:` CURIE formed by concatenating `PMID:` onto a bioRxiv preprint DOI (`10.1101/2024.08.08.607204`, now published as peer-reviewed `PMID:42100853`).
  2. **Omission of canonical molecular function and CAF-1 handoff**: Affinage's structured `molecular_activity` lists only `GO:0042393 histone binding` while omitting `GO:0140713 histone chaperone activity`, and its `complex_or_assembly` lists only `ASF1B-H3.3-H4 complex, ASF1B-TLK1 complex` while omitting `CAF-1` (`CHAF1B`), `MCM2-7`, and `Codanin-1` (`CDAN1`).

## 4. Key Annotation Review Decisions
- **Core functions (`ACCEPT`, 18 rows across 7 terms)**: `GO:0140713` (`histone chaperone activity`), `GO:0042393` (`histone binding`), `GO:0006335` (`DNA replication-dependent chromatin assembly`), `GO:0006325` (`chromatin organization`), `GO:0000785` (`chromatin`), `GO:0005634` (`nucleus`), and `GO:0005654` (`nucleoplasm`, corroborated by HPA `file:projects/HUMAN_PROTEIN_ATLAS/data/subcellular_location.tsv`).
- **Proposed new core annotation (`NEW`, 1 row)**: `GO:0006334` (`nucleosome assembly`, `IDA` [`PMID:16151251`, `PMID:16980972`]).
- **Non-core (`KEEP_AS_NON_CORE`, 3 rows)**: `GO:0005829` (`cytosol`, `IEA`, transient `Codanin-1` / `IPO4` cytosolic histone supply pool [`PMID:22407294`]), `GO:0000123` (`histone acetyltransferase complex`, `NAS`), and `GO:0006606` (`protein import into nucleus`, `NAS`).
- **Imprecise general term (`TOO_GENERAL`, 1 row)**: `GO:0032991` (`protein-containing complex`, `IDA`).
- **Removed (`REMOVE`, 15 rows)**: Both `GO:0140673` (`transcription elongation-coupled chromatin remodeling`, `IDA` and `IEA`, excluded from `SF22` per UniProt `CC:FUNCTION` and `PMID:16980972`) and all 13 bare `GO:0005515` (`protein binding`) `IPI` rows per repository policy.
