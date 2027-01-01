# otk (Drosophila melanogaster, UniProtKB:Q6AWJ9) review notes

## Literature search scope (2026-12-10)

No provider deep research was run. The FlyBase gene description was fetched verbatim with
`just mod-description-deep-research DROME otk` (`otk-deep-research-flybase.md`); it is treated as an
uncited, possibly dated source. Sources read:

- Every PMID cited in the GOA file, from `publications/`. Full text was available for
  PMID:21772251 (Peradziryi 2011), PMID:25010066 (Linnemannstons 2014) and PMID:38474329 (Tan
  2024); the others (PMID:1371458, PMID:11604138, PMID:15456725, PMID:25652545, PMID:12367632,
  PMID:19317464) are abstract-only in the cache.
- PMID:1371458 (Pulido 1992, the "Dtrk" paper behind the IDA kinase row): the full text (PMC556467)
  could not be retrieved. Europe PMC full-text XML and PDF, the PMC page and the publisher PDF all
  returned error or challenge pages. So I could not see what the "activates its tyrosine protein
  kinase activity" claim rests on (anti-phosphotyrosine blots, in vitro kinase assay, or a
  catalytically dead control).
- Added primary literature found by Europe PMC searches "off-track otk Drosophila", "OTK Sema1a",
  "PTK7 pseudokinase ATP": PMID:32187531 (Rozbesky et al. 2020, OTK binds Sema1a and heparan sulfate, full
  text), PMID:32619402 (Sheetz et al. 2020, structures and nucleotide binding of RTK pseudokinase domains, full text).
- The UniProt record and the PANTHER tree extract (`otk-phylo.yaml`).

## What otk is

A type I single-pass transmembrane protein with five extracellular Ig-like domains and an
intracellular kinase-homology domain, the fly ortholog of vertebrate PTK7. It was first described as
"Dtrk" and reported to mediate Ca2+-independent homophilic adhesion of S2 cells.

- [source: PMID:1371458 "gp160Dtrk has structural homology with neural cell adhesion molecules of the immunoglobulin superfamily and promotes cell adhesion in a homophilic, Ca2+ independent manner."]
- Note the UniProt FUNCTION line says "calcium-dependent", the opposite of the abstract. This is a
  small inconsistency in the UniProt free text; not used as support.

### Wnt co-receptor

- [source: PMID:21772251 "In Drosophila, Otk interacts with Wnt4 and opposes canonical Wnt signalling in embryonic patterning."]
- [source: PMID:25010066 "Otk and Otk2 bind to each other and form complexes with Frizzled, Frizzled2 and Wnt2, pointing to a function as Wnt co-receptors."]
- [source: PMID:25010066 "Flies lacking both otk and otk2 are viable but male sterile due to defective morphogenesis of the ejaculatory duct."]
- [source: PMID:38474329 "by comparing transcriptional profiles, we show that the effect of perturbing Wnt-4 and Otk is highly similar providing evidence that Otk is a co-receptor for Wnt-4 in Drosophila embryos."]
- Female genitalia: only overexpression of Otk caused oviduct malformation; the double mutant is
  female fertile, so the female genitalia morphogenesis row rests on a gain-of-function artefact.

### Axon guidance and semaphorin

- [source: PMID:11604138 "In vivo, mutations in the otk gene lead to phenotypes resembling those of loss-of-function mutations of either Sema1a or PlexA."]
- [source: PMID:15456725 "Otk is specifically required for lamina-specific targeting of R1-R6 axons."]
  These are fly photoreceptors (R cells), not vertebrate retinal ganglion cells, so the UniProt
  row for GO:0031290 retinal ganglion cell axon guidance should be GO:0072499 photoreceptor cell
  axon guidance (FlyBase already uses that term from PMID:25652545).
- [source: PMID:32187531 "We failed to detect direct binding between Drosophila Plexin A (PlexA) and OTK, which was suggested previously."] and [source: PMID:32187531 "Taken together, our results suggest that instead of interacting with PlexA, the OTK ectodomain directly and specifically interacts with Sema1a."]
  This undercuts the GO:0030215 semaphorin receptor binding row (TAS from a 2002 review). GO has no
  "semaphorin binding" molecular function term.
- [source: PMID:32187531 "we found that OTK binds heparin and heparan sulfate with apparent KD values in the micromolar range, while no binding was observed for chondroitin sulfate."] Added as a NEW
  heparan sulfate binding row.

## The kinase question (GO:0004714 and the IEA kinase rows)

FlyBase made GO:0004714 transmembrane receptor protein tyrosine kinase activity (IDA) from the
1992 paper. The abstract says adhesion "specifically activates its tyrosine protein kinase
activity". The vertebrate ortholog PTK7 is a structurally characterised pseudokinase that does
not bind ATP:

- [source: PMID:32619402 "The Wnt-binding RTK pseudokinases all have an altered DFG motif (‘ALG’ in PTK7, ‘DLG’ in the RORs and ‘DNA’ in RYK; Fig. 1D)."]
- [source: PMID:32619402 "ATP binding to PTK7 and ROR2 is prevented by projection of a tyrosine side-chain from the β5/αD hinge region (Y877 and Y555 respectively) into the adenine ring binding site (Fig. 1D)."]
- [source: PMID:21772251 "The kinase homology domain of PTK7 is evolutionarily conserved, but it lacks important amino-acid motifs required for catalytic activity, and kinase function has not been demonstrated"]
- UniProt CAUTION: "as mammalian orthologs of this protein seem to lack kinase activity this
  protein may associate with, and be phosphorylated by, an unknown active tyrosine kinase."

My alignment (`otk-bioinformatics/RESULTS.md`, residues checked against the sequence in
`otk-bioinformatics/sequence-read/residue-checks.md`): otk has YPA (Tyr910) in place of the DFG
motif, Gln803 in place of the alphaC Glu, and Tyr834 at the PTK7 Y877 hinge position, while
keeping the beta3 Lys786 and the catalytic-loop Asp892 and Asn897. This is the PTK7 pseudokinase
pattern. Phosphotyrosine on otk after adhesion, if that is what the 1992 paper measured, can be
explained by an associated active kinase, as the UniProt caution says.

Decision: MARK_AS_OVER_ANNOTATED (not REMOVE) for GO:0004714 IDA, because I could not read the full
text of the 1992 paper, and a CHECK query (PROBABLE) to FlyBase. Same action for the IEA kinase and
ATP binding rows, which come from the kinase-domain signature and cannot see the substitutions.

## Other observations

- PANTHER places otk in PTHR10075 (BASIGIN RELATED), a family built on the Ig domains; the IBA
  axon guidance, axon, plasma membrane and adhesion rows come from a deep duplication node
  (PTN001296633) where otk is itself a seed for most of them. Dendrite self-avoidance rests only on
  Dscam paralogs and has no support on otk.
- PMID:38474329 also shows transcriptional effects of Otk-1 loss; the IGI GO:0004888 row from it is
  kept as non-core, since a co-receptor is the better description.
- The FlyBase description says otk "associates with the product of PlexA"; the 2001 association
  was by co-immunoprecipitation in vitro, and the 2020 SPR study found no direct binding. Recorded
  in the reference_review of the FlyBase description.

## 2026-12-26 audit of REMOVE and over-annotated calls

- PMID:1371458 has now been read as page scans of PMC556467. The kinase claim rests on an immune-complex kinase assay
  (Fig. 6B, 6C) and adhesion-induced phosphotyrosine (Fig. 9). No catalytically dead control is described, and the
  authors write "the possibility that this activity might be mediated by a contaminating kinase, albeit unlikely,
  cannot be ruled out at the present time". The over-annotated call stands.
- Dendrite self-avoidance: the seeds are not only Dscam paralogs. One is turtle, which shares otk's branch. An otk null
  allele gave no genetic interaction in larval sensory neurons
  [source: PMID:26853303 "we did not find genetic interaction between sema-2b and a null allele of a transmembrane protein Off-track (Otk)"].
