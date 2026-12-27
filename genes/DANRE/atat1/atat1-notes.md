# Curation Notes for Zebrafish `atat1` (`UniProtKB:Q6PH17`)

## 1. Identity, Sequence Architecture, and Active-Site Coordinates
- **Gene / Protein**: *Danio rerio* `atat1` (`ZFIN:ZDB-GENE-040426-2120`, formerly `mec17` / `zgc:85735`), canonical `UniProtKB:Q6PH17` (`sequence_version: 1`, 297 aa), 1:1 Euteleostomi ortholog of mammalian `ATAT1` (`PTN000269109` in `PANTHER:PTHR12327:SF0`; 58.7% catalytic-core identity to human `Q5SQI0`).
- **Active-site coordinates (`Q6PH17`, 1-based, verified directly in `PTHR12327-bioinformatics/RESULTS.md` and crystal structure `PDB:4K4E` / `PMID:23105108`)**:
  - `Gln53` (`Q53` = human `Q58`), `Cys114` (`C114` = `C120`), `Asp117`-`Phe118` (`D117`/`F118` = `D123`/`F124`), `125-QRHGHGR-131` (`Q125`, `R126`, `G128`, `G130` = `Q131`, `R132`, `G134`, `G136`), `Asp151`-`Arg152` (`D151`/`R152` = `D157`/`R158`), `Lys156` (`K156` = `K162`), and `Asn176`-`Phe177` (`N176`/`F177` = `N182`/`F183`) are 100% conserved.
  - Kormendi et al. (2012, `PMID:23105108`) solved crystal structures of the *Danio rerio* catalytic core (`PDB:4K4E` range / 1.35-2.1 A) and confirmed acetyl-CoA-dependent K40 alpha-tubulin acetyltransferase activity in vitro, while Akella et al. (2010, `PMID:20829795`) showed morpholino knockdown of zebrafish `atat1` eliminates axonal K40 acetylation in the peripheral nervous system and causes curved body axis, hydrocephalus, microphthalmia, and neuromuscular touch-response defects.
- **Divergent C-terminal tail (`185-297`, 108 aa)**: Considerably shorter than the 226-aa mammalian tail (`Q5SQI0` 421 aa) and lacks verified mammalian AP-2 alpha-adaptin ear binding motifs (`PMID:24097348`).

## 2. Key Curation Decisions & GO Graph Entailment Check
1. **Core Functions (`ACCEPT`)**:
   - `GO:0019799` (`tubulin N-acetyltransferase activity`: `IMP` `PMID:20829795`, `IBA` `GO_REF:0000033`, `ISS` `GO_REF:0000024`, `IEA` `GO_REF:0000120`), `GO:0071929` (`alpha-tubulin acetylation`: `IMP` `PMID:20829795`, `ISS` `GO_REF:0000024`), and `GO:0005874` (`microtubule`: `IEA` `GO_REF:0000002`) are `ACCEPT`ed as core.
2. **Wrong EC Mis-Mapping (`REMOVE`)**:
   - `GO:0004468` (`L-lysine N6-acetyltransferase activity, acting on acetyl phosphate as donor`, `ISS` `GO_REF:0000024` from `UniProtKB:Q5SQI0`) is `REMOVE`d (`propagation_review.root_cause: SOURCE_BAD`) with `UNIPROT` `WRONG_TERM` `source_defects` repointing to `GO:0019799`.
3. **Careful CC Entailment & Over-Annotation Handling**:
   - `GO:0005856` (`cytoskeleton`, `IEA` `GO_REF:0000044`) IS entailed by `GO:0005874` (`microtubule` `is_a` `cytoskeleton`) -> `TOO_GENERAL`.
   - `GO:0005737` (`cytoplasm`, `IEA` `GO_REF:0000044`): Because `atat1-goa.tsv` does NOT carry `GO:0005829` (`cytosol`) and `GO:0005874` (`microtubule`) is not an `is_a`/`part_of` descendant of `GO:0005737` in GO, `GO:0005737` is kept as `KEEP_AS_NON_CORE` (avoiding unentailed `TOO_GENERAL`) and `GO:0005829` (`cytosol`, `ISS` from `UniProtKB:Q5SQI0`) is NOT needed unless proposed, or we keep `GO:0005737` cleanly as `KEEP_AS_NON_CORE`!
   - `GO:0005905` (`clathrin-coated pit`) and `GO:0005925` (`focal adhesion`) (`IEA` `GO_REF:0000044` from HAMAP `MF_03130` SubCell transfer): Marked `MARK_AS_OVER_ANNOTATED` (`propagation_review.root_cause: SOURCE_WEAK_OR_INFERRED`) because recruitment to clathrin-coated pits and focal adhesions in mammalian cells is mediated by the expanded mammalian C-terminal disordered tail (`PMID:24097348`), whereas zebrafish `Q6PH17` is 297 aa (108-aa C-tail) and has not been tested for AP-2/CCP or focal adhesion localization.
   - `GO:0030424` (`axon`), `GO:0005819` (`spindle`), `GO:0000226` (`microtubule cytoskeleton organization`), `GO:0070507` (`regulation of microtubule cytoskeleton organization`), and `GO:0048666` (`neuron development`) are `KEEP_AS_NON_CORE`.
