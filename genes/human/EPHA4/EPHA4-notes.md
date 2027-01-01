# EPHA4 (P54764) curation notes

## Research scope (2026-12-11)

No provider deep-research file exists; no deep-research API was available. Literature work by
hand:

- Read every cached publication cited by the GOA file. Full text available: PMID:19836338,
  19875447, 23812375, 28514442, 33961781, 35384245, 35922511. Abstract only: PMID:12775584,
  22996586, 24217950, 26552760, 26871627, 28795314, 29093007, 31150684, 31439799.
- PubMed query `EphA4[Title] AND amyloid[Title]` (5 hits); fetched PMID:24658113.
- Read the abstract of PMID:19086003 (rat EphA4 immuno-EM; source of the rat mitochondrial outer
  membrane row behind the Ensembl projection), not cached.
- QuickGO query of the rat ortholog D3ZZK3 for the cytoplasm, glial cell migration and
  mitochondrial outer membrane rows.
- UniProt P54764 and `EPHA4-phylo.yaml` (PTHR46877:SF18).

## Ligand class: both

- EPHA4 binds both classes with high affinity [source: PMID:19836338 "is the only currently known class A Eph receptor that binds both A and B class ephrins with high affinity"] (structures with ephrin-A2 and ephrin-B2); EphA4/ephrin-B2 complex [PMID:19875447]; complexes with ephrin-B3 and
  ephrin-A5 [PMID:23812375].
- GO:0005004 and GO:0005005 rows (IEA, ISS, IBA) are all ACCEPTED. The GO:0005005 IBA seeds
  include mouse Epha4, the one-to-one ortholog.
- GO:0005003 IDA PMID:19836338 MODIFIED to both GO:0005004 and GO:0005005; GO:0005003 IDA
  PMID:12775584 (ephrin-A1 stimulation, Vsm-RhoGEF) MODIFIED to GO:0005004. The IEA GO:0005003
  row stays general (expected same-term warning).
- Protein binding rows with ephrin-A partners MODIFIED to GO:0005004, with ephrin-B partners
  (EFNB1, EFNB2, EFNB3) to GO:0005005, with EPHB2 to GO:0046875; FABP1, UMPS and the redundant
  ARHGEF15 row REMOVED.

## Rows judged over-annotated

- GO:0005741 mitochondrial outer membrane (Ensembl from rat): the rat source abstract reports
  plasma membrane and biosynthetic organelles, not mitochondria; implausible for a type I TM
  receptor.
- GO:0017148 negative regulation of translation (ISS, PMID:31439799): EphA4 kinase used in vitro
  to phosphorylate CAPRIN1 in condensate assays.
- GO:1900038 negative regulation of cellular response to hypoxia (IMP, PMID:31150684): the assay
  measures neuronal viability after oxygen-glucose deprivation.

## Unverifiable

- GO:0001540 amyloid-beta binding (TAS, PMID:26871627): the review abstract does not mention
  EPHA4. Amyloid-beta oligomers activate EPHA4 [source: PMID:24658113 "EphA4 tyrosine phosphorylation (activation) is increased in cultured neurons and synaptoneurosomes exposed to AβOs"], but
  activation is not binding. UNDECIDED.

## Cancer-line phenotypes

- miRNA-target studies give opposite signs in different lines (breast: EPHA4 promotes migration,
  PMID:28795314; melanoma and hepatoma: EPHA4 restrains migration, PMID:29093007, PMID:22996586).
  All kept as non-core context-dependent phenotypes.

## Duplicate GOA row collapsed

- `EPHA4-goa.tsv` lines 87 and 141 are the same UniProt ISS row (GO:0005886 plasma membrane,
  GO_REF:0000024, With/From UniProtKB:Q03137), differing only in date (20251027 vs 20110819). The
  review keeps one row for it deliberately (149 reviewed rows for 150 GOA lines); it is a duplicate
  in the export, not a distinct claim, so no source defect is filed.
