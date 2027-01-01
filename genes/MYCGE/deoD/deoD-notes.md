# deoD (MG049, P47295) notes

UniProt: "Purine nucleoside phosphorylase DeoD-type" (EC 2.4.2.1), HAMAP MF_01627, PE 3; no
experimental work on the M. genitalium protein.

## Literature search (manual; no deep-research provider available)

PubMed MCP queries, 2026-12-02:

- `Mycoplasma purine nucleoside phosphorylase` -> 28 hits. Relevant: PMID:24068428 (first
  cloned and characterised mycoplasma PNP, M. hyorhinis), PMID:3038846 (PNP activity in
  mollicute extracts, synthetic direction with R-1-P/dR-1-P), PMID:8349569 (M. pirum salvage
  cluster). Most others are cell-culture contamination assays that use "adenosine phosphorylase"
  activity as a mycoplasma marker (PMID:6416875, PMID:1902747), consistent with mycoplasmas
  cleaving adenosine to adenine, which mammalian PNP does not do.
- `Mycoplasma pneumoniae purine nucleoside phosphorylase deoD` -> 0 hits.
- `Mycoplasma genitalium nucleotide metabolism nucleoside` -> 4 hits, none on MG049.
- Result: no paper assays the M. genitalium MG049 protein.

Cached for this review: PMID:24068428, PMID:3038846 (abstract-only).

## Biology

- DeoD-type (hexameric, E. coli DeoD-like) PNP accepts 6-oxo and 6-amino purine
  (deoxy)ribonucleosides. The mycoplasma ortholog: [source: PMID:24068428 "Efficient phosphorolysis of natural 6-oxopurine and 6-aminopurine nucleosides was observed, with adenosine the preferred natural substrate"].
- Mycoplasmas lack de novo purine synthesis; PNP feeds purine bases to APRT/HGPRT and can run in the
  synthetic direction [source: PMID:3038846 "All of these organisms had purine-nucleoside phosphorylase activity (EC 2.4.2.1) in the synthetic direction using ribose-1-phosphate (R-1-P) or deoxyribose-1-phosphate (dR-1-P)"] (other mollicutes, not M. genitalium).
- Essentiality: UniProt records "Probably essential, it was not disrupted in a global transposon
  mutagenesis study" (Glass 2006). Karr et al. 2012 nevertheless measured the growth of a deoD
  disruption strain (Figure 7A), so deoD is dispensable under their conditions. The UniProt
  DISRUPTION PHENOTYPE comment looks outdated (Glass 2006 found no insertion; it did not show a failed
  disruption). Not filed as a source defect because I have not seen Karr's strain table (Table S1).

## GOA rows

- GO:0004731 PNP activity (IBA, IEA): ACCEPT, core. PAINT node PTN000477991 (Eubacteria); deoD is
  2 steps below, no duplications; seeds are E. coli/Yersinia DeoD.
- GO:0006152 purine nucleoside catabolic process (IBA): phosphorolysis is nucleoside breakdown; ACCEPT
  (in mycoplasma the products are salvaged rather than degraded further).
- GO:0005829 cytosol (IBA): ACCEPT.
- GO:0003824, GO:0016763, GO:0009116: true but uninformative; TOO_GENERAL.

## Whole-cell model (Karr et al. 2012, PMID:22817898)

[source: PMID:22817898 "In a similar case, DeoD catalyzes the conversion of deoxyadenosine to adenine and D-ribose-1-phosphate; these products can also be produced by the pdp gene product from deoxyuridine."]

- The deoD disruption strain grew at a rate different from the model's prediction; the authors
  reconciled this by fitting a Pdp (MG051) kcat range. That is a parameter fit (computational
  inference), not evidence of function for either gene.
- Chemistry error 1: deoxyadenosine + Pi -> adenine + 2-deoxy-alpha-D-ribose 1-phosphate, not
  D-ribose-1-phosphate (that is the product from adenosine).
- Chemistry error 2: Pdp is a pyrimidine-nucleoside phosphorylase; from deoxyuridine it makes uracil +
  dR-1-P. It never makes adenine. The only shared product is dR-1-P, so Pdp can compensate only the
  sugar-phosphate output of DeoD, not its purine-base output.
- The model's reaction assignment for DeoD (deoxyadenosine phosphorolysis) agrees with the
  DeoD-type PNP annotation; the error lies in the product naming and the overlap argument.
- Model hypothesis worth testing: does a deoD mutant depend on Pdp (double mutant lethal or slower)?
  If the limiting metabolite is adenine, the double mutant should behave like deoD alone.
