# SLC11A1 curation notes

`just deep-research-perplexity-lite human SLC11A1` was attempted for this review but
the local provider registry only exposed `claude_code`, so the literature synthesis
below is manual and limited to the cached primary publications, UniProt text and
Reactome event summaries used by the seeded rows.

SLC11A1/NRAMP1 is the macrophage- and neutrophil-enriched SLC11 paralog. The direct
human transport evidence is strongest in PMID:11237855, where human NRAMP1 in
Xenopus oocytes showed pH-dependent Zn2+ efflux and Fe2+- or Zn2+-evoked currents;
the abstract states that "Nramp1 is a highly pH-dependent antiporter that fluxes
metal ions in either direction against a proton gradient". The 2025 reconstitution
study of purified human proteins independently assayed SLC11A1 and SLC11A2 in
proteoliposomes and reported that "DMT1 and NRAMP1 catalyze the transport of Mn2+
and Fe2+ after their reconstitution into proteoliposomes" (PMID:39824808). That
same full text explicitly did not see Mg2+ transport by the human paralogs, so the
existing SLC11A1 magnesium transporter row from the same paper is not retained.

The principal SLC11A1 location is the membrane of microbicidal vesicles. Primary
human neutrophils place NRAMP1 in tertiary granules and show recruitment to the
phagosomal membrane after phagocytosis of *Candida albicans*; the PMID:12070036
abstract states that NRAMP1 is "primarily in tertiary granules" and is "recruited
from tertiary granules to the phagosomal membrane on phagocytosis". The late
endosome/lysosome localization used for some older rows is mostly inferred from
NRAMP1 biology and from the transporter model in PMID:11237855 rather than a
targeted human late-endosome assay.

The seeded GOA file also contains many SLC11A1 immune phenotype rows propagated from
mouse Slc11a1. SLC11A1 clearly contributes to nutritional immunity by moving
Fe2+/Mn2+/Zn2+ across phagosomal membranes, but cytokine, T-cell, antigen-presentation,
transcription and wound-healing rows are downstream immune consequences rather than
activities directly executed by the transporter.

## 2026-12-14: RHEA:29439 ferrous iron:proton antiport term request, and the coupling dispute

The RHEA-to-GO gap-fill set lists RHEA:29439 (Fe(2+)(in) + H(+)(out) = Fe(2+)(out) + H(+)(in))
as NoTermFound, best broader term GO:0051139, suggested name 'ferrous iron:proton antiporter
activity'. UniProt records it for SLC11A1
[source: file:human/SLC11A1/SLC11A1-uniprot.txt "Reaction=Fe(2+)(in) + H(+)(out) = Fe(2+)(out) + H(+)(in);"]
with ECO:0000269 from PubMed:11237855 and PubMed:39824808.

The direction of proton coupling is contested, and this revision changes the earlier
reading in this file and the review, which treated NRAMP1 as an established antiporter:

- Antiport: [source: PMID:11237855 "Nramp1 is a highly pH-dependent antiporter that fluxes metal ions in either direction against a proton gradient"].
  For Fe2+ the antiport evidence is electrophysiological only (Fe2+-evoked currents in
  pre-acidified oocytes); the radiotracer flux data are for Zn2+.
- The yeast complementation study reads antiport by inference from the oocyte data, and says
  [source: PMID:17932044 "The mode of action of the two transporters remains controversial."].
- Symport: the 2025 reconstitution of purified human NRAMP1 found
  [source: PMID:39824808 "both proteins catalyze selective metal ion transport coupled to the symport of H+"],
  and notes [source: PMID:39824808 "The protein was described in different studies to either operate as an H+-coupled metal ion symporter"]
  or antiporter. UniProt nevertheless cites PMID:39824808 as evidence for the antiport
  reactions RHEA:29439 and RHEA:73063; the paper does not support antiport. This looks like an
  evidence-attribution error in the UniProt entry. It is recorded as a structured source defect
  (`WRONG_REFERENCE`, `resource: UNIPROT`, `record: UniProtKB:P49279`, `slot: CC:CATALYTIC ACTIVITY`,
  confidence PROBABLE) under the UniProt record's `reference_review` in the review file, so that
  `just export-source-defects` reports it to UniProt; no GOA row is needed for that, and the review
  itself cites the Fe2+ antiport line in `proposed_new_terms`.
- Physiology: depleting the acidic phagosome of metal (UniProt FUNCTION, by similarity to mouse)
  fits symport (metal and H+ leave the lumen together); antiport against the lumen-to-cytosol
  H+ gradient would load the lumen with metal. The previous core-function text ("proton-coupled
  antiport to deplete pathogen-containing vesicles") was internally inconsistent on this point.

Decisions (2026-12-14):

- Proposed 'ferrous iron:proton antiporter activity' (parent GO:0051139, beside GO:0140826 zinc
  and GO:0010486 manganese; exactMatch RHEA:29439). The term is justified by the reaction class
  (CDF/FieF-type Fe2+ efflux); SLC11A1 is named as a disputed carrier and is not annotated to it.
- GO:0051139 rows (IBA, IDA, IEA, IGI, TAS) and the GO:0140826 EXP row: ACCEPT -> UNDECIDED,
  with per-row reasons. The Fe2+/Mn2+ transporter MF rows and the transport BP rows stay ACCEPT;
  their reasons now say they hold under either coupling. Wording elsewhere in the review that
  asserted antiport as fact was changed to "proton-coupled transport"; no other action changed.
- Core functions now use GO:0005381 and GO:0005384 (accepted rows) with
  `directly_involved_in` GO:0034755 and GO:0071421, instead of GO:0051139.

### Gap check (go-ontology go-edit.obo, origin/master 1fa35227b, 2026-12-08)

Stanza-aware regex search of the snapshot (obo-grep.pl was not installed in this session):

- `RHEA:29439`: 0 hits.
- `name:` matching iron/ferrous/Fe2+ with antiport/symport/uniport/transmembrane transporter:
  GO:0005381, GO:0015090, GO:0015091, GO:0015092, GO:0015093, GO:0015343, GO:0015603,
  GO:0051980, GO:0061840 (plus obsolete and regulation terms); none states proton coupling.
- `def:` mentioning iron or Fe2+ together with H+: GO:0004322, GO:0004392, GO:0015343,
  GO:0015344, GO:7770068 and obsolete terms; none is an Fe2+:H+ antiporter.
- `name:` matching metal/cation ":proton antiport": GO:0010486 manganese, GO:0051139 metal
  cation, GO:0140968 polyspecific organic cation; plus GO:0140826 zinc. No iron child.
- Positive control: `^id: GO:0140826$` returns zinc:proton antiporter activity with xrefs
  RHEA:28839 and RHEA:72627, so per-metal antiporter terms are found when present.
