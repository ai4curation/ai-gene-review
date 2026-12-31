# REN (human, UniProt P00797) — review notes

Reviewed 2026-12-22. Status DRAFT. All 47 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Renin, a peptidase A1 (pepsin-family) aspartic endopeptidase with catalytic Asp104 and Asp292
(UniProt). Preprorenin loses its signal peptide (1-23) and prosegment (24-66); active renin is
secreted from juxtaglomerular cells. Its only known substrate is angiotensinogen, from which it
releases angiotensin I, the rate-limiting step of the renin-angiotensin system
[source: file:human/REN/REN-uniprot.txt "Renin is a highly specific endopeptidase, whose only known function is to generate angiotensin I from angiotensinogen in the plasma"]
[source: PMID:20927107 "the initiating and rate-limiting step in the angiotensin pathway is the preceding release of angiotensin I, by the enzyme renin, from the amino-terminus of the much larger protein"].
Binding to the (pro)renin receptor ATP6AP2 raises catalytic efficiency and activates ERK1/2
[source: PMID:12045255 "The binding of renin induced a fourfold increase of the catalytic efficiency of angiotensinogen conversion to angiotensin I"].
UniProt says 5-fold for the same paper; the abstract says fourfold (minor discrepancy, not a GO defect).

## Sources and limits

- `REN-uniprot.txt`; cached publications for all nine GOA PMIDs. Full text cached only for
  PMID:20927107 (read). PMID:12045255, 16116425, 26322847 and 7584914 are abstract-only.
  PMID:4289389, 4322712, 4330891 and 4360430 (1967-1973 renin kinetics) have only a title in the
  cache; their EXP rows are accepted on the title, which states the assay, deferring to the curator.
- Reactome entries R-HSA-2022403, 2022412, 2065357 are tracked at HEAD but the `reactome/` directory
  is not in this sparse checkout, so they were read with `git show` but not quoted (the validator
  cannot resolve them). Their titles were filled from the cached display names.
- QuickGO annotation search for mouse Ren1 (P06281) and rat Ren (P08424) to trace the Ensembl
  Compara (GO_REF:0000107) rows. The donors are:
  - mesonephros and male gonad development: mouse IEP from PMID:11145610 (renin mRNA in fetal
    testis / gonad-mesonephros border; read on PubMed, not cached).
  - response to xenobiotic stimulus, cAMP, cGMP: rat IDA from PMID:9671794 (cGMP kinases inhibit
    cAMP-stimulated renin release; read on PubMed). Renin is the measured output.
  - insulin-like growth factor receptor binding: rat IDA from PMID:11247783 (prorenin binding to
    cardiomyocyte mannose 6-phosphate/IGF-II receptors via its M6P glycans; read on PubMed).
  - response to LPS, immobilization stress, cellular response to xenobiotic, juxtaglomerular
    apparatus development: rat IEP rows.
  - signaling receptor binding: rat IPI with Atp6ap2.
  These PMIDs are not cached and are named only here, not quoted in the YAML.
- PubMed searches: `renin[Title] AND (prorenin receptor OR angiotensinogen) AND human[MeSH Terms] AND review[Publication Type]`
  (485 hits; titles scanned, nothing new needed for the GO rows). Metadata for PMID:19664745
  (dominant signal-peptide REN variants, ADTKD4) read on PubMed for the description.
- No PANTHER/phylo extract (PANTHER data unreachable). No IBA row was overruled.
- No provider deep research.

## Decisions

- Core: aspartic-type endopeptidase activity, angiotensin maturation, regulation of blood pressure,
  extracellular region (and external side of plasma membrane when bound to ATP6AP2).
- Endopeptidase, peptidase, proteolysis: TOO_GENERAL (as in the ACE review).
- Gene expression (ARBA): TOO_GENERAL, not REMOVE, because GO places angiotensin maturation under
  gene expression (protein maturation); removing it contradicted the accepted rows.
- Plasma membrane (Reactome TAS) and membrane rows: MODIFY to GO:0009897 external side of plasma
  membrane (renin is soluble and held by the ATP6AP2 ectodomain).
- Regulation of MAPK cascade (IDA): MODIFY to GO:0070374 positive regulation of ERK1 and ERK2 cascade.
- Protein binding with AGT: REMOVE (policy); partner is angiotensinogen, the substrate.
- Kidney development (RTD genetics): KEEP_AS_NON_CORE, consistent with AGT and ACE reviews.
- Rodent IEP/renin-release transfers and IGF receptor binding: MARK_AS_OVER_ANNOTATED.

## Possible follow-ups

- The apical part of cell and collecting-duct extracellular rows (PMID:26322847) rest on full text
  not cached here.
