# INHBB notes

Human INHBB (P09529), inhibin beta-B chain. Review for LIGANDS_IN_SIGNALING batch 9
(TGF-beta superfamily ligands). No deep-research provider file was available (no API key);
these are my own notes from the cached UniProt record, the cached publications, and
ontology/PubMed lookups.

## Queries run
- OLS `getAncestors` for GO:0005179 (hormone activity), GO:0032924 (activin receptor
  signaling pathway), and `fetch` GO:0046789 (host cell surface receptor binding).
- Reviewed cached abstracts: PMID:3122219, 2575216, 16650820, 12419948, 10320815,
  12697670, 12456957, 12790766, 3754442 (all abstract-only; `full_text_available: false`).
- UniProt P09529 flat file (`INHBB-uniprot.txt`): FUNCTION, SUBUNIT, SUBCELLULAR LOCATION,
  SIMILARITY, PANTHER/InterPro cross-references.

## Identity / family
- Inhibin beta-B chain; AltName activin beta-B chain. Precursor of 407 aa: signal peptide
  (1-28), propeptide (29-292), mature chain (293-407). Secreted
  [source: file:human/INHBB/INHBB-uniprot.txt "SUBCELLULAR LOCATION: Secreted"] (UniProt P09529).
- TGF-beta superfamily, PANTHER PTHR11848 (TGF-BETA FAMILY), subfamily PTHR11848:SF29
  (INHIBIN BETA B CHAIN); cystine-knot cytokine fold [UniProt DR PANTHER / InterPro
  IPR029034].
- Dimer biology: the active ligand is a disulfide-linked dimer.
  [source: file:human/INHBB/INHBB-uniprot.txt "Activin B is a homodimer of beta-B."] (UniProt P09529, CC SUBUNIT) The beta-B subunit also
  pairs with the alpha subunit (INHA) to form inhibin B, and with beta-A (INHBA) to form
  activin AB [source: file:human/INHBB/INHBB-uniprot.txt "Inhibin B is a dimer of alpha and beta-B. ... Activin AB is a dimer of beta-A and beta-B."] (UniProt). Interchain disulfide at Cys371 [UniProt FT DISULFID 371 Interchain].

## Core function (secreted TGF-beta-superfamily ligand / cytokine)
- Activin B (beta-B homodimer) is a secreted signaling ligand. It signals through TGF-beta
  superfamily receptor serine/threonine kinases: type I receptors ACVR1B (ALK4) / ACVR1C
  (ALK7) and type II receptors ACVR2A / ACVR2B / BMPR2, driving SMAD2/3 (and in some contexts
  SMAD1/5/8) phosphorylation [source: file:human/INHBB/INHBB-uniprot.txt "Signals through type I receptor ACVR1C, abundantly expressed in pancreatic beta cells, and type II receptors like ACVR2A or BMPR2"] (UniProt P09529, CC FUNCTION) [source: file:human/INHBB/INHBB-uniprot.txt "Upon ligand binding, these receptors phosphorylate intracellular signaling mediators SMAD2 and SMAD3, which form a complex with SMAD4, translocate to the nucleus, and regulate gene expression"].
- Recombinant activin B is bioactive: [source: PMID:2575216 "Purified activin B was shown to elicit FSH release in an in vitro pituitary assay and trigger the accumulation of hemoglobin in K562 cells. The potency of activin B in both of these assays (ED50 approximately 2 ng/ml) was indistinguishable from that observed for activin A."].
- Chosen core MF per project decision 4: **GO:0005125 cytokine activity** (mirrors TGFB1).
  Cytokine activity and hormone activity (GO:0005179) are both children of GO:0048018 receptor
  ligand activity (confirmed via OLS); hormone activity is a genuine but secondary facet
  (endocrine inhibin-B feedback), kept non-core.
- Core process: **GO:0032924 activin receptor signaling pathway** (IDA, PMID:16650820). The
  family-wide IBA GO:0007178 (cell surface receptor protein serine/threonine kinase signaling
  pathway) is its less-specific ancestor.

## Physiology (downstream, non-core)
- Classic reproductive feedback: activin B stimulates FSH secretion; inhibin B (alpha:beta-B)
  suppresses it. [source: PMID:3122219 "the dimer formed by either two beta A-subunits or two distinct beta A- and two beta B-subunits (homoactivin-A and activin, respectively) possess FSH-stimulating activity"] and [source: file:human/INHBB/INHBB-uniprot.txt "Inhibin B ... inhibiting the secretion of follicle-stimulating hormone (FSH) from the anterior pituitary gland"] (UniProt). Both the positive
  (GO:0046881, self) and negative (GO:0046882, with INHA) FSH-secretion GOA rows are consistent
  with this.
- Inhibin B acts as a competitive activin antagonist at type II receptors and uses the TGF-beta
  type III co-receptor (betaglycan / TGFBR3 / TGFBR3L) to bind them with high affinity
  [source: file:human/INHBB/INHBB-uniprot.txt "Functions as competitive receptor antagonist binding activin type II receptors with high affinity in the presence of the TGF-beta type III coreceptor/TGFBR3L"] (UniProt P09529, CC FUNCTION). NOTE for coordinator: GOA has **no** GO:0034714 (type III TGF-beta
  receptor binding) row and no explicit betaglycan-binding row for INHBB, so the proposed
  non-signalling-co-receptor carve-out (TGFBR3) has no row to apply to in this review. The
  mechanism is documented (above) and would be KEEP_AS_NON_CORE under that carve-out if a
  betaglycan-binding row were ever added. TGFBR3/betaglycan is the inhibin co-receptor; TGFBR3
  lacks a signalling domain (cf. TGFB1 review), so it is a non-signalling co-receptor.
- Antagonism by extracellular binding proteins: activin B is bound and neutralised by
  follistatin (FST) and follistatin-like 3 (FSTL3) [source: PMID:12697670 "Activin B bound to both FS and FSTL-3 at a potency approximately 10-fold lower than that of activin A"]. These are
  secreted antagonists, not receptors (the GO:0005515 FST/FSTL3 IPI rows are bare protein
  binding -> REMOVE per the protein-binding policy; the interaction is recorded in reason and
  in UniProt SUBUNIT).
- Inflammation / wound repair: activin B induced by inflammatory stimuli; role in repair
  [PMID:10320815 review; IEP GO:0009611 response to wounding].
- Metabolic context: INHBB is highly expressed in human adipocytes, down-regulated by weight
  loss, correlated with metabolic risk factors [source: PMID:16650820 "INHBB expression was high in human adipocytes, reduced by weight loss and adipose tissue INHBB mRNA levels correlated to metabolic risk factors"]. Supports the fat-cell / insulin / leptin "cellular response"
  context rows (all non-core, mostly IEA from rodent orthologs).
- Activins A/AB/B suppress hepatocyte growth factor synthesis in lung fibroblasts
  [PMID:12419948 IDA GO:0032686; downstream target-cell output, non-core].

## Annotations needing correction
- **GO:0046789 host cell surface receptor binding (TAS, PMID:12456957)** is wrong. The GO term
  means "Binding to a receptor on the host cell surface" (OLS), i.e. a symbiont/viral activity.
  INHBB is a human secreted ligand, not a symbiont; PMID:12456957 is a review of activin A in
  haemopoiesis. REMOVE with a WRONG_TERM source defect (the intended meaning is ordinary
  receptor ligand activity, GO:0048018). This also removes the basis for the inter-ontology IEA
  **GO:0044650 adhesion of symbiont to host cell** (GO_REF:0000108, WITH/FROM GO:0046789), which
  is REMOVEd as over-propagation of the erroneous term.

## Action summary
- Core MF GO:0005125 cytokine activity (ACCEPT on IBA + TAS rows); core process GO:0032924
  activin receptor signaling pathway; core location GO:0005576 extracellular region.
- GO:0005179 hormone activity, GO:0008083 growth factor activity, GO:0042803 homodimerization:
  genuine but non-core (KEEP_AS_NON_CORE).
- All 5 bare GO:0005515 protein-binding IPI rows (FSTL3, FST, INHA, INHBA, self): REMOVE per
  protein-binding policy (no partner is a signalling receptor; decision-4 MODIFY does not apply).
- GO:0046789 + GO:0044650: REMOVE (wrong-term / over-propagation).
- Developmental, reproductive-physiology, metabolic and "cellular response to X" process rows:
  downstream / context-dependent outputs of the one ligand function -> KEEP_AS_NON_CORE.
- No IBA row is REMOVEd or MARK_AS_OVER_ANNOTATED, so `just phylo` was not required.
