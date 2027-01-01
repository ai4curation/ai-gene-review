# TACR1 manual notes

- `just deep-research-falcon human TACR1 --fallback perplexity-lite` failed in this
  checkout because the Falcon provider was unavailable and the fallback Perplexity
  provider was unavailable too. I therefore reviewed TACR1 manually from the cached
  GOA PMIDs, the UniProt record, the Reactome event summaries and the existing
  `interpro/panther/PTHR46925/PTHR46925-review.yaml` family review.
- Core function: TACR1/NK1R is the substance-P-preferring tachykinin class-A GPCR.
  Human cloning/expression data showed substance P binding and substance-P-induced
  phosphatidylinositol metabolism, and UniProt summarizes the ligand rank order as
  substance P > neurokinin A/substance K > neurokinin B/neuromedin-K from
  PMID:1718267.
- The direct activity rows to `GO:0016496` and `GO:0004995` should be kept. The
  InterPro row to generic `G protein-coupled receptor activity` is also true at
  that signature's level and should not be force-refined to a substance-P-specific
  term without row-local evidence.
- TACR1 can signal through Gq/PLC/calcium as its central tachykinin output, and
  PMID:11279104 also supports a Gs/cAMP-active receptor state in NK1R-Galpha(s)
  fusions. I treated adenylate-cyclase signaling as a real but secondary output.
- PMID:17437961 detected NK1, NK2 and NK3 receptor proteins in human spermatozoa
  and found that tachykinins increased progressive motility in an NK antagonist-
  sensitive way. The existing PTHR46925 family review treats the corresponding
  PAINT rows as weak but sound for human receptors, so the sperm-midpiece and
  sperm-motility rows are non-core, not removed.
- Most `GO_REF:0000107` rows on TACR1 are orthology transfers from rat or mouse
  phenotypes of NK1R stimulation or knockout. I kept rows as non-core when a
  fetched donor abstract showed an NK1R-mediated tissue or cellular output, and
  marked them over-annotated when the transferred process was an organism-level
  behavior, exposure/assay context or regulation of receptor expression rather
  than a reusable tachykinin receptor process.
- `PMID:10611312`, cited on a PINC TAS plasma-membrane row, is the Rad/NM23 paper
  "Interaction of the Ras-related protein associated with diabetes rad and the
  putative tumor metastasis suppressor NM23 provides a novel mechanism of GTPase
  regulation." The plasma-membrane assertion is true for TACR1, but that PMID is
  the wrong support and was recorded as a source defect on the row.

## 2026-12-07 Ensembl Compara donor receipts

These receipts document the transferred donor row behind each Ensembl Compara
process row checked during the over-annotation sweep. The donor PMIDs are from
QuickGO lookups of the rat or mouse ortholog on 2026-12-07; fetched donor
abstracts that directly supported NK1R-mediated tissue or cellular outputs were
kept as non-core, while the remaining receipts support row-specific
over-annotation calls without claiming the unread donor mechanisms.

- GO:0002118 aggressive behavior: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:17678879.
- GO:0003051 angiotensin-mediated drinking behavior: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:9437747.
- GO:0007611 learning or memory: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:21611833.
- GO:0007616 long-term memory: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:19071162.
- GO:0008217 regulation of blood pressure: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18938661.
- GO:0008306 associative learning: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:19071162.
- GO:0009725 response to hormone: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18195491.
- GO:0010193 response to ozone: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18390473.
- GO:0010996 response to auditory stimulus: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18178320.
- GO:0014910 regulation of smooth muscle cell migration: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:21777465.
- GO:0032224 positive regulation of synaptic transmission, cholinergic: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:17949415.
- GO:0032230 positive regulation of synaptic transmission, GABAergic: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:19261870.
- GO:0032355 response to estradiol: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:10342838.
- GO:0032570 response to progesterone: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:10342838.
- GO:0035094 response to nicotine: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18037142.
- GO:0035106 operant conditioning: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:17324063.
- GO:0042713 sperm ejaculation: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:19170843.
- GO:0042755 eating behavior: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:17141213.
- GO:0045471 response to ethanol: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18555214.
- GO:0045760 positive regulation of action potential: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18440151.
- GO:0045777 positive regulation of blood pressure: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18337316.
- GO:0045778 positive regulation of ossification: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:17204323.
- GO:0045907 positive regulation of vasoconstriction: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18602450.
- GO:0046887 positive regulation of hormone secretion: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:15613740.
- GO:0048266 behavioral response to pain: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18407414.
- GO:0048660 regulation of smooth muscle cell proliferation: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:21777465.
- GO:0050671 positive regulation of lymphocyte proliferation: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18621988.
- GO:0050679 positive regulation of epithelial cell proliferation: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18390473.
- GO:0051496 positive regulation of stress fiber assembly: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:17435548.
- GO:0051602 response to electrical stimulus: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18440496.
- GO:0060083 smooth muscle contraction involved in micturition: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:18945947.
- GO:0070472 regulation of uterine smooth muscle contraction: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from mouse Tacr1/P30548; the corresponding experimental donor row cites PMID:15647454.
- GO:0070474 positive regulation of uterine smooth muscle contraction: QuickGO donor check on 2026-12-07 found that the human TACR1 Ensembl `GO_REF:0000107` row was transferred from rat Tacr1/P14600; the corresponding experimental donor row cites PMID:12390879.
