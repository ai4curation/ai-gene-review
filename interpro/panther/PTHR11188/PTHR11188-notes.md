# PANTHER Family PTHR11188 Analysis Notes

Curator research notes supporting `PTHR11188-review.yaml`. Written by hand from the
cached evidence slice and the primary literature; this is **not** the output of a
deep-research provider, and it is deliberately not named `-deep-research-<provider>.md`.

## Family Overview

| Field | Value |
|---|---|
| Family ID | PTHR11188 |
| PANTHER name | ARRESTIN DOMAIN CONTAINING PROTEIN |
| Preferred name | Alpha-arrestins (ARRDC1-5, TXNIP, Leash) and fungal arrestin-related trafficking adaptors (ARTs/LDB19/RIM8) |
| InterPro parent | IPR050357 |
| Root node | PANTHER:PTN000127176 (Eukaryota) |
| Subfamilies | 37 (10 clades in the reviewed slice) |
| Members / taxa | 24,379 proteins across 9,510 taxa |
| Reference protein | UniProtKB:Q8N5I2 (human ARRDC1) |
| Representative structure | 4GFX, N-terminal domain of TXNIP |
| Functional coherence | HETEROGENEOUS |

## 1. Family definition and biochemistry

Alpha-arrestins are the ancestral clade of the arrestin superfamily. The architecture is
two tandem beta-sandwich arrestin domains (N- and C-terminal) followed, in most
subfamilies, by a proline-rich C-terminal tail carrying PPxY (PY) motifs. The arrestin
domains do the membrane and cargo recognition; the PY motifs are the business end,
recruiting WW-domain HECT-family E3 ubiquitin ligases: Rsp5 and Pub1 in fungi, and NEDD4,
NEDD4L, ITCH, WWP1 and WWP2 in metazoans.

The resulting mechanism is substrate-selective adaptor chemistry rather than catalysis.
The adaptor bridges an activated membrane protein to a ubiquitin ligase, the cargo gets
ubiquitinated, and it is then endocytosed and degraded. This was shown directly for
mammalian ARRDC3 and ARRDC4 against activated vasopressin-2 and beta-2 adrenergic
receptors: ligand-activated receptors interact with the alpha-arrestins, which recruit
NEDD4-family ligases and drive receptor ubiquitination within 1 to 5 minutes of
activation ([PMID:23236378](https://doi.org/10.1371/journal.pone.0050557), according to
PubMed). The same paper reports co-immunoprecipitation and colocalisation evidence that
alpha and beta arrestins act coordinately, and notes that fungal alpha-arrestin function
evolved into coordinated alpha/beta arrestin function in animals.

Two subfamilies rewired the scaffold rather than merely tuning it:

- **ARRDC1 and ESCRT recruitment.** Vertebrate ARRDC1 carries an internal PSAP
  tetrapeptide that binds the ESCRT-I subunit TSG101. That interaction relocates TSG101
  from endosomes to the plasma membrane and buds ARMMs microvesicles directly from the
  plasma membrane; ARMMs lack known late-endosomal markers, so they are not exosomes.
  Budding needs VPS4 ATPase and is enhanced by WWP2, which ubiquitinates ARRDC1
  ([PMID:22315426](https://doi.org/10.1073/pnas.1200448109), according to PubMed). This is
  the virus-independent cellular process that budding viruses exploit.
- **TXNIP and a redox switch.** Vertebrate TXNIP inhibits thioredoxin through an
  intermolecular disulfide. The crystal structure of the TRX-TXNIP complex shows a
  disulfide bond-switching mechanism: a head-to-tail interprotomer Cys63-Cys247 disulfide
  between TXNIP molecules switches to an interdomain Cys63-Cys190 disulfide, and a de novo
  intermolecular TXNIP Cys247-TRX Cys32 disulfide forms. The switch leaves TXNIP in a
  domain arrangement unlike any other arrestin-family protein, and the TRX-TXNIP disulfide
  dissociates at high reactive-oxygen-species concentrations
  ([PMID:24389582](https://doi.org/10.1038/ncomms3958), according to PubMed).

Three residue sites are recorded in the review for this family; TXNIP Cys247 and
thioredoxin Cys32 are the pair that matter mechanistically.

## 2. PAINT propagation appropriateness

The InterPro API returned no InterPro2GO terms (`go_terms: null`). The mappings under
review are PANTHER's twenty PAINT node assessments across ten terms, spread over eight
nodes and four taxonomic levels.

| Term | Node (taxon) | Assessment | Scope |
|---|---|---|---|
| GO:0005737 cytoplasm | PTN000127176 (Eukaryota) | SOUND | — |
| GO:0060090 molecular adaptor activity | PTN000127176 (Eukaryota) | SOUND | FAMILY_WIDE |
| GO:0031625 ubiquitin protein ligase binding | PTN000878237 (Fungi) | SOUND | FAMILY_WIDE |
| GO:0005829 cytosol | PTN000878237 (Fungi) | SOUND | — |
| GO:0030674 protein-macromolecule adaptor activity | PTN000878237 (Fungi) | SOUND | — |
| GO:0070086 ubiquitin-dependent endocytosis | PTN000878237 (Fungi) | SOUND | — |
| GO:1990756 ubiquitin-like ligase-substrate adaptor activity | PTN002597758, PTN008962560 | SOUND | SUBFAMILY_ONLY |
| GO:0004857 enzyme inhibitor activity | PTN002597762 (Euteleostomi) | SOUND | SUBFAMILY_ONLY |
| GO:0006979 response to oxidative stress | PTN002597762 (Euteleostomi) | SOUND | SUBFAMILY_ONLY |
| GO:0005886 plasma membrane | PTN000878237, PTN002597752, PTN002597758 | SOUND | SUBFAMILY_ONLY |
| GO:0005886 plasma membrane | PTN001341304, PTN002256582 | LOSS_SUPPORTED | SUBFAMILY_ONLY |
| GO:0005886 plasma membrane, GO:0005768 endosome | PTN008513893 (Tetrapoda) | UNRESOLVED | SUBFAMILY_ONLY |
| GO:0005667 transcription regulator complex | PTN000277285 | WRONG_NODE → REMOVE_IBD | NOT_APPLICABLE |
| GO:0016592 mediator complex | PTN000277285 | WRONG_NODE → REMOVE_IBD | NOT_APPLICABLE |
| GO:0045944 positive regulation of transcription by RNA polymerase II | PTN000277285 | WRONG_NODE → REMOVE_IBD | NOT_APPLICABLE |

Four distinct problems show up, and they are instructive because each is a different
failure mode:

- **Stale node with out-of-family seeds.** The three Mediator and Pol II assertions at
  PTN000277285 are seeded by MED25/PFT1, which belongs to PTHR12433, not here. Worse, the
  node itself is no longer present in the PANTHER 19.0 PTHR11188 tree. These are not
  over-broad statements about alpha-arrestins; they are statements about a different
  family that landed on this one. All three get REMOVE_IBD and NOT_APPLICABLE.
- **(a) True only for a subfamily.** GO:0004857 and GO:0006979 belong to TXNIP (SF14)
  alone, via Cys247; they are absent from ARRDC1-ARRDC5 and from every invertebrate and
  fungal clade. Both are correctly placed at the Euteleostomi node PTN002597762 rather
  than at the root, which is PAINT getting it right.
- **(c) Generic compartment, partly lost.** GO:0005886 plasma membrane is the most
  heavily qualified term in the family. It holds for the surface-acting adaptors
  (ARRDC1-ARRDC4, TXNIP, LDB19, ROD1/ROG3, PalF/Rim8), is genuinely lost on the
  intracellular Golgi and endosomal fungal branches (pruned at PTN001341304 and
  PTN002256582), and is unresolved for testis-specific ARRDC5.
- **Honest unresolved rows.** ARRDC5 at PTN008513893 is reported enriched in the sperm
  cytoplasmic droplet and required for the incorporation of its saccular elements, without
  a demonstrated plasma-membrane or endosomal localisation
  ([PMID:41420860](https://doi.org/10.1016/j.celrep.2025.116731), according to PubMed), so
  both its compartment rows stay UNRESOLVED.

Where a more specific term would be correct: GO:0030674 protein-macromolecule adaptor
activity and GO:1990756 ubiquitin-like ligase-substrate adaptor activity are both better
than bare GO:0060090 for the clades that have direct ligase-recruitment evidence, and the
review keeps GO:0060090 family-wide only because it is the one statement that survives
every subfamily including those without PY motifs.

## 3. Functional divergence across the family

This family is the most heterogeneous of the four, and the review's HETEROGENEOUS call
rests on four sharply partitioned axes.

| Clade | Node / subfamily | What distinguishes it |
|---|---|---|
| ARRDC1 | SF176, PTN008962560 | PSAP motif recruiting TSG101; buds ARMMs from the plasma membrane |
| ARRDC2 | SF48, PTN002597752 | Tandem PPxY motifs (339-PPEY-342, 385-PPLY-388 in Q8TBH0) |
| ARRDC3 | SF49 | Tandem PPxY motifs (346-PPSY-349, 391-PPLY-394 in Q96B67); plasma membrane and endosomes |
| ARRDC4 | SF16, PTN002597758 | Tandem PPxY motifs (350-PPNY-353, 395-PPLY-398 in Q8NCT1); also in shed vesicles |
| ARRDC5 | SF172, PTN008317369, `diverged_from_family: true` | Mammalian testis-specific; **lost all C-terminal PPxY motifs**; required for spermiogenesis |
| TXNIP | SF14, PTN002597762, `diverged_from_family: true` | Redox-active Cys247 switch inhibiting thioredoxin; retains GLUT1/GLUT4 endocytosis |
| Leash | SF167 | Insect; binds Nedd4-family ligases and the Hippo coactivator Yorkie |
| LDB19/ART1 | SF76, PTN000127504 | Shuttles cytosol / TGN / plasma membrane under TORC1-Npr1 phosphoregulation |
| Intracellular fungal ARTs | PTN001341304 (SF168, SF174, SF177) | Ecm21/Csr2, Aly1/Aly2/Art10; constitutive plasma-membrane residence pruned |
| PalF/Rim8 | SF161, PTN001341292, `diverged_from_family: true` | Ambient-pH sensors; no canonical PPxY |

Two of these are genuine loss-of-function divergences rather than additions. **ARRDC5**
lost every PPxY motif, so the canonical HECT-ligase recruitment that defines the family
is secondarily absent; knockout mice are male-sterile with few, immotile, malformed sperm,
and spermiogenesis fails ([PMID:37069147](https://doi.org/10.1038/s41467-023-37735-y),
according to PubMed). **PalF/Rim8** also lacks canonical PPxY motifs and instead binds the
cytosolic tail of the seven-transmembrane pH sensor PalH, is phosphorylated and
ubiquitinated on alkaline exposure in a PalH-dependent manner, and substituting one
conserved arrestin N-terminal serine abolishes both the PalF-PalH interaction and pH
signalling in vivo ([PMID:16099830](https://doi.org/10.1073/pnas.0504776102), according to
PubMed). PalF additionally recruits ESCRT-I Vps23, so ESCRT coupling has arisen at least
twice in this family, independently in fungi and in vertebrate ARRDC1.

TXNIP is the neo-functionalization case: it kept the trafficking job (clathrin-mediated
endocytosis of GLUT1 and GLUT4) and acquired an unrelated enzyme-inhibitor activity on
top, which is why it carries both GO:0004857 and the adaptor terms.

## 4. Taxonomic scope

9,510 taxa, rooted in Eukaryota, with substantial fungal and metazoan radiations. The
scope test splits the ten terms cleanly:

- **Holds across all of it:** GO:0060090 molecular adaptor activity and GO:0031625
  ubiquitin protein ligase binding. These are the two FAMILY_WIDE terms. The adaptor role
  is documented in budding yeast, fission yeast, *Aspergillus*, *Drosophila* and mammals.
- **Clade-restricted:** GO:0004857 and GO:0006979 are Euteleostomi-only (TXNIP);
  GO:1990756 sits at Euteleostomi and Deuterostomia nodes; the ARRDC5 phenotype is
  mammalian.
- **Lost within the tree:** GO:0005886 on the intracellular fungal ART branches.
- **Belongs to another family entirely:** the three PTN000277285 Mediator/Pol II terms.

The pattern worth recording is that this family's conserved core is a *mechanism*
(bridging cargo to a ubiquitin ligase) rather than a compartment or a pathway. Every term
naming a compartment or a specific physiological process in this family turned out to be
clade-restricted, lost somewhere, or unresolved. That is a useful prior for anyone
reviewing the other 27 unexamined subfamilies.

## 5. Over-annotation verdict

**Over-annotating, with one frank misattribution.** Recommended action pattern for genes
matching this family:

- GO:0060090 molecular adaptor activity — **ACCEPT**.
- GO:0031625 ubiquitin protein ligase binding — **ACCEPT**, except for ARRDC5 and
  PalF/Rim8, where the PY motifs are absent; **MARK_AS_OVER_ANNOTATED** there.
- GO:1990756, GO:0030674 — **ACCEPT** on the clades with direct evidence; **MODIFY** from
  the generic parent where only GO:0060090 is supported.
- GO:0004857 enzyme inhibitor activity, GO:0006979 response to oxidative stress —
  **ACCEPT** for TXNIP; **REMOVE** anywhere else they propagate.
- GO:0005886 plasma membrane, GO:0005768 endosome — **KEEP_AS_NON_CORE** on the
  surface-acting clades; **UNDECIDED** for ARRDC5.
- GO:0005737 cytoplasm — **TOO_GENERAL**. The root IBD at PTN000127176 is assessed SOUND
  because every characterized member really does act in a cytoplasmic compartment, but
  `projects/CYTOPLASM.md` sets the gene-level rule: in a eukaryote cytoplasm is never a
  core location and never ACCEPT, and it is TOO_GENERAL wherever the review already
  asserts a compartment GO places under it, which the plasma membrane and endosome rows
  do.
- GO:0005667, GO:0016592, GO:0045944 — **REMOVE**. These describe MED25/PFT1, not any
  PTHR11188 member.

Recommendation to PANTHER: remove the three IBDs at PTN000277285 and retire the stale node
reference, since the node is absent from the 19.0 tree. The PANTHER family name
"ARRESTIN DOMAIN CONTAINING PROTEIN" also invites exactly the domain-on-larger-protein
error the template warns about; "alpha-arrestins" would be more accurate, since these are
whole adaptor proteins rather than proteins that happen to carry an arrestin module.

## Caveats on the evidence base

- 10 of 37 subfamilies were reviewed. The remaining 27, and the bulk of the 24,379
  members, were not examined. Given how often a term here turned out to be
  clade-restricted, the FAMILY_WIDE calls are the ones most exposed to that gap.
- All sixteen PMIDs in the review's reference list are cached under `publications/`, so
  nothing here is blocked on the repository's fetcher. An earlier revision of this file
  said thirteen of them were missing; that was wrong.
- A curator verdict is left open at PTN008513893: a `TOO_DEEP` assessment may be more
  appropriate than the current `UNRESOLVED` for the two ARRDC5 compartment rows, depending
  on whether the node is judged to sit at the wrong depth or merely to lack evidence. That
  is a judgement for the family curator.
