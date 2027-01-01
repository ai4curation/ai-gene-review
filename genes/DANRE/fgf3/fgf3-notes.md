# fgf3 notes (DANRE, P48802)

## 2026-12-13 session log

- Source files were prepared before this session: `fgf3-uniprot.txt` from the EBI Proteins API
  (rest.uniprot.org is blocked here), `fgf3-goa.tsv` from QuickGO via the repo's fetch_goa_data
  (65 rows), and the stub review. No deep-research file; literature research done by hand from the
  GOA-cited cached publications plus Europe PMC REST searches
  (queries: `(fgf3 OR "fgf-3") AND zebrafish AND PUB_YEAR:[2003 TO 2004]`;
  `TITLE:"fgf3" AND TITLE:"otic" AND zebrafish`; `TITLE:fgf3 AND zebrafish AND PUB_YEAR:[2015 TO 2026]`;
  `TITLE:"Fgf3" AND zebrafish AND (lateral line OR neuromast)`; title searches for the papers below).
- Newly cached PMIDs: 11437442, 11959820, 12385757, 12399318, 21831919, 12135921, 12121619,
  24358375 (full text), 25337877 (abstract; FGF in lateral line microlumina, not cited in the YAML
  because the abstract does not name Fgf3). 18583612 and 12668634 were already cached.
- `just phylo` could not run (PANTHER host blocked): IBA reasons say the tree could not be read.
- ZFIN (zfin.org) is blocked from here, so ZFIN publication records could not be checked.
- GO ids authored in core_functions / replacement terms were checked on QuickGO (all live):
  GO:0005111, GO:0008083, GO:0008543, GO:0005576, GO:0043049, GO:0021571, GO:0021572,
  GO:0050769, GO:0021984, GO:0021854.

## Identity

- 256 aa, signal peptide 1-18, secreted [source: file:DANRE/fgf3/fgf3-uniprot.txt "SUBCELLULAR LOCATION: Secreted"].
  FGF7 subfamily with Fgf10 [source: PMID:23404108 "Fgf3 and Fgf10, the subject of this work, belong to the same subfamily, the FGF7 subfamily."].
- lia (t24152) is the null allele used in most mutant work [source: PMID:15229178 "analyzing lia/fgf3 null mutants"].
  Other alleles: t26212 (PMID:24677486), t24149 (PMID:19823566).
- The redundancy seen in the papers below is with fgf8a, fgf10a/fgf10b and fgf24. I did not check
  whether a teleost-duplicate fgf3 paralogue exists; none is used in any cited paper.

## Biochemistry

- [source: PMID:8622866 "Receptor binding experiments indicate that ZFGF3 has a higher affinity for the IIIb rather than the IIIc isoform of FGFR2"]
- [source: PMID:8622866 "These proteins associate strongly with the extracellular matrix but are quantitatively released into the culture medium in the presence of heparin"]
- [source: PMID:8622866 "ZFGF3 shows a restricted mitogenic potential and a reduced transforming activity on NIH3T3 cells compared to XFGF3"]
- In vivo receptors (genetic): [source: PMID:30681411 "Therefore, fgf3 likely signals via fgfr1a and fgfr2 receptors."]
- MAPK: [source: PMID:15342476 "Fgf signals from r4, acting through the MapK pathway, then cooperate with Vhnf1 to activate val expression and subsequent r5 and r6 development."]
- Preprint (not citable as PMID, not in YAML): Durdu et al. 2025, bioRxiv DOI 10.1101/2025.07.24.666518,
  report nuclear accumulation of Fgf3 in producing cells of the lateral line primordium and a
  cell-autonomous repressive role of the nuclear pool. Raised as a suggested question.

## Main developmental roles (with provenance)

- Otic placode induction, with Fgf8:
  [source: PMID:11437442 "Injection of fgf3-MO into ace/ace mutants causes much more severe reduction or complete loss of otic tissue."]
  [source: PMID:12385757 "Joint inactivation of Fgf3 and Fgf8 by mutation or antisense-morpholino injection causes failure of placode formation and results in ear-less embryos"]
  [source: PMID:14757644 "We demonstrate that localized misexpression of either Fgf3 or Fgf8 is sufficient to induce ectopic otic placodes and vesicles, even in embryos lacking Wnt8."]
  fgf3 alone has a small otic effect [source: PMID:24677486 "Loss of fgf3 alone caused only 5% reduction in the size of the otic placode and vesicle"].
- Otic patterning: [source: PMID:21831919 "In lia(-/-) (fgf3(-/-)) mutants, anterior otic character is reduced, but not lost altogether."]
  [source: PMID:12399318 "Thus, the inner ear defects observed in val/val mutants appear to result from ectopic expression of fgf3 in the hindbrain."]
  Utricular macula [source: PMID:17013878 "Otic expression of pax5 requires pax2a and fgf3, mutations in which cause vestibular defects, albeit by distinct mechanisms."]
- Hindbrain r4 signalling centre: [source: PMID:12135921 "Two signaling molecules, FGF3 and FGF8, which are both expressed early in r4, are together required for the development of rhombomeres adjacent to r4, particularly r5 and r6."]
- Epibranchial placodes: induction with Fgf8 from cephalic mesoderm
  [source: PMID:17215310 "zebrafish embryos mutant for fgf3 and fgf8 do not express early EB placode markers, including foxi1 and pax2a"];
  neurogenesis from endoderm [source: PMID:16077091 "Using a morpholino knockdown approach, we find that fgf3 is required for the majority of placode cells to undergo neurogenesis."];
  maturation with Fgf10a [source: PMID:24358375 "Expression analysis and mosaic rescue experiments demonstrate that Fgf3 signal is derived from the endoderm"].
- Pituitary / hypothalamus:
  [source: PMID:15229178 "Fgf3 signaling from the ventral diencephalon is required in a non-cell autonomous fashion to induce the expression of lim3, pit1 and other pituitary-specific genes in the underlying adenohypophyseal progenitor cells."]
  [source: PMID:18514643 "hypomorphic FGF3 down-regulation induces specific defects of pars intermedia POMC cells while pomc, growth hormone and prolactin expression remain intact in the pars distalis"]
  [source: PMID:31036752 "Using three different approaches for genetic manipulation, we identify Fgf3 as the main Fgf ligand critical for development of serotonergic as well as dopaminergic CSF-c cells and arginine vasopressin (avp)-expressing cells located in the posterior hypothalamus."]
- Pharyngeal skeleton: [source: PMID:14651935 "Inhibition of Fgf3 results in the complete absence of cartilage elements that normally form in the third, fourth, fifth, and sixth pharyngeal arches, while those of the first, second, and seventh arches are largely unaffected."]
- Lateral line: [source: PMID:18583612 "fgf3/10 signals localized to the leading zone are required for rosette formation, atoh1a expression, and primordium migration"];
  neuromasts [source: PMID:30681411 "During both homeostasis and regeneration, proliferation is significantly increased in fgf3-/- neuromasts"].

## Reference problems found

- PMID:15228953 is "Muscarinic acetylcholine receptors in the brain of the zebrafish (Danio rerio)
  measured by radioligand binding techniques" (Williams and Messer 2004, Comp Biochem Physiol C).
  ZFIN cites it for four fgf3 IMP rows (GO:0001501, GO:0001708, GO:0009953, GO:0042472; dated
  2004-07-27, the same day as PMID:15229178). QuickGO by reference returns only these rows (on P48802
  and B3DHR1). Recorded as WRONG_REFERENCE, CONFIRMED, requested_change CHECK; intended paper unknown.
- PMID:12642489 (Dougan et al. 2003, Nodal mesendoderm) carries reciprocal fgf3/fgf8a IGI rows to
  otic placode formation; its QuickGO rows on other genes (ctnnb1, ndr1, ndr2) fit the Nodal paper.
  Recorded as a SUSPECTED query; candidate PMID:12668634 (Liu et al. 2003), inferred, not confirmed.

## Decisions

- 65 GOA rows reviewed. MF (growth factor activity, FGFR binding), FGFR signaling, MAPK and extracellular
  region accepted; the FGFR binding IDA is MODIFY to type 2 FGFR binding (GO:0005111), since the paper
  measured FGFR2 IIIb/IIIc binding. ECM IDA kept non-core. IBA cytoplasm kept non-core (cytoplasm policy;
  not overruled without the tree).
- ACCEPT for the best-established, gene-specific developmental roles: otic placode formation (5 rows),
  rhombomere 5 and 6 development, positive regulation of neurogenesis (epibranchial), adenohypophysis
  development, hypothalamus development (2 rows). Other developmental rows KEEP_AS_NON_CORE.
- UNDECIDED: D/V pattern formation from PMID:14757644 and PMID:15228953; positive regulation of Wnt
  signaling (PMID:14757644); locus ceruleus development (PMID:17215310, no independent fgf3 evidence);
  neuron fate specification and oligodendrocyte differentiation (PMID:16256099, Fgf19 paper).
- NOT thyroid gland development (PMID:16680726) kept non-core, deferring to the curator.
- No NEW rows. The cell population proliferation IMP row would be more precise with a negative-effect
  qualifier (fgf3 loss increases neuromast proliferation).

## Could not check

- Full texts of most GOA-cited papers (abstract-only in cache): PMID:15151985, 14757644, 17215310,
  16873584, 16680726, 16256099, 14745965, 12642489 and others.
- The PANTHER tree for the IBA rows; ZFIN publication records.

## 2026-12-13 changes after the second (independent) review

- GO:0005737 cytoplasm (IBA, is_active_in): KEEP_AS_NON_CORE -> MARK_AS_OVER_ANNOTATED (secretory transit
  is not residence; the only intracellular-Fgf3 report is a preprint), with propagation_review as on fgf8a
  and fgf8b. The validator still warns that no fgf3-phylo.yaml is cited; `just phylo` was not run.
- NOT GO:0030878 thyroid gland development (IMP, PMID:16680726): KEEP_AS_NON_CORE -> ACCEPT (deference on a
  negated row; cached abstract is silent on fgf3, nothing contradicts the curation).
- GO:0008283 cell population proliferation (IMP, PMID:30681411): added a WRONG_QUALIFIER source defect for
  ZFIN (acts_upstream_of_or_within -> acts_upstream_of_or_within_negative_effect, PROBABLE).

## 2026-12-13 changes after the PR review

- GO:0005737 cytoplasm (IBA, is_active_in): MARK_AS_OVER_ANNOTATED -> KEEP_AS_NON_CORE, and the
  propagation_review removed. An over-annotation verdict on an IBA row has to quote the PANTHER tree,
  which could not be read here, so it is not known whether fgf3 is itself a seed. Revisit with
  `just phylo DANRE fgf3`.
