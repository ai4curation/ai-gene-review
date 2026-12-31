# Curation Notes for *Danio rerio* `avp` (`UniProtKB:Q8AV79`)

## Gene & Family Overview
- **Organism**: *Danio rerio* (Zebrafish, `NCBITaxon:7955`)
- **UniProtKB**: `Q8AV79` (149 aa, sequence version 1; `ZFIN:ZDB-GENE-030407-2`, encoding the prepro-vasotocin-neurophysin precursor)
  - *Note*: Unpinned symbol resolution in `fetch-gene` initially wrote TrEMBL splice entry `A0A8M1PE78` into the stub header while `avp-uniprot.txt`, `avp-goa.tsv`, and PANTHER 19.0 leaf `PTN000188282` (`DANRE|ZFIN=ZDB-GENE-030407-2|UniProtKB=Q8AV79`) all anchor on `Q8AV79`. Set `id: Q8AV79` in `avp-ai-review.yaml`.
- **PANTHER 19.0**: `PANTHER:PTHR11681` (`NEUROPHYSIN`), subfamily `PANTHER:PTHR11681:SF13` (`VASOPRESSIN-NEUROPHYSIN 2-COPEPTIN PRECURSOR`), leaf `PTN000188282`.

## Precursor Architecture & Conserved Residue Sites
- **Signal peptide (`1..22`)**: `MSDSLLSVCV LCVLALSTLS SA`.
- **Mature arginine vasotocin nonapeptide (`23..31`)**: `CYIQNCPRG` (`[Ile3]vasopressin`, cyclized by `Cys23-Cys28` disulfide bond; basic `Arg30` at nonapeptide position 8; C-terminal `Gly31` followed by `Gly32-Lys33-Arg34` cleavage/amidation site).
- **Neurophysin carrier domain (`35..124`)**: Preserves all 14 canonical cysteines (`Cys43-Cys87`, `Cys46-Cys60`, `Cys54-Cys77`, `Cys61-Cys67`, `Cys94-Cys107`, `Cys101-Cys119`, `Cys108-Cys113`) and the hormone-binding salt-bridge residue `Glu80` (aligned to human `P01178` `Glu78`).
- **C-terminal copeptin-like peptide (`125..149`)**: 25-aa Leu-rich unglycosylated extension (`GLKSISGETLLRLLNLATRRQRPF`).

## Key Primary Literature
1. **Eaton, Holmqvist & Glasgow 2008 (`PMID:18330923`)**: Demonstrated that zebrafish `avp` (`avt`, arginine vasotocin-neurophysin) is expressed in two embryonic neural domains — the dorsal preoptic area (intermingled with `oxt`/`ist` neurons projecting to the neurohypophysis, requiring `otpb` and `sim1`) and the ventral hypothalamus (`otpb`/`sim1`-independent) [source: PMID:18330923 "In the dorsal preoptic area, avt-expressing cells are intermingled with isotocin-neurophysin (ist) -expressing cells, and these neurons project to the neurohypophysis (posterior pituitary)."].
2. **Gwee et al. 2009 (`PMID:19243634`)**: Established vertebrate locus synteny and confirmed arginine vasotocin (`CYIQNCPRG-NH2`) as the ancestral non-mammalian jawed-vertebrate vasopressin-lineage hormone.

## GOA Review Decisions
- **`GO:0005184` (`neuropeptide hormone activity`, `IBA`)** and **`GO:0005185` (`neurohypophyseal hormone activity`, `IEA`)**: `ACCEPT` — `Q8AV79` encodes the zebrafish neurohypophyseal arginine vasotocin nonapeptide hormone secreted from posterior-pituitary projections.
- **`GO:0005576` (`extracellular region`, `IBA`, `IEA`)** and **`GO:0030141` (`secretory granule`, `IBA`)**: `ACCEPT` — supported by signal peptide, conserved 14-Cys Neurophysin + `Glu80` salt bridge, and neurohypophyseal projection.
- **`GO:0043025` (`neuronal cell body`, `IDA:PMID:18330923`)** and **`GO:0043203` (`axon hillock`, `IDA:PMID:18330923`)**: `KEEP_AS_NON_CORE` — ZFIN curated soma and axon-hillock localization from full-text analysis of preoptic/hypothalamic `avt` neurosecretory neurons projecting to the neurohypophysis; these represent biosynthetic/transit neuronal subcompartments rather than the extracellular site of hormone action.
- **`GO:0035556` (`intracellular signal transduction`, `IBA`)**: `MARK_AS_OVER_ANNOTATED` — downstream vasotocin-receptor intracellular signaling mis-propagated from `UniProtKB:P01185` at `PTN000913415`.
