# WNT11 (O96014) curation notes

Human WNT11, a secreted lipid-modified Wnt-family ligand (signal peptide 1-24, CHAIN 25-354,
palmitoleoylation Ser215; UniProt O96014). Wnt family (PTHR12027, PTN000246517). Binds Frizzled
receptors [source: file:human/WNT11/WNT11-uniprot.txt "Ligand for members of the frizzled family of seven"]. Prototypical non-canonical Wnt (PCP and Wnt/Ca2+-PKC); antagonizes canonical
beta-catenin signaling.

## Core molecular function
- GO:0005109 frizzled binding (IBA; NAS PMID:24431302). Core extracellular ligand activity.
- Secreted, extracellular region / extracellular matrix (UniProt SUBCELLULAR LOCATION).

## Biology
- **Non-canonical / anti-canonical.** WNT11 activates PKC and antagonizes canonical beta-catenin
  signaling [source: PMID:20103596 "Wnt11 antagonized the canonical β-catenin signaling by promoting phosphorylation of β-catenin via PKC activation"] (GO:0090090 negative regulation of canonical
  Wnt signaling, IMP). Planar-cell-polarity (GO:0060071, NAS) and Wnt/Ca2+ modulating
  (GO:0007223, NAS) pathways are its core non-canonical outputs.
- **Cardiac/gastrulation.** Heart field specification, atrial/ventricular septum development
  (IEA orthology); classic convergent-extension Wnt in vertebrates.
- **Developmental expression (human embryo).** Perichondrium of developing skeleton, lung
  mesenchyme, ureteric bud tips and urogenital system, adrenal cortex [PMID:9757009] — skeletal,
  kidney (ureteric bud/mesonephric duct), lung-mesenchyme, adrenal, cloacal septation roles.
- **Cancer.** Non-canonical WNT11 is a tumor-suppressor in HCC (reduces proliferation/migration
  via PKC/RhoA) [PMID:20103596]; promotes neuroendocrine-like differentiation of prostate cancer
  cells [PMID:20219091]; cleft lip/palate genetic association [PMID:18413325].

## Review decisions of note
- GO:0005515 protein binding (IPI; MDFI, keratin-associated proteins, RASSF10, CCNDBP1 etc. from
  high-throughput interactome screens PMID:25416956/30886144/32296183): REMOVE under the
  generic-binding policy — uninformative, does not state the Frizzled/receptor ligand activity.
- GO:0005102 signaling receptor binding (IEA InterPro): TOO_GENERAL (entailed by the asserted
  more-specific GO:0005109 frizzled binding rows).
- GO:0005125 cytokine activity (IBA family root): MODIFY -> GO:0048018 receptor ligand activity.
- GO:0007165 signal transduction (IMP) and GO:0030154 cell differentiation (IEA): TOO_GENERAL —
  more specific non-canonical Wnt signaling / differentiation terms are asserted elsewhere and
  entail these.
- GO:0035556 intracellular signal transduction (IMP) and GO:0030295 protein kinase activator
  activity (IMP, PMID:20219091): MARK_AS_OVER_ANNOTATED — the intracellular PKC/Ca2+ events are a
  downstream consequence of cell-surface receptor engagement, not a direct function of the
  secreted extracellular ligand (experimental IMP retained, not removed).
- GO:0005737 cytoplasm (IDA x2): KEEP_AS_NON_CORE (eukaryotic cytoplasm non-core; secretory pool).
- GO:0060070 canonical Wnt (IBA): KEEP_AS_NON_CORE — WNT11 is non-canonical and antagonizes
  beta-catenin; canonical IBA is a family-level propagation.
