# AKT3 curation notes

## 2026-12-29: initial native-context review

The native fetch yielded 49 GOA rows represented by 48 annotation contexts and two alternative products. All native terms, evidence codes, sources, qualifiers and donor identities are retained. Two independent annotation audits informed the review; unresolved evidence remains explicit. No NEW annotation is proposed.

AKT3 is an ATP-dependent serine/threonine kinase. The catalytic core is supported directly by comparative kinetics, while mitochondrial regulation in human endothelial cells is distinguished from mitochondrial localization and from an unproved direct PGC-1α substrate relationship. Human somatic activating variants support brain overgrowth; pan-phospho-AKT staining is not used as AKT3-specific localization.

Supported CDC37, CASP3, TRAF6 and TTC3 associations remain non-core under the ClinGen project binding rule. The CASP3 paper actually tests recombinant human AKT3 despite an AKT1-focused abstract. Five unresolved proteomic/proximity interactions remain UNDECIDED; absence from an abstract is not a wrong-gene finding. Both proliferation contexts are also UNDECIDED because the independently accessed AKT3 rescue measures MTT viability and the other paper's division-specific experiment remains inaccessible.

The source-specific refinements distinguish the InterPro serine/threonine active site from generic protein kinase activity, VEGF receptor signaling from generic signaling, and endothelial Transwell migration from migration during a demonstrated sprouting event. Cytoplasm is TOO_GENERAL relative to supported cytosol. Broad PAINT intracellular signaling is retained as core: the asserted VEGF pathway and mitochondrial-regulation terms do not entail it in the ontology. Target self-seeding in the migration IBA is legitimate evidence.

See [manual research](AKT3-deep-research-manual.md) for primary-source links, access limits, correction handling and source-version boundaries. This file is authored research, not provider-generated output.

Independent QA and ROOT checked both levels of the HPA record: the current aggregate summary supports plasma membrane and cytosol, while antibody HPA026441 assay tables identify nucleoplasm in several cell lines. The version24 summary independently includes nucleoplasm as approved. These observations support the retained native IDA annotation without mistaking the current summary for the assay record or claiming fresh microscopy analysis. The original cloning-paper protein kinase activity is retained at its informative, source-supported resolution.

The two canonical publication versions already delivered by AKT2 (PMID:20059950 and PMID:21954288) were adopted byte-for-byte before final validation.

### PR10824 follow-up (2026-12-29)

The InterPro protein-kinase row remains MODIFY to the serine/threonine class supported by its own active-site signature; the cloning-paper TAS row remains ACCEPT at the resolution of its accessible abstract. Independent QA identified that making both ACCEPT would conflict with the maintainer ruling of 2026-11-14, which explicitly prefers a supported refinement even when the deeper term is already carried. The remaining action-consistency advisory is therefore deliberate and explained in both reasons. The sprouting-qualified migration claim is MARK_AS_OVER_ANNOTATED because the inspected study separates Transwell migration from Matrigel tube formation, and its supported non-core migration claim already occurs elsewhere. No decomposition replacement is proposed. Nucleoplasm remains on the native accepted localization rows, but is removed from core-function locations because localization alone does not demonstrate the declared core activity there. Intracellular signal transduction, already accepted as core, is now explicit in the core block. Reactome cytosol labels are identified as curated provenance, with HPA as the independent localization line. A membrane-pool question records the unresolved context. These decisions supersede earlier notes describing nucleoplasm as a core-function location; the original source-specific kinase refinement is retained.

The repository-wide VCP title failure occurred on the old synthetic merge using main62a75383. Main8880e02 already corrects that sidecar title; this branch rebases onto that fix without modifying VCP or any publication source.
