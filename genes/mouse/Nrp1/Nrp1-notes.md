# Nrp1 (mouse, UniProtKB:P97333) review notes

## Search scope and sources

No provider deep research was available for this review (no API keys in this
environment), so the literature work is my own and is recorded here.

- Source set: every PMID cited in the mouse GOA file (38 papers, cached with
  `just fetch-gene mouse Nrp1` and `just fetch-gene-pmids mouse Nrp1`). Full
  text was available in `publications/` for 17 of them (including the key
  PMID:21658587, PMID:21828096, PMID:23639442, PMID:24401374, PMID:24863063,
  PMID:26051942); the rest are abstract-only and were read as abstracts.
- Reactome events cited on the plasma-membrane TAS rows (R-MMU-421140,
  421142, 421143, 421144, 421148, 445078, 9010950; R-NUL-421136/8/9).
- Precedent reviews: genes/human/NRP1, genes/human/NRP2 and
  genes/human/FGFRL1 (merged), for the handling of the kinase-entailing
  ligand-named receptor terms.
- The UniProt record (P97333) and the PANTHER 19.0 tree extract
  (`Nrp1-phylo.yaml`, `just phylo mouse Nrp1`).
- Ontology checks were made against the local GO sqlite build (labels,
  definitions, parents).

## Protein

Single-pass type I transmembrane glycoprotein, 923 aa: signal peptide 1-21,
extracellular 22-856 with CUB 1 (27-141), CUB 2 (147-265), F5/8 type C 1
(275-424), F5/8 type C 2 (431-583) and MAM (645-811), transmembrane helix
857-879 and a 44-residue cytoplasmic tail (880-923) [UniProt P97333 FT lines].
No kinase or other catalytic domain.

## The GO:0005021 rows (receptor-kinase ruling)

GO:0005021 vascular endothelial growth factor receptor activity is_a
GO:0004714 transmembrane receptor protein tyrosine kinase activity (local GO).
Under the GO maintainer ruling for this batch the ligand-named receptor terms
stay under the RTK class, so annotating a kinase-less neuropilin to GO:0005021
asserts a kinase it does not have. Three mouse rows carry it: IMP (BHF-UCL,
PMID:21658587), IBA (GO_Central) and IEA (InterPro2GO, IPR014648).

### PMID:21658587 (Erskine et al. 2011, Neuron; full text read)

The mouse evidence differs from the human precedent here. Erskine et al. show
that VEGF164 acts through NRP1 on retinal ganglion cell (RGC) axons to promote
crossing at the optic chiasm, and that this is independent of FLK1 (VEGFR2):

- "We conclude that VEGF164 promotes the growth of presumptive contralaterally
  projecting RGC axons through its receptor, NRP1" [PMID:21658587].
- "We conclude that VEGF164 signals through NRP1 in embryonic RGC axons
  independently of FLK1" [PMID:21658587]; Flk1 was not obviously expressed in
  E12 RGCs and a FLK1-blocking antibody did not inhibit the response.
- Ligand specificity: the NRP1-binding VEGF164 isoform promotes growth and
  turning, "the FLK1-binding VEGF120 isoform did not promote axon growth or
  growth cone turning in vitro" [PMID:21658587]; "VEGF164 binds the b1 domain"
  [PMID:21658587].

So this row does not support GO:0015026 coreceptor activity in the sense of
presenting VEGF to VEGFR2 (the primary receptor partner in RGCs is unknown);
what it supports is isoform-specific VEGF164 reception by NRP1. Decision:
MODIFY to GO:0038085 vascular endothelial growth factor binding (already
carried by mouse Nrp1 by IPI, PMID:24401374), with a WRONG_TERM source
defect for the assigning group. A similar KDR-independent VEGF164/NRP1
signal promotes GnRH neuron survival [source: PMID:21828096 "it occurs independently of KDR, the main VEGF receptor in blood vessels"].

### IBA and IEA rows

Handled as in human NRP1/NRP2: MODIFY to GO:0015026 coreceptor activity, with
the mouse endothelial evidence that NRP1 complexes with VEGFR2 after binding
VEGF [source: PMID:24863063 "NRP1 associates with the receptor tyrosine kinase VEGFR2 after binding the vascular endothelial growth factor A (VEGF) to enhance arteriogenesis"] and promotes VEGFR2 trafficking [PMID:23639442]. The
InterPro2GO mapping IPR014648 -> GO:0005021 gets the same CHECK source defect
as on human NRP1.

## Other decisions worth recording

- GO:0005096 GTPase activator activity (two IEA rows, Ensembl/MGI transfers
  of the human BHF-UCL IMP row from PMID:26051942): REMOVE. The paper measures
  GTP-bound CDC42 (activation), not GAP activity; the human source row was
  removed in genes/human/NRP1 with a WRONG_TERM defect.
- SynGO rows from PMID:16540575 (postsynapse organization, glutamatergic
  synapse, postsynaptic membrane): kept as non-core. The human review marked
  the electronic transfers of these rows over-annotated for lack of human
  evidence; in mouse they are direct IDA/IMP, and the abstract reports NRP-1
  on dendrites and colocalising with PSD-95 after Sema3A [PMID:16540575].
- GO:0005883 neurofilament (IDA, PMID:15814794, abstract-only): marked
  over-annotated; NRP1 is a type I membrane protein, not an intermediate
  filament component. Likely an axon co-stain with a neurofilament marker.
- GO:0016477 cell migration (IMP, PMID:15376331): MODIFY to GO:0002042 cell
  migration involved in sprouting angiogenesis; the paper is on tip cell
  guidance in hindbrain sprouting angiogenesis.
- NOT GO:0003253 (PMID:26053665): accepted; the abstract places the
  requirement in OFT endothelium activated by neural-crest SEMA3C, consistent
  with NRP1 not being needed in the migrating crest cells themselves.
- Electronic transfers of human-only claims without mouse evidence
  (GO:0046718 symbiont entry into host cell; GO:0005576 extracellular region,
  which rests on human soluble isoforms; GO:0005829 cytosol, whose human
  source row was judged over-annotated): marked over-annotated.

## Open questions

- What transduces the FLK1/KDR-independent VEGF164-NRP1 signal in RGC axons
  and GnRH neurons? Neither paper identifies the partner. The NRP1 cytoplasmic
  domain is dispensable both for angiogenesis [PMID:21852397] and for the GnRH
  neuron survival response: Cariboni et al. state that "loss of the NRP1
  cytoplasmic domain does not impair GnRH neuron survival" and conclude "an
  unidentified co-receptor might be required to activate AKT and ERK signalling
  in these neurons" [PMID:21828096]. So the transducing co-receptor remains
  unknown — the basis of the knowledge_gaps entry in the review.
