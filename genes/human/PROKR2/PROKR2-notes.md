# PROKR2 (prokineticin receptor 2, UniProtKB:Q8NFJ6) review notes

## 2026-12-05 de novo review

### Sources read

- UniProt record `PROKR2-uniprot.txt` (reviewed entry PKR2_HUMAN, 384 aa, seven transmembrane helices,
  rhodopsin-like GPCR).
- Publications cited by GOA: PMID:18826963 (abstract only), PMID:32296183 (full text).
- Additional publications fetched for this review: PMID:17054399 (full text), and abstract-only
  PMID:11886876, PMID:12054613, PMID:12024206, PMID:15772293, PMID:15976302, PMID:16537498, PMID:17202262,
  PMID:17959774, PMID:18559922, PMID:24830383.
- Reactome entries R-HSA-444691, R-HSA-379048, R-HSA-749448, R-HSA-749452.
- `PROKR2-phylo.yaml` (PANTHER 19.0) and `just paint-losses human PROKR2`.
- InterPro entry IPR000611 (API lookup 2026-12-05): "Neuropeptide Y receptor family", mapped by
  InterPro2GO to `GO:0004983`, `GO:0007186` and `GO:0016020`.
- Provider deep research: an OpenScientist run was queued by the coordinator; see the dated entry at the
  end of this file for whether it arrived before the review was finalised.

### What the product is

A rhodopsin-family G protein-coupled receptor for the prokineticins, with prokineticin 2 as its main
ligand.

- Identification: [source: PMID:11886876 "Here we report the cloning and characterization of two closely related G protein-coupled receptors as receptors for prokineticins."] and [source: PMID:11886876 "Expression of prokineticin receptors in heterologous systems shows that these receptors bind to and are activated by nanomolar concentrations of recombinant prokineticins."]
- Independent identification (PROKR2 is I5E): [source: PMID:12054613 "EG-VEGF/prokineticin 1 and a peptide closely related to EG-VEGF, prokineticin 2, are cognate ligands of two orphan G-protein-coupled receptors designated ZAQ (=EG-VEGF/PK-R1) and I5E (=EG-VEGF/PK-R2)."]
- Signalling: [source: PMID:11886876 "Activation of prokineticin receptors leads to mobilization of calcium, stimulation of phosphoinositide turnover, and activation of p44/p42 MAPK signaling pathways that are consistent with the effects of prokineticins on smooth muscle contraction and angiogenesis."]
- Coupling is not Gq-only: [source: PMID:24830383 "We first showed that the wild-type PROKR2 can activate different G-protein subtypes (Gq, Gs, and Gi/o) and recruit β-arrestins in transfected HEK-293 cells."]. UniProt's
  FUNCTION comment still says [source: file:human/PROKR2/PROKR2-uniprot.txt "Exclusively coupled to the G(q) subclass of heteromeric G proteins."]; recorded as an OUTDATED_STATEMENT source defect.
- Ligand selectivity: the long-isoform product PK2beta is at least 10-fold weaker at PROKR2 than PK2
  (PMID:15772293).

GO has no prokineticin receptor activity term. The existing rows give `GO:0004930` G protein-coupled
receptor activity (IBA, IEA), which the row evidence supports and no further; `GO:0008188` neuropeptide
receptor activity would be the nearest more specific term but is not asserted by any row's evidence.

### The neuropeptide Y receptor rows

GOA has `GO:0004983` neuropeptide Y receptor activity by IEA from InterPro IPR000611, and
`GO:0007218` neuropeptide signaling pathway inferred from that row (GO_REF:0000108). PROKR2 matches the
NPY receptor family signature because the prokineticin receptors are the closest relatives of the NPY
receptors by sequence, but its ligands are the prokineticins; none of the receptor papers reports
neuropeptide Y as a ligand. The molecular function row is a wrong electronic mapping (REMOVE, with an
InterPro2GO source defect). The process row is kept as non-core on other grounds: in the suprachiasmatic
nucleus the ligand is a neuron-derived secreted peptide ([source: PMID:17202262 "one potential candidate is the SCN neuropeptide prokineticin 2 (Prok2)"]).

### Disease variants and what they do to the receptor

- Cohort: [source: PMID:17054399 "The mutations in PROK2 were detected in the heterozygous state, whereas PROKR2 mutations were found in the heterozygous, homozygous, or compound heterozygous state."]
- Mechanism classes in vitro (murine Prokr2 in HEK-293): [source: PMID:18826963 "Three mutations (L173R, W178S, P290S) impaired cell surface-targeting of the receptor."]; [source: PMID:18826963 "One mutation (Q210R) abolished ligand-binding."]; [source: PMID:18826963 "Finally, five mutations (R85C, R85H, R164Q, R268C, V331M) presumably impaired G protein-coupling of the receptor."]
- Not dominant negative: [source: PMID:18826963 "This argues against a dominant negative effect of the mutations in vivo."]
- Variants in unaffected people: [source: PMID:18826963 "Many of these mutations were, however, also found in clinically unaffected individuals, thus raising the question of their actual implication in the KS phenotype."]
- Signalling bias: [source: PMID:24830383 "Four mutant receptors showing defective Gq signaling (R85C, R85H, R164Q, and V331M) could still recruit β-arrestins on ligand activation, which may cause biased signaling in vivo."]
- Clinical range: [source: PMID:18559922 "Reproductive phenotypes ranged from absent to partial puberty to complete reversal of GnRH deficiency after discontinuation of therapy."]

### Mouse knockouts

- Olfactory bulb and reproduction: [source: PMID:16537498 "Phenotypic analysis indicated that not Pkr1(-/-)but Pkr2(-/-)mice exhibited hypoplasia of the OB."]; [source: PMID:16537498 "This abnormality was observed in the early developmental stages of fetal OB in the Pkr2(-/-) mice."]; [source: PMID:16537498 "Immunohistochemical analysis revealed that gonadotropin-releasing hormone neurons were absent in the hypothalamus in the Pkr2(-/-) mice."]
- Circadian output: [source: PMID:17202262 "We conclude that Prokr2 is not necessary for SCN cellular timekeeping or entrainment, but it is an essential link for coordination of circadian behavior and physiology by the SCN, especially in defining the onset and maintenance of circadian night."]

Necessary versus performs. Olfactory bulb development: the receptor on migrating progenitors transduces
the PK2 guidance cue, the defect is present in the fetal bulb, and receptors in the same role (ROBO1,
ROBO2, ERBB4, CSF1R) carry `GO:0021772`; a NEW row is proposed by similarity to mouse Prokr2. GnRH neuron
migration and sexual maturation: necessity only, with the same confound as for PROK2 (no olfactory bulb,
no migration route); no term is proposed and the question is a knowledge gap.

### IBA rows (from `PROKR2-phylo.yaml`)

- GPCR activity, plasma membrane, GPCR signaling pathway: PAINT node PTN000662653, a pre-Eumetazoa
  duplication node over 732 leaves; PROKR2 is inside the clade the seeds span and is itself a seed for
  plasma membrane. Not disputed.
- circadian rhythm: node PTN000662878 at Amniota (25 leaves), seeded by mouse Prokr2 (MGI:2181363,
  UniProtKB:Q8K458), a one-to-one ortholog at 94% identity. Not disputed.
- cellular response to hormone stimulus: node PTN001202348 at Eumetazoa (730 leaves), one seed, rat Cckar
  (RGD:2289, UniProtKB:P30551), a paralog at 25% identity joined at a pre-Deuterostomia duplication. The
  seed's hormone is cholecystokinin; nothing about PROKR2 is being inferred beyond "responds to its
  ligand", and its ligands are not classically hormones. Marked as over-annotation, quoting the tree
  summary. No PAINT loss lies on the PROKR2 lineage (the paint-losses tool reports that Q8NFJ6 is not a
  leaf of PTHR24238, the family in UniProt's cross-reference; PANTHER 19.0 places it in PTHR24241:SF125).

### Annotation review decisions (summary)

- GPCR activity (IBA, IEA), GPCR signaling pathway (IBA, IEA), plasma membrane (IBA, IDA, IEA, four
  Reactome TAS): ACCEPT.
- circadian rhythm (IBA), neuropeptide signaling pathway (IEA): KEEP_AS_NON_CORE.
- membrane (IEA): TOO_GENERAL (plasma membrane is asserted).
- neuropeptide Y receptor activity (IEA): REMOVE, with an INTERPRO source defect.
- cellular response to hormone stimulus (IBA): MARK_AS_OVER_ANNOTATED.
- five HuRI protein-binding rows (IGFBP5, GJA8, ADIPOQ, FNDC9, UBE2J1): REMOVE under the protein-binding
  policy.
- NEW: olfactory bulb development (`GO:0021772`).

### Points for disease-mechanism cross-checks

- Heterozygous PROKR2 missense variants are loss-of-function alleles of three kinds (trafficking, ligand
  binding, G-protein coupling) and do not act as dominant negatives in co-expression assays
  (PMID:18826963). Several are found in unaffected relatives and in controls (PMID:17054399), and patients
  can carry a second variant in another gene, so "autosomal dominant PROKR2 Kallmann syndrome" is better
  read as haploinsufficiency with incomplete penetrance and frequent oligogenic contribution.
- Reversal of GnRH deficiency after treatment is reported in carriers (PMID:18559922), which a fixed
  developmental absence of GnRH neurons would not predict.
- UniProt reports that the receptor is a homodimer (PubMed:21161321, not read here).

### Open biological questions

- Does PROKR2 act in GnRH neurons, or is their loss secondary to the olfactory bulb defect?
- Which G protein (Gq, Gs, Gi/o) or arrestin pathway of PROKR2 is the one required for olfactory bulb
  development and for GnRH neuron function?

## 2026-12-05 05:29 UTC: provider deep research did not arrive

This review was made without provider deep research. No `PROKR2-deep-research-openscientist.md` exists in
this folder, and no run log for PROKR2 was written to the coordinator's log directory. The OpenScientist runs
that were started for other genes in the same campaign ended at "agentapi not found in PATH" without
writing a report, so the provider could not be run in this environment. I waited a further 15 minutes after
finishing the review (to 05:28 UTC) and no report or log appeared. The review rests on the UniProt record,
the cached publications listed above, Reactome entries, the PANTHER tree extract and live ontology and
annotation lookups. If a provider report is added later, it should be read against the open questions
above and recorded as a reference with a `reference_review`; nothing in this review quotes one.
