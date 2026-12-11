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
