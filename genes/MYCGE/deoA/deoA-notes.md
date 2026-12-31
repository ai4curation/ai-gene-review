# deoA (MG051, P47297) notes

UniProt name: "Thymidine phosphorylase" (EC 2.4.2.4, PE 3, no experimental evidence on the
M. genitalium protein). Karr et al. 2012 whole-cell model calls the gene `pdp`
(pyrimidine-nucleoside phosphorylase).

## Literature search (manual; no deep-research provider available)

PubMed MCP queries, 2026-12-02:

- `Mycoplasma pyrimidine nucleoside phosphorylase` -> 23 hits. Relevant:
  PMID:22475552 (M. hyorhinis PyNP kinetics), PMID:24940697 (M. hyorhinis PyNP, nucleoside
  analogues), PMID:24668817 (mycoplasma PyNP; PyNP-deficient M. pneumoniae strain),
  PMID:18555978 (M. hyorhinis "TP" activity in infected cells), PMID:6139361 (M. mycoides
  thymidine (deoxyuridine) phosphorylase activity in extracts), PMID:3038846 (mollicute
  phosphorylases in the synthetic direction with dR-1-P), PMID:8349569 (M. pirum salvage
  gene cluster). The others were cell-culture contamination assays (not informative on the gene).
- `Wang L[Author] Mycoplasma nucleoside` -> 12 hits. Relevant: PMID:24940683 (M. pneumoniae
  TP-deficient mutant, Wang/Schmidl/Stülke), PMID:20860090 (M. pneumoniae thyA mutant; TP
  activity growth-phase regulated). The rest are Ureaplasma kinases.
- `Mycoplasma genitalium nucleotide metabolism nucleoside` -> 4 hits, none on MG051.
- Result: no paper reports an assay of the M. genitalium MG051 protein itself. All function
  statements below rest on orthologs and family signatures.

Cached for this review: PMID:22475552, PMID:24940683, PMID:24668817, PMID:6139361,
PMID:3038846 (all abstract-only).

## Substrate specificity: thymidine phosphorylase or pyrimidine-nucleoside phosphorylase?

- The closest characterised mycoplasma ortholog, the M. hyorhinis enzyme annotated as TP,
  is a PyNP: [source: PMID:22475552 "it prefers uridine (Km=92 μM) as a substrate"] and
  [source: PMID:22475552 "the annotated M. hyorhinis TP belongs to the NP (nucleoside phosphorylase)-II class PyNPs (pyrimidine NPs), and is distinct from the NP-II class TP"].
  Thymidine (Km 473 uM) and deoxyuridine (Km 578 uM) are also substrates.
- MG051 matches NCBIfam TIGR02644 (Y_phosphoryl, the bacterial pyrimidine-nucleoside
  phosphorylase model) and InterPro IPR018090 (pyrimidine-nucleoside phosphorylase,
  bacterial/eukaryotic). In the PANTHER tree its nearest seed is B. subtilis Pdp (P39142,
  41% identity), a pyrimidine-nucleoside phosphorylase.
- M. pneumoniae TP-deficient mutant: [source: PMID:24940683 "Deficiency in TP activity led to increased uptake and incorporation of radiolabeled deoxyuridine and uracil but thymidine uptake was not affected."] and [source: PMID:24940683 "TP is not an essential gene for Mpn survival"].
- Conclusion: MG051 is best described as a pyrimidine-nucleoside phosphorylase (EC 2.4.2.2;
  GO:0016154) acting on uridine, deoxyuridine and thymidine. Thymidine phosphorylase activity
  (GO:0009032, a child of GO:0016154) is true, but UniProt's name and EC 2.4.2.4 are narrower
  than the family evidence supports. Karr's `pdp` name is the better one. I did not add a NEW
  uridine phosphorylase row: the only uridine evidence is the M. hyorhinis ortholog, and
  GO:0016154 already covers it.
- Direction in vivo: mollicutes run phosphorylase reactions in the synthetic direction too
  [source: PMID:3038846 "The pyrimidine nucleobase uracil could also be ribosylated by using either R-1-P or dR-1-P as a donor."] (assayed in other mollicutes, not M. genitalium).

## GOA rows (all IEA/IBA)

- GO:0004645 1,4-alpha-oligoglucan phosphorylase (InterPro2GO from IPR000053): wrong mapping;
  glycogen/starch phosphorylase is an unrelated reaction (same verdict as the human TYMP review). REMOVE.
- GO:0009032 thymidine phosphorylase (IBA, IEA): true; ACCEPT.
- GO:0016154 pyrimidine-nucleoside phosphorylase (IEA, IPR018090): the best-supported MF; ACCEPT, core.
- GO:0016757, GO:0016763: true but uninformative given GO:0016154; TOO_GENERAL.
- GO:0006213 pyrimidine nucleoside metabolic process: ACCEPT. GO:0006206 nucleobase metabolic: KEEP_AS_NON_CORE.
- GO:0005829 cytosol (IBA): soluble enzyme, no TM segment or signal peptide; ACCEPT.

## Whole-cell model (Karr et al. 2012, PMID:22817898)

What it says: [source: PMID:22817898 "In a similar case, DeoD catalyzes the conversion of deoxyadenosine to adenine and D-ribose-1-phosphate; these products can also be produced by the pdp gene product from deoxyuridine. We identified a Pdp kcat range for which the wild type and deoD gene disruption strains produce the same growth rate (Figure 7G)."]

Evidence type: a kcat fitted so the simulated deoD disruption strain matches a measured growth
rate. This is a computational inference; there is no assay of Pdp. It is not evidence for any GO
annotation and supports no NEW row.

Errors in the model's reasoning:
1. Deoxyadenosine phosphorolysis gives adenine and 2-deoxy-alpha-D-ribose 1-phosphate (dR-1-P),
   not D-ribose-1-phosphate.
2. A pyrimidine-nucleoside phosphorylase acting on deoxyuridine gives uracil + dR-1-P. It cannot
   make adenine. "These products" overlap only in the sugar phosphate (dR-1-P). So Pdp can
   substitute for DeoD only if the growth-limiting output of DeoD is dR-1-P (or, run in reverse,
   deoxynucleoside synthesis), not adenine. Adenine supply after loss of DeoD would have to come
   from the medium (APRT salvage), not from Pdp.
3. The two reactions are therefore not interchangeable; the fitted Pdp kcat compensates a
   sugar-phosphate flux in the model, and the stated biochemical rationale is incorrect.

Agreement with annotation: Karr's assignment (`pdp`, pyrimidine-nucleoside phosphorylase acting on
deoxyuridine) agrees with the family-level evidence and is closer than UniProt's "thymidine
phosphorylase".
