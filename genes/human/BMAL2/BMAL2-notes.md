# Curation Notes: Human `BMAL2` (`UniProtKB:Q8WYA1`, `PANTHER:PTHR23042:SF48`)

## 1. Protein Identity & Domain Architecture
- **Gene / Accession**: `BMAL2` (`HGNC:18984`; formerly `ARNTL2`, aliases `MOP9`, `CLIF`, `BHLHE6`, `PASD9`), `UniProtKB:Q8WYA1` (canonical isoform 1 `BMAL2a`, 636 aa, sequence version 2).
- **Domain architecture (`Q8WYA1` `SQ`)**:
  - Nuclear localization signal (`49–54`), bHLH domain (`107–160`; conserved E-box-contacting basic triad `His112`, `Glu116`, `Arg120`, with `Thr115` at the position homologous to `BMAL1` `Ile80`), PAS-A (`178–250`), PAS-B (`357–427`), PAC (`432–475`, NMR structure PDB `2KDK`), and C-terminal transactivation region (`556–636`).
  - Alternative N-terminal splice variants (`BMAL2a–i` / `CLIF` / `MOP9`) tune transactivation amplitude across vascular endothelial, brain (SCN, thalamus, hypothalamus, amygdala), and epithelial tissues (`PMID:10864977`, `PMID:10964693`, `PMID:11018023`, `PMID:12055078`).

## 2. Core Function & Key Annotation Decisions
- **Core molecular mechanism**: Class II bHLH-PAS heterodimerization partner of `CLOCK` (`O15516`) and `NPAS2` (`Q99743`, `MOP4`) in the `CLOCK-BMAL transcription complex` (`GO:1990513`), binding canonical `5'-CACGTG-3'` E-box elements (`GO:0070888`, `GO:0000978`) in nucleoplasmic chromatin (`GO:0005654`, `GO:0000785`) to activate RNA polymerase II transcription (`GO:0000981`, `GO:0001228`, `GO:0045944`) of circadian and vascular target genes including `PER1`, `AVP`, `SERPINE1` (`PAI-1`), and `BHLHE40`/`BHLHE41` (`DEC1`/`DEC2`) (`PMID:10864977`, `PMID:11018023`, `PMID:12055078`, `PMID:12738229`, `PMID:15147242`), as well as HIF-1alpha under hypoxia (`PMID:10864977`).
- **Missing heterodimerization & activator rows (`NEW`)**:
  - `BMAL2-goa.tsv` has `GO:0005515` `IPI` rows (`PMID:11018023` `with=O15516` `CLOCK` -> `MODIFY` to `GO:0046982`; `PMID:33961781` BioPlex 3.0 -> `REMOVE`) and `GO:0046983` `IEA`, but no `GO:0046982` row. We add `NEW` `GO:0046982` (`protein heterodimerization activity`, `IPI`, `PMID:10864977` / `PMID:11018023`) and `NEW` `GO:0001228` (`DNA-binding transcription activator activity, RNA polymerase II-specific`, `IDA`, `PMID:12738229`) so `GO:0046983` is cleanly `TOO_GENERAL` and core transactivation is represented.
- **Over-annotations & Mis-propagations**:
  - `GO:0034751` (`aryl hydrocarbon receptor complex`, `IBA`): Over-propagated from `PTN000548496` (seeded solely by `ARNT` `P27540`) onto the vertebrate `BMAL1`/`BMAL2` circadian clade -> `REMOVE` with `propagation_review` and `source_defects`.
  - `GO:0009649` (`entrainment of circadian clock`, `NAS`, `PMID:11018023`): Maemura et al. 2000 demonstrates that `CLOCK:CLIF` drives E-box transcription of the downstream output gene `PAI-1` in endothelial cells and is inhibited by `PER2`/`CRY1`, NOT synchronization/entrainment of the pacemaker to external Zeitgebers -> `MARK_AS_OVER_ANNOTATED`.
  - `GO:0005730` (`nucleolus`, `IDA`, `GO_REF:0000052` HPA): `KEEP_AS_NON_CORE`; `GO:0005737` (`cytoplasm`, `IEA`, `GO_REF:0000002` `InterPro:IPR001067`): `MARK_AS_OVER_ANNOTATED` (automated PAS-domain mapping without wild-type cytoplasmic localization evidence).

## 3. External Source Audit (`BMAL2-deep-research-affinage.md`)
- **Affinage (`file:human/BMAL2/BMAL2-deep-research-affinage.md`)**:
  - `WRONG_STATEMENT` on `slot: molecular_activity` (`- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0140097 catalytic activity, acting on DNA`): BMAL2 is a non-catalytic bHLH-PAS transcription factor lacking any nuclease, helicase, topoisomerase, or polymerase domain; Affinage conflated transcriptional activation of `RAD51` with enzymatic catalysis on DNA (`GO:0140097`).
  - `MISSING_STATEMENT` on `slot: complexes`: emits `- **complexes:** *(none)*` despite curating `CLOCK:BMAL2` and `NPAS2:BMAL2` heterodimers (`GO:1990513`) throughout its own text, omits all 2000–2004 discovery/characterization papers (`PMID:10864977`, `PMID:10964693`, `PMID:11018023`, `PMID:12055078`, `PMID:12738229`, `PMID:15147242`), and cites an unreviewed bioRxiv preprint.
