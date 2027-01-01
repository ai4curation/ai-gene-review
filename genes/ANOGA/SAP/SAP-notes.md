# SAP manual literature notes

Automated deep research was not available in the SAP checkout: Falcon and the
perplexity-lite fallback both exited immediately because the installed
`deep-research-client` providers exposed only `claude_code`. This note records
the manual literature review for `A0A1S4GMU2`, the UniProtKB/Swiss-Prot
`SAP_ANOGA` entry.

## Primary evidence

- Arora et al. named `AGAP004803` as *Anopheles gambiae* sporozoite-associated
  protein after a salivary sporozoite mass-spectrometry screen and detected the
  protein in uninfected and *Plasmodium berghei*-infected mosquito saliva
  [source: PMID:34903042 "Mass spectrometry analysis of sporozoites that were collected from the saliva of Plasmodium-infected mosquitoes led to the identification of AGAP004803, which has now been named Anopheles gambiae sporozoite-associated protein (AgSAP). Although AgSAP was present in saliva from uninfected as well as Plasmodium berghei-infected A. gambiae mosquitoes"].
- Native AgSAP was detected on the surface of most *P. berghei* salivary-gland
  sporozoites by antibody staining and flow cytometry, recombinant AgSAP bound
  *P. berghei* sporozoites while two His-tagged control proteins did not, and
  anti-AgSAP staining also detected the protein on *P. falciparum* sporozoites
  isolated from infected mosquitoes [source: PMID:34903042 "AgSAP was found to bind to sporozoites, as observed using fluorescence microscopy, while no such binding was seen with IL-15 or PGLYRP1"].
- Endogenous AgSAP expression matters during mosquito-borne challenge: >90%
  salivary-gland RNAi knockdown in *P. berghei*-infected mosquitoes reduced the
  mouse liver parasite burden after bites, while AgSAP immunization or passive
  antiserum also reduced the burden [source: PMID:34903042 "After the silencing of AgSAP, the bites from infected Anopheles mosquitoes caused a 2-fold reduction in the Plasmodium burden in the mouse liver"].
- Recombinant AgSAP directly bound heparan sulfate in an ELISA, bound Jurkat
  cells that carry heparan sulfate proteoglycans more strongly than mosquito
  GILT or PGLYRP1 control proteins, inhibited the PMA-ionomycin Jurkat NFAT/TNF
  response, and reduced multiple inflammatory readouts after intradermal
  injection into mouse ears [source: PMID:34903042 "In an ELISA, we show that recombinant AgSAP binds to heparan sulfate"].

## GO curation notes

`A0A1S4GMU2` has no PANTHER family cross-reference in the 2026-11-04 UniProt
entry, so the lack of IBA is a PANTHER classification/family-coverage gap rather
than a terminal propagation gap from an existing PAINT family.

UniProt curates AgSAP as secreted based on the Arora et al. saliva and
sporozoite-surface evidence, but the entry has no `FT SIGNAL` or transmembrane
feature. The secretion route is therefore unresolved, and the protein's papilin
homolog name in some anophelines may reflect a domain-level annotation inherited
from extracellular matrix proteins rather than a classical signal-peptide model.

The heparan sulfate ELISA supports adding `GO:1904399 heparan sulfate binding`.
The authors also connect that activity to mammalian heparan sulfate
proteoglycans through a Jurkat cell-binding assay, but the purified binding
assay was to heparan sulfate itself, and the cell assay did not remove or
compete heparan sulfate proteoglycans. The narrower ligand term is therefore a
better fit than `GO:0043395 heparan sulfate proteoglycan binding`.

AgSAP also binds *P. berghei* and *P. falciparum* sporozoites, but the parasite
ligand is unknown and could be a protein, glycan, or other surface molecule.
That makes `GO:0140272 exogenous protein binding` too specific for the
sporozoite-side interaction. The Plasmodium transmission effect is clear from
RNAi, immunization, passive antiserum, and recombinant co-injection experiments,
so the review adds `GO:0051851 host-mediated perturbation of symbiont process`,
parallel to the curated SAMSP1 row, rather than a precise parasite-development
term.

The Jurkat and mouse-ear AgSAP-addition assays support a separate vertebrate
host-defense term. The review uses `GO:0052031 symbiont-mediated perturbation
of host defense response` because `GO:0050728 negative regulation of
inflammatory response` is a vertebrate-side process and would be misframed as an
ordinary single-species inflammatory response on an Anopheles gene product.
