# AKT3 curation notes

## 2026-12-29: initial native-context review

The native fetch yielded 49 GOA rows represented by 48 annotation contexts and two alternative products. All native terms, evidence codes, sources, qualifiers and donor identities are retained. Two independent annotation audits informed the review; unresolved evidence remains explicit. No NEW annotation is proposed.

AKT3 is an ATP-dependent serine/threonine kinase. The catalytic core is supported directly by comparative kinetics, while mitochondrial regulation in human endothelial cells is distinguished from mitochondrial localization and from an unproved direct PGC-1α substrate relationship. Human somatic activating variants support brain overgrowth; pan-phospho-AKT staining is not used as AKT3-specific localization.

Supported CDC37, CASP3, TRAF6 and TTC3 associations remain non-core under the ClinGen project binding rule. The CASP3 paper actually tests recombinant human AKT3 despite an AKT1-focused abstract. Five unresolved proteomic/proximity interactions remain UNDECIDED; absence from an abstract is not a wrong-gene finding. Both proliferation contexts are also UNDECIDED because the independently accessed AKT3 rescue measures MTT viability and the other paper's division-specific experiment remains inaccessible.

The source-specific refinements distinguish the InterPro serine/threonine active site from generic protein kinase activity, VEGF receptor signaling from generic signaling, and endothelial Transwell migration from migration during a demonstrated sprouting event. Cytoplasm is TOO_GENERAL relative to supported cytosol. Broad PAINT intracellular signaling is retained as core: the asserted VEGF pathway and mitochondrial-regulation terms do not entail it in the ontology. Target self-seeding in the migration IBA is legitimate evidence.

See [manual research](AKT3-deep-research-manual.md) for primary-source links, access limits, correction handling and source-version boundaries. This file is authored research, not provider-generated output.

Independent QA and ROOT checked both levels of the HPA record: the current aggregate summary supports plasma membrane and cytosol, while antibody HPA026441 assay tables identify nucleoplasm in several cell lines. The version24 summary independently includes nucleoplasm as approved. These observations support the retained native IDA annotation without mistaking the current summary for the assay record or claiming fresh microscopy analysis. The original cloning-paper protein kinase activity is retained at its informative, source-supported resolution.

The two canonical publication versions already delivered by AKT2 (PMID:20059950 and PMID:21954288) were adopted byte-for-byte before final validation.
