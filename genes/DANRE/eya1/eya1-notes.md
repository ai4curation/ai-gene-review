# eya1 (Danio rerio) review notes

Accession: UniProtKB:Q9W6E8 (TrEMBL, unreviewed; 609 aa; PE 2 transcript level). ZFIN:ZDB-GENE-990712-18.
Zebrafish mutant names for this locus: dog-eared (dog; alleles tm90b and others from the Tuebingen
screen) and adenohypophysis-less (aal).

## Source files

- `eya1-uniprot.txt`: EBI Proteins API text for Q9W6E8 (rest.uniprot.org is blocked here).
- `eya1-goa.tsv`: the repo's own fetch_goa_data against QuickGO; 15 rows (2 IEA, 12 IMP, 1 IGI).
  A QuickGO annotation search on geneProductId=Q9W6E8 (2026-12-13) also returned 15 hits, so no
  ZFIN rows for this gene sit under another accession.
- Publications cached under `publications/`; the original six were pre-fetched, and I added
  PMID:39381636, 10370123, 14752054, 16326145, 17082325 with `ai-gene-review fetch-pmid`. The
  Eya phosphatase papers (PMID:14628053, 14628052, 14628042) and PMID:10490620 were already cached.
- Literature search: Europe PMC REST, queries `(eya1 OR "dog-eared" OR "eyes absent") AND zebrafish`
  and title/abstract restricted variants, plus `eya1 AND zebrafish AND (lateral line OR neuromast)`,
  `(morpholino OR mutant OR knockdown)`, `(pronephros OR kidney OR muscle OR somite)`.
  Full text was available only for PMID:20956555 (PMC3004267) and PMID:39381636 (PMC11459259).
  Kozlowski 2005, Nica 2006 and Whitfield 1996 are abstract-only in the cache.

## Protein

- UniProt places Q9W6E8 in the EYA family of the HAD-like hydrolase superfamily
  [source: file:DANRE/eya1/eya1-uniprot.txt "Belongs to the HAD-like hydrolase superfamily. EYA family."], with PIRSR active-site
  nucleophile at D345 and proton donor at D347 and Mg2+-binding residues D345, D347, D573.
  The C-terminal Eya domain is InterPro IPR006545 / NCBIfam TIGR01658; PANTHER PTHR10190:SF11
  (EYES ABSENT HOMOLOG 1). The N-terminal ~340 residues are largely disordered (MobiDB-lite).
- No biochemical assay of zebrafish Eya1 exists. The phosphatase activity is established for the
  family: [source: PMID:14628053 "Experiments performed in cultured Drosophila cells and in vitro indicate that Eyes absent has intrinsic protein tyrosine phosphatase activity and can autocatalytically dephosphorylate itself."]; [source: PMID:14628052 "Eyes absent is the prototype for a class of protein tyrosine phosphatases that use a nucleophilic aspartic acid in a metal-dependent reaction."];
  [source: PMID:14628042 "We demonstrate that the Eya family has a protein phosphatase function, and that its enzymatic activity is required for regulating genes encoding growth control and signalling molecules"].
- Nuclear localisation is Six-dependent in mammalian cells: [source: PMID:10490620 "Coexpression of Six2, Six4, or Six5 induced nuclear translocation of Eya1, Eya2, and Eya3, which were otherwise distributed in the cytoplasm."]. Coactivator function: [source: PMID:14628042 "The phosphatase function of Eya switches the function of Six1-Dach from repression to activation, causing transcriptional activation through recruitment of co-activators."]. These are mouse/fly studies, not zebrafish.

## Expression (zebrafish)

[source: PMID:10370123 "Transcripts are first detected at the tailbud stage in presumptive cranial placodal precursor cells. Thereafter, eya1 expression continues in anterior pituitary, olfactory, otic, and lateral line placodes."] Also somites, pectoral fins and branchial arches, not pronephros
[source: PMID:10370123 "No expression was found in pronephros or Wolffian duct of the zebrafish renal system."].
In the ear it becomes ventral [source: PMID:10370123 "Within the developing ear, eya1 expression becomes confined to the ventral part of the otic vesicle from where the acoustic ganglion precursor cells arise and the sensory patches differentiate."].

## Function (zebrafish genetics)

- Inner ear and lateral line: dog-eared mutants
  [source: PMID:9007244 "dog-eared mutants show abnormal development of semicircular canals and lack cristae within the ear"] and [source: PMID:9007244 "At least one mutant, dog-eared, shows defects in both the ear and another placodally derived sensory system, the lateral line"].
- Positional cloning: [source: PMID:15572137 "The dog locus encodes the eyes absent-1 (eya1) gene and single point mutations were found in three independent dog alleles, each prematurely truncating the expressed protein within the Eya domain."] MO phenocopy [source: PMID:15572137 "morpholino-mediated knockdown of eya1 gene function phenocopies the dog-eared mutation"]. Hair cell survival
  [source: PMID:15572137 "Eya1 function appears to be primarily required for survival of sensory hair cells in the developing ear and lateral line neuromasts"]; apoptosis in posterior lateral line primordia and
  in cristae-fated otocyst regions.
- Lateral line primordium: [source: PMID:39381636 "We found that mutants produce fewer neuromasts within a truncated lateral line"]; [source: PMID:39381636 "the loss of eya1 does not block primordium migration, but instead creates pronounced defects in its otherwise coherent motion"]; ackr3b (cxcr7b) expression in
  the trailing primordium is strongly reduced while cxcl12a and cxcr4b are normal. The same paper reports
  [source: PMID:39381636 "the survival of mutant neuromasts over the course of 4 days after their deposition was not affected by the loss of eya1"], which qualifies (does not contradict) Kozlowski's hair cell
  survival claim: the deficit arises during primordium migration/deposition, not by later degeneration.
  Allele: eya1^tm90b; also somatic CRISPR (4 sgRNAs) crispants.
- Otic vesicle morphology after MO: [source: PMID:20956555 "We reproduced the previously published results using the same eya1 -specific morpholino and observed an abnormal morphology of the otic vesicle"].
  The Sipl1/Rbck1 binding and coactivation assays in that paper are on mouse proteins.
- Adenohypophysis: aal was isolated in a pituitary screen [source: PMID:14752054 "the fourth, aal, is required for corticotropes, melanotropes, thyrotropes, and somatotropes, but not lactotropes"]. Nica 2006 shows
  aal and dog are eya1 alleles and [source: PMID:16458879 "Eya1 is required for lineage-specific differentiation of adenohypophyseal cells, but not for their survival"]; six1 MO enhances some defects. aal mutants
  also lack somatolactin-beta cells [source: PMID:16326145 "slbeta expression defines a new, additional cell type in zebrafish pituitary that depends on pit1 and aal for its differentiation"] and show reduced
  interrenal steroidogenic gene expression at 5 dpf secondary to corticotrope loss (PMID:17082325).

## Decisions (summary)

- PTP activity IEA: ACCEPT (family-level; catalytic Asp conserved; no zebrafish assay).
- Nucleus IEA: ACCEPT (coactivator location; Six-dependent, mammalian evidence).
- ear morphogenesis (4 IMP rows, PMID:9007244): MODIFY to inner ear morphogenesis and semicircular
  canal morphogenesis, both stated by the abstract.
- otolith development (4 IMP rows, PMID:9007244): KEEP_AS_NON_CORE; abstract does not describe a dog
  otolith phenotype, so deferred to the ZFIN curator who read the full text.
- inner ear morphogenesis IMP (PMID:15572137) and otic vesicle morphogenesis IMP (PMID:20956555): ACCEPT.
- adenohypophysis development (2 IMP + 1 IGI): ACCEPT. Lineage-specific differentiation terms
  (GO:0060128, GO:0060126, GO:0060129) exist, but thyrotrope/somatotrope loss is secondary to failed pit1
  maintenance and melanotrope/gonadotrope terms would also be needed, so the organ term is kept.
- NEW: posterior lateral line development (GO:0048916), IMP, acts_upstream_of_or_within, from
  PMID:39381636 and PMID:15572137. No GOA row covers the lateral line although it is one of the two
  defining dog-eared phenotypes.

## Could not check

- Full text of Kozlowski 2005, Nica 2006, Whitfield 1996 (abstract-only); the ZFIN genotype ids
  (zfin.org is blocked here) and which six1 paralog the six1 morpholinos in the IGI row target.
- PANTHER tree (`just phylo` cannot run); no IBA rows exist for this gene, so nothing hinged on it.
- GO ids authored here were checked live at QuickGO (2026-12-13): GO:0004725, GO:0005634, GO:0042472,
  GO:0048752, GO:0048916, GO:0021984, GO:0071600 are current and not obsolete.

## Second review (2026-12-13)

- otic vesicle morphogenesis IMP (PMID:20956555): ACCEPT kept; reason now explains why it differs from foxi1 and
  dlx3b (KEEP_AS_NON_CORE there): GO:0071600 is part of inner ear morphogenesis (GO:0042472, confirmed on QuickGO),
  which is eya1's core process, whereas the small otic vesicle of foxi1/dlx3b mutants follows from failed otic
  induction, their core role.
- Added a suggested_question on transcription coactivator activity (GO:0003713, confirmed live on QuickGO): the
  core function calls Eya1 a Six coactivator, but only mammalian assays support it, so no row was added and the
  core MF stays the phosphatase.

