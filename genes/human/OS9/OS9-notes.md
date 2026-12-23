# OS9 (OS-9, osteosarcoma amplified 9) review notes

UniProt Q13438, 667 aa, signal peptide 1-25, no transmembrane segment: a soluble
ER lumenal protein. 70 rows reviewed (69 GOA + 1 NEW), of which 25 are bare
protein binding. Reviewed as part of the RGD pathway-ontology campaign with the
other unreviewed members of the `hif_oxygen_sensing` module. All 18 cited
publications are cached; no provider deep research (perplexity unconfigured).

## What the protein does

OS-9 is an MRH-domain lectin of the ER lumen and one of the substrate-recognition
components of mammalian ERAD. The 2008 characterisation puts both halves of its
job in the title
[PMID:18417469 "A dual task for the Xbp1-responsive OS-9 variants in the mammalian endoplasmic reticulum: inhibiting secretion of misfolded protein conformers and enhancing their disposal."].
It screens rather than assists folding
[PMID:18417469 "OS-9 variants do not associate with folding-competent proteins. Rather, they selectively bind folding-defective ones thereby inhibiting transport of non-native conformers through the secretory pathway."],
and the retention is quantitative
[PMID:18417469 "The intralumenal level of OS-9.1 and OS-9.2 inversely correlates with the fraction of a folding-defective glycoprotein, the Null(hong kong) (NHK) variant of alpha1-antitrypsin that escapes retention-based ER quality control."].
On the disposal side it delivers clients to the ligase
[PMID:19084021 "Using RNA interference, we show that OS-9 is required for efficient ubquitination of glycosylated ERAD substrates, suggesting that it helps transfer misfolded proteins to the ubiquitination machinery."],
and it sits with the machinery and its substrates at once
[PMID:19084021 "Here we show that OS-9 is upregulated in response to ER stress and is associated both with components of the ERAD machinery and with ERAD substrates."].
Recognition is largely glycan-based
[PMID:24899641 "OS-9 facilitates turnover of nonnative GRP94 marked by hyperglycosylation."].

## A complication worth keeping

Glycan reading is not the whole mechanism
[PMID:19084021 "We also find that OS-9 binds to a misfolded nonglycosylated protein destined for ERAD, but not to the properly folded wild-type protein."],
and that binding is not productive: OS-9 is not required for that substrate's
degradation. So there is a recognition mode that is neither glycan-dependent nor
coupled to disposal, and what it reads is unknown. Recorded as the review's one
BIOLOGY knowledge gap, with a matching experiment.

## The obsolete term

GOA carries `GO:1904153` "obsolete negative regulation of retrograde protein
transport, ER to cytosol" (IMP, PMID:25660456). The claim is sound — the paper
screened 21 ERAD components in a dislocation assay and
[PMID:25660456 "In addition, knockdown of 7 of the 21 components enhanced NHK dislocation."]
— but the term is retired. QuickGO gives no `replaced_by` and no `consider`,
only an obsoletion comment: the term "is not clearly defined and usage has been
inconsistent, the data from the paper for which the term was requested can be
accurately described using reguation of ERAD pathway terms, and this term was
added in error". `GO:1904293` negative regulation of ERAD pathway is live
(checked against OLS) and is exactly what that note points to, so the row is
`MODIFY`ed there. The reason records that this is the reviewer's reading of the
obsoletion comment, not an automated mapping.

## Topology: the 19 Reactome ER-membrane rows

Nineteen `GO:0005789` endoplasmic reticulum membrane rows arrive as Reactome
TAS from ERAD events. OS-9 has a cleaved signal peptide and no transmembrane
segment, so `located_in` ER membrane read literally is wrong about its topology.
What is true is that OS-9 works at the membrane: it is a stable component of the
membrane-embedded HRD1/SEL1L complex (annotated separately, `GO:0000836`) and
hands substrates to the retrotranslocon there. The rows are therefore kept as
non-core rather than removed, and the review follows the ORGANELLES policy's
"add the sub-compartment, don't substitute" instruction by proposing
`GO:0098553` lumenal side of the endoplasmic reticulum membrane as a NEW IC row.
Three independent lines agree: the topology (signal peptide, no TM), a named
integral partner that tethers it (SEL1L, via the annotated complex), and a
function that only makes sense on that face. `GO:0098553` is a child of
`GO:0005789`, so it refines the kept rows rather than contradicting them.

The ER root-organelle row (`GO:0005783`, HPA immunofluorescence) is `ACCEPT`ed
under the same policy: the assay cannot resolve lumen from membrane, which is the
case the policy accepts, and OS-9 is a genuine resident rather than a transit
passenger, so the "transit is not residence" caveat does not bite.

## Other calls

- `GO:0016567` protein ubiquitination is `ACCEPT`ed with a stated caveat: OS-9
  selects and delivers, HRD1 transfers the ubiquitin. Substrate-recognition
  subunits are conventionally annotated to the process term, as F-box and DCAF
  proteins are in cullin-RING ligases.
- `GO:0030968` ER unfolded protein response (IBA, IEA) is kept as non-core. OS-9
  is an Xbp1 target
  [PMID:18417469 "They are transcriptionally induced upon activation of the Ire1/Xbp1 ER-stress pathway."]
  and serves a UPR output, but it does none of the sensing or signalling work.
  Same reasoning for `GO:0034976` response to ER stress.
- `GO:0002020` protease binding (Ensembl Compara transfer) is
  `MARK_AS_OVER_ANNOTATED`. OS-9 binds clients through the MRH domain and the
  non-native state; its best-studied clients are a serpin (NHK alpha-1-antitrypsin)
  and a chaperone (GRP94). Any protease it binds is bound as a substrate, so the
  term describes the client's identity rather than a preference of OS-9. Not
  removed, since the ortholog's evidence was not examined.
- `GO:0006605` protein targeting (same transfer) is kept as non-core, not marked
  too general: OLS confirms `GO:0006621` protein retention in ER lumen sits under
  maintenance of protein location, not under targeting, so nothing asserted here
  entails it.
- All 25 bare `GO:0005515` rows are removed. The term is especially uninformative
  for this protein, whose function is to bind many clients; a bare row does not
  say whether a partner is a substrate, machinery, or incidental.
