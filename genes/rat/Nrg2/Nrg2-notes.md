# Nrg2 (rat, UniProtKB:O35569) review notes

## Literature search scope (2026-12-10)

No provider deep research was available for this review. I worked from:

- The cached abstracts of every PMID cited in the GOA file: PMID:9348101 (Higashiyama 1997, NTAK
  cloning), PMID:12466964 (Hobbs 2002, NRG isoform activities), PMID:24218551 (Mitchell 2013,
  ErbB4 and GABAA currents), PMID:26674872 (Lee 2015, NRG2 bidirectional signaling). All four are
  abstract-only in `publications/`.
- The UniProt record (`Nrg2-uniprot.txt`) and the PANTHER tree extract (`Nrg2-phylo.yaml`).
- Europe PMC search "neuregulin-2 NTAK ErbB4 ligand" (no new primary rat data beyond the above).

## What Nrg2 is

Rat Nrg2 (NTAK, neural- and thymus-derived activator for ErbB kinases) is a member of the EGF
family of growth factors. The precursor is a type I transmembrane protein with an Ig-like domain
and an EGF-like domain in the ectodomain; proteolytic release yields a soluble ligand.

- [source: PMID:9348101 "A novel member of the epidermal growth factor (EGF) family, the neural- and thymus-derived activator for ErbB kinases (NTAK), has been purified and cloned."]
- [source: PMID:9348101 "The soluble 46 kDa form binds directly to ErbB3 and B4, but not to ErbB1 or B2."]
- [source: PMID:9348101 "NTAK, however, transactivates ErbB1 and B2 via heterodimerization with ErbB3 or B4."]
- [source: PMID:12466964 "Neuregulin2alpha and Neuregulin2beta stimulate ErbB3 tyrosine phosphorylation and coupling to biological responses."] and Neuregulin2beta, not alpha, stimulates ErbB4.
- [source: PMID:26674872 "For GABAergic synaptogenesis, the extracellular domain of NRG2 acts as a ligand for a receptor on GABAergic neurons."]; the intracellular domain mediates reverse signaling for
  dendrite outgrowth and glutamatergic synapse maturation.

## The receptor-term row (GO:0005006, IDA, RGD, PMID:9348101)

GO:0005006 epidermal growth factor receptor activity is_a GO:0004714 transmembrane receptor protein
tyrosine kinase activity: it means "being an EGF-family receptor tyrosine kinase". NTAK is the
ligand in this paper, and the paper explicitly reports that it does not bind ErbB1 (EGFR). The row
is wrong as annotated. The same paper supports receptor ligand activity (GO:0048018) and direct
binding of ErbB3 and ErbB4. Decision: MODIFY to GO:0048018, with a WRONG_TERM source defect to RGD
at CONFIRMED confidence: the abstract itself defines NTAK as the ligand and names the receptors it
binds, so nothing in the unread full text could make it a receptor tyrosine kinase.

The sibling rows from the same paper:
- GO:0005154 EGF receptor binding: GO places ErbB-3 and ErbB-4 class receptor binding beside, not
  under, this term, so it reads as binding ErbB1/EGFR, which the abstract excludes. MODIFY to
  GO:0043125 + GO:1990631; source defect to RGD.
- GO:0007173 EGF receptor signaling pathway: defined as initiated by ligand binding to EGFR (ERBB1).
  NTAK reaches ErbB1 only by heterodimer transactivation. MODIFY to GO:0038130 ERBB4 signaling
  pathway and GO:0038129 ERBB3 signaling pathway.

## Other observations

- The ISO nucleoplasm/nucleolus rows come from human NRG2 (O14511) and rest on a single
  subcellular-location source; there is no rat evidence for nuclear NRG2. Marked over-annotated.
- The IBA "intracellular signal transduction" row is plausible only through reverse signaling by
  the intracellular domain (PMID:26674872); kept as non-core.
