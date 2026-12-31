# pax2a (zebrafish) review notes

Gene: pax2a (synonyms noi, pax2.1, pax[zf-b], pax[b]); ZFIN:ZDB-GENE-990415-8; UniProtKB Q90268 (PAX2A_DANRE, Swiss-Prot).
Module context: zebrafish inner ear and lateral line sensory organ development. The gene was judged on its own evidence.

## Source files

- `pax2a-uniprot.txt`: UniProt flat file fetched from the EBI Proteins API (rest.uniprot.org is blocked here).
- `pax2a-goa.tsv`: GOA rows from the repository's `fetch_goa_data` against QuickGO. It holds 15 rows filed on Q90268
  (IBA, IEA, IDA/NAS/IMP from Lun and Brand 1998) and 55 ZFIN rows that GOA files under the TrEMBL isoform entry
  A0A8M6Z1K8 (same gene). All 70 rows are reviewed in `pax2a-ai-review.yaml` against Q90268.
- The stub review and the PMID cache were prepared before this review. PMID:1811936 (the cloning paper, cited by
  UniProt) was missing from the cache and was fetched with `ai-gene-review fetch-pmid`. Further papers fetched:
  PMID:12070097, PMID:12117823, PMID:15604103, PMID:22745314, PMID:36244503, PMID:37171017, PMID:39332789
  (found with Europe PMC title searches for pax2a/pax2.1/no isthmus with otic, ear, hair cell, lateral line,
  binding, target and enhancer).

## Identity and structure

- Cloned as pax[zf-b], "which most probably is a direct homologue to the mouse Pax2 gene"; the protein "contains a
  paired box, an octapeptide, but no homeobox" [PMID:1811936].
- noi is the pax2a gene: "Presence of pax-b RNA, and absence of pax-b protein, together with the observation of
  genetic linkage and the occurrence of a point mutation, show that noi mutations are located in the pax-b gene"
  [PMID:9007239]. At least 12 splice variants; noi alleles form a series from null to weak [PMID:9671579].
- Two zebrafish Pax2 genes: "the zebrafish contains two Pax2 genes, the previously known Pax[b] gene (here renamed as
  Pax2.1) and a novel Pax2.2 gene" [PMID:9671580]. pax2.2 = pax2b. All papers below were checked to be about
  pax2a/pax2.1/noi, not pax2b.
- Nuclear: the protein "is detectable as a nuclear antigen in all the regions of the embryo that transcribe the gene"
  [PMID:1361000].
- Paired DNA-binding domain residues 19-145 (PROSITE ProRule) in UniProt.
- Transcription factor: "The pax2.1 gene encodes a paired-box transcription factor"; a cell-autonomous positive
  feedback loop at the MHB "requires eng2 and eng3 as known targets for Pax2.1 regulation" [PMID:12070097].
- DNA binding: the Pax9 paper reports "The paired domain of Pax9 displayed a binding-site specificity distinct from
  Pax6 but similar to Pax1 and -2" [PMID:8900176]; the ZFIN IDA for sequence-specific DNA binding rests on this
  paper (full text not read). The IDA for DNA binding on PMID:9671579 could not be checked (abstract only).

## Midbrain-hindbrain boundary

- "We propose that noi/pax2.1 participates in sequential signaling processes as a key integrator of midbrain-hindbrain
  boundary development" and "eng3 activation is completely and eng2 activation is strongly dependent on noi function"
  [PMID:9671579].
- "noi mutant embryos lack the MHB constriction, the cerebellum and optic tectum, as well as the pronephric duct"
  [PMID:9007239].
- Antibody injection: "The data demonstrate an involvement of pax[b] in the formation of the midbrain-hindbrain
  junction" [PMID:1436081].
- Pax5 and Pax8 MHB expression depends on Pax2.1; "the noi mutation of zebrafish is equivalent to combined inactivation
  of the mouse Pax2 and Pax5 genes with regard to the loss of midbrain-hindbrain boundary development" [PMID:9671580].
- Maintenance of midbrain identity: "the genetic program controlled by Pax2.1 is not only involved in initiating but also
  in maintaining the identity of midbrain and isthmus cells" [PMID:14579372].
- Secondary hindbrain effects (raphe serotonergic neurons, locus coeruleus) follow from loss of MHB Fgf8
  [source: PMID:15281067 "Both 5HT-IR and tphR expression in the hindbrain are reduced in noi−/− embryos"] [source: PMID:10595509 "its expression there is dependent on FGF8 from the mid/hindbrain boundary"].

## Inner ear and epibranchial placodes

- Otic specification: "We show that compromising the functions of both Pax2a and Pax8 together blocks zebrafish ear
  development, leaving only a few residual otic cells"; "the Foxi1-Pax8 pathway provides an early 'jumpstart' of otic
  specification that is maintained by the Dlx3b-Pax2a pathway" [PMID:15459102].
- Maintenance of otic fate: "subsequently pax8, pax2a and pax2b act redundantly to maintain otic fate" [PMID:15604103].
- Pax2/8 repress otic foxi1 and activate fgf24, which induces epibranchial placodes: "pax8 works with related genes
  pax2a/pax2b to downregulate otic expression of foxi1"; "development of epibranchial ganglia was severely impaired in
  pax2a/pax2b/pax8-deficient embryos (Fig, 3H)" [PMID:21215261].
- Dosage: "high levels of Pax favor otic differentiation whereas low levels increase cell numbers in epibranchial
  ganglia" [PMID:22745314].
- Hair cells: "pax2.1 is expressed during the initial stages of hair cell differentiation and is later maintained at
  high levels in mature hair cells"; "no isthmus mutant embryos develop with approximately twice the normal number of
  hair cells"; "pax2.1 is required for normal levels of Delta-mediated lateral inhibition" [PMID:10572043].
- Maculae: "Otic expression of pax5 requires pax2a and fgf3, mutations in which cause vestibular defects"
  [PMID:17013878]; utricular (pax5) and saccular (pou3f3b) markers "were lost in pax2a-/- mutants" and "Maintenance of
  pax2a expression requires Fgf, Hh and Pax2a itself" [PMID:37171017]; utricular hair cells are lost progressively in
  pax2a mutants [source: PMID:39332789 "The phenotype is far more severe in pax2a-/- mutants and is progressive, resulting in loss of large swaths of the utricular hair cells by 82 hpf"].
- Sensory versus neural patterning of the otic vesicle: "pax2a, sp5a and sp5l are critical for mediating Fgf and Wnt
  signaling to promote spatially localized sensory and neural development" [PMID:36244503].
- Lateral line: no pax2a functional paper on neuromasts was found in this search; no lateral line annotation is
  proposed.

## Kidney, eye, thyroid, glia

- Pronephros: "We demonstrate a requirement for pax2.1 in multiple aspects of pronephric development including tubule
  and duct epithelial differentiation and cloaca morphogenesis" [PMID:10769233]; overexpression "functionally
  demonstrates that Pax2a is a master regulatory factor sufficient to specify pronephric cell fate during
  embryogenesis" [PMID:22274699]; "Initiating hnf1ba/b expression required Pax2a and Pax8" [PMID:23160512].
- Optic fissure: "Zebrafish loss-of-function mutations in pax2a display coloboma"; "pax2a, but not pax2b, supports cell
  survival outside of the optic fissure and POM abundance within it to facilitate optic fissure closure"
  [PMID:34535934].
- Muller glia: "These results suggest that Pax2 is a key regulator of MG morphogenesis" [PMID:30924555].
- Thyroid: "pax2.1 has a role comparable with mouse Pax8 in differentiation of the thyroid follicular cells"
  [PMID:12117823].

## Judgements worth flagging

- Cilium assembly (PMID:27903883): morpholino-only, network-prioritised candidate; most candidates gave the same
  olfactory cilia phenotype ("depletions of the majority of the candidates affected the formation of olfactory cilia").
  Marked as over-annotated.
- Kidney development rows (PMID:9671580, PMID:9007249) modified to pronephros development.
- One NEW row (added after the second review): GABAergic neuron differentiation, IGI with pax2b/pax8, PMID:18761336.
  Otherwise no NEW rows: the inner ear, kidney, eye and MHB roles are already covered by experimental rows; no direct-target
  (ChIP/EMSA on a named zebrafish enhancer) evidence was found that would justify a more specific MF or a positive
  regulation term.

## Not verified

- PANTHER tree for the IBA rows (PTN002552508, PTN001551253): `just phylo` cannot run here (data host blocked); IBA rows
  were judged on family membership and zebrafish biology, none overruled.
- Full texts of the abstract-only ZFIN papers (most pre-2010 Development papers) were not read; curator deference
  applied (PMID:9671579 DNA binding assay, PMID:8900176, PMID:10595509, PMID:12917294, PMID:16680726, PMID:17215310).
- The `--terms` ontology check could not run; authored GO ids (GO:0000981, GO:0006357, GO:0005634, GO:0030917,
  GO:0043049, GO:0060113, GO:0060118, GO:0048793, GO:0061386) were confirmed live and non-obsolete on QuickGO.

## Second review (2026-12-13)

- GO:0007399 nervous system development IMP (PMID:9671579): KEEP_AS_NON_CORE -> MODIFY to GO:0030917 midbrain-hindbrain
  boundary development (the row's own paper is MHB-specific). The IBA rows on GO:0007399 and GO:0007423 stay
  KEEP_AS_NON_CORE, reworded so their reasons no longer call the term too general (a propagated row stops there).
  The validator's inconsistent-actions warning for GO:0007399 is expected for this reason.
- GO:0003677 DNA binding IDA (PMID:9671579): TOO_GENERAL kept; the MHB quote replaced with the UniProt paired DNA_BIND
  feature.
- GO:0043565 IDA (PMID:8900176): summary, reason and reference note softened; the abstract only says Pax9 specificity
  is similar to Pax1 and -2 and does not say the zebrafish Pax2 paired domain was assayed.
- core_functions[0]: eng2/eng3, pax5, deltaA, hnf1b and pax2a itself described as downstream genes, not targets.
- NEW GO:0097154 GABAergic neuron differentiation (IGI, acts_upstream_of_or_within, PMID:18761336, full text read).
  noi alone, and noi plus pax2b MO, leave GABAergic spinal cells unchanged; only the noi + pax2b + pax8 triple knockdown
  reduces them, so pax2a is one of three redundant contributors, not the main player. Cleared the NEW bar: uncurated
  paper (0 QuickGO annotations from it), pax2a is expressed in the affected cells, specificity controls in the paper,
  and ZFIN uses this term with this qualifier for other transcription factors (isl1a, prdm13). Mouse and human PAX2
  carry no GABAergic neuron differentiation annotation in QuickGO (noted, not taken as a deliberate decline). GO:0097154
  confirmed live on QuickGO.
