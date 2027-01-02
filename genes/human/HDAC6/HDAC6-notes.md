# HDAC6 notes

## 2027-01-01: the valine-sensor paper is retracted

`GO:0160233` valine sensor activity rests on one paper, PMID:39567688, which PubMed now indexes as a
retracted publication. The retraction notice is PMID:42527612. Our copy of the notice has no body text;
the notice on the journal site cites doubts about the source data for the γH2AX counts and about
similarities between blot images, and says the editors no longer have confidence in the data.

**Is there other evidence?** A search of Europe PMC and PubMed on 2027-01-01 for HDAC6 with valine
sensing found reviews that cite the paper and one commentary on it (PMID:39919716). It found no
independent experiment.

**What survives without the paper:**

- **Cytoplasmic retention by the SE14 repeat.** Shown in 2004, with no mention of valine
  [source: PMID:15347674 "the tetradecapeptide repeat domain serves as an important sequence element to stably retain human HDAC6 in the cytoplasm"].
- **A nuclear pool.** HDAC6 was purified with mismatch repair proteins from nuclear extracts
  [source: PMID:24882211 "we set out to identify proteins associated with HDAC6 in HeLaS3 nuclear extracts (NEs)"],
  and some of it moves to the nucleus after DNA damage
  [source: PMID:24882211 "upon treatment with UV or DNA-damaging agents, a fraction of HDAC6 translocates into the nucleus"].
- **Protein lysine deacetylase activity.** Shown on many substrates.

**What does not survive:** valine binding, nuclear entry caused by low valine, and TET2 as an HDAC6
substrate.

Mouse HDAC6 has no SE14 repeat
[source: PMID:15347674 "unlike its orthologs from Caenorhabditis elegans, Drosophila, and mouse, human HDAC6 possesses a tetradecapeptide repeat domain"].
The transfer of the term to mouse and rat was therefore wrong even before the retraction.

## 2027-01-01: direction of microtubule regulation

`GO:0007026` negative regulation of microtubule depolymerization is transferred from mouse, where it
cites PMID:12486003. That paper shows the opposite
[source: PMID:12486003 "HDAC6 overexpression prompted their induced depolymerization"].
The review changes the row to `GO:0031117`, positive regulation of microtubule depolymerization.

## 2027-01-01: GOA refresh

The GOA and UniProt files were refreshed to bring in the four rows that cite the retracted paper. This
added 27 rows. It also dropped 16 rows that GOA no longer carries:

| Term | Evidence | Reference | Our earlier action |
|---|---|---|---|
| `GO:0019213` deacetylase activity | IBA | GO_REF:0000033 | ACCEPT |
| `GO:0090042` tubulin deacetylation | IBA | GO_REF:0000033 | ACCEPT |
| `GO:0003779` actin binding | IEA | GO_REF:0000043 | KEEP_AS_NON_CORE |
| `GO:0006325` chromatin organization | IEA | GO_REF:0000043 | MARK_AS_OVER_ANNOTATED |
| `GO:0006914` autophagy | IEA | GO_REF:0000043 | ACCEPT |
| `GO:0008270` zinc ion binding | IEA | GO_REF:0000120 | ACCEPT |
| `GO:0016236` macroautophagy | IEA | GO_REF:0000117 | ACCEPT |
| `GO:0016740` transferase activity | IEA | GO_REF:0000043 | KEEP_AS_NON_CORE |
| `GO:0016787` hydrolase activity | IEA | GO_REF:0000043 | ACCEPT |
| `GO:0046872` metal ion binding | IEA | GO_REF:0000043 | ACCEPT |
| `GO:0098732` macromolecule deacylation | IEA | GO_REF:0000117 | ACCEPT |
| `GO:0005515` protein binding | IPI | PMID:12024216 | MODIFY |
| `GO:0005515` protein binding | IPI | PMID:12354939 | MODIFY |
| `GO:0106047` polyamine deacetylation (NOT) | IDA | PMID:28516954 | ACCEPT |
| `GO:0106048` spermidine deacetylation (NOT) | IDA | PMID:28516954 | ACCEPT |
| `GO:0004407` histone deacetylase activity | IMP | PMID:23322205 | MODIFY |

The six older cytoplasm rows were changed from ACCEPT to TOO_GENERAL, following `projects/CYTOPLASM.md`.
The two rows from PMID:28516954 that were UNDECIDED are now ACCEPT. The paper is about HDAC10, but it
assayed human HDAC6 as a comparison
[source: PMID:28516954 "HDAC6 preferentially catalyses the deacetylation of the peptide substrate RGK(ac)-AMC with a catalytic efficiency >100-fold greater"].
Other older rows were not re-reviewed. The older `GO:0005515` protein binding rows still use MODIFY or
KEEP_AS_NON_CORE, while the three new ones use REMOVE, the current policy.
