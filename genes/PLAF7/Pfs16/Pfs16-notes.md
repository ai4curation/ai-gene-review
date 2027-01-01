# Pfs16 notes

## Provenance

Automated Falcon deep research with a Perplexity-lite fallback was attempted,
but neither provider was available in this environment. This is a manual review
based on the seeded UniProt and GOA records, their three cached abstract-only
PMIDs, two additional abstract-only primary papers found by title/PMID lookup,
the direct *P. berghei* Pfs16-like ortholog experiment, and two newer open
full-text Pfs16 mosquito-midgut papers.

## Identity and localization

- Pfs16 is UniProt `Q6ZMA7`, PlasmoDB `PF3D7_0406200`, a 157 aa Swiss-Prot
  entry with a 1-25 signal peptide, a 26-157 mature chain, and one predicted
  helix spanning residues 106-126.
- UniProt has Pfam `PF09716`/`ETRAMP`; there is no `DR   PANTHER` line in the
  fetched 2026-11-29 record.
- Bruce et al. first placed the protein at the gametocyte PVM by monoclonal
  antibodies, purified PVMs and immuno-EM [source: PMID:7935618 "Purification of parasitophorous vacuole membranes from mature and immature gametocytes and immunoelectron microscopy on gametocytes during gametogenesis have allowed us to locate Pfs16 to the parasitophorous vacuole membrane."].
- Baker et al. independently saw Pfs16 in the outer membrane region of
  gametocytes, specifically on the PVM, and also in PVM whorls and membranes
  around cytosomes/food vacuoles [source: PMID:8159458 "The antigen was present too on the membrane surrounding cytosomes and the resulting food vacuoles in the parasite cytoplasm."].
- Lanfrancotti et al. showed that Pfs16 and Pfpeg3/mdv1 co-localize in the PVM
  of stage II gametocytes and in PVM-derived circular-cleft whorls and
  gametocyte food-vacuole membranes [source: PMID:17367781 "Pfs16 and Pfpeg3/mdv1 proteins co-localise in the parasitophorous vacuole membrane and in all derived membranous structures"].

## Sexual development and mosquito transmission

- Dechering et al. found Pfs16 expression immediately after invasion in
  sexually committed ring stages; this made it the earliest P. falciparum sexual
  differentiation marker described at that time [source: PMID:9364968 "the expression of pfs16 is induced immediately following the invasion of a red blood cell in sexually committed ring stage parasites"].
- Kongkasuriyachai et al. disrupted the Pfs16 coding sequence. The disruption
  eliminated full-length transcript and the PVM-localized 16 kDa protein, left a
  truncated 14 kDa Pfs16-reactive protein in an unidentified double-membrane
  compartment, reduced gametocyte production, and gave a preliminary male
  exflagellation defect [source: PMID:14698439 "Preliminary observation also suggested impaired ability of male gametocytes to exflagellate in vitro."].
- UniProt curates Pfs16 as involved in male gametogenesis and required for
  exflagellation, but the exflagellation phenotype is real enough to record as
  an open lead rather than enough to keep `GO:0048232 male gamete generation`:
  the quantified phenotype was reduced gametocyte production across both sexes,
  the few gametocytes that did form were described as normal by the abstract,
  the 16ko clones retained a truncated Pfs16-reactive protein, and the authors
  concluded that Pfs16 may be required for optimal sexual-stage output rather
  than being essential for sexual development [source: PMID:14698439 "Pfs16 does not appear to be essential for sexual development, instead may be required for optimal production of sexual parasites."].
- Niu et al. found recombinant Pfs16 in a screen for sexual-stage P. falciparum
  proteins that bind the blood-fed mosquito midgut and showed that anti-Pfs16
  polyclonal antibody inhibits P. falciparum transmission to A. gambiae
  [source: PMID:34262880 "anti-Pfs16 polyclonal antibody significantly inhibited P. falciparum transmission to Anopheles gambiae."].
- Ramelow et al. confirmed endogenous Pfs16 in the insoluble membrane fraction,
  localized recombinant Pfs16 binding to the mosquito midgut epithelium, showed
  that added recombinant Pfs16 reduces midgut caspase 3/7 activity, and showed
  that anti-Pfs16 antibody both raises caspase activity in P. falciparum-infected
  blood-fed mosquitoes and reduces oocyst burden [source: PMID:37196765 "Further analysis revealed that Pfs16 reduced the activity of mosquito midgut caspase 3/7, a key enzyme in the mosquito Jun-N-terminal kinase immune pathway."].
- Ramelow et al. proposed that Pfs16 reaches the mosquito midgut epithelium in
  shed PVM remains, but they presented that route as plausible based on the
  known PVM-whorl biology and a summary model rather than by directly following
  endogenous Pfs16 from gamete egress through the peritrophic matrix.
- Because Pfs16 binding to the epithelial cell surface has so far been shown
  with recombinant protein rather than endogenous Pfs16-bearing PVM material,
  this review adds `GO:0052170 symbiont-mediated suppression of host innate
  immune response` but stops short of `GO:0044650 adhesion of symbiont to host
  cell`.

## P. berghei ortholog

Deligianni et al. directly tested the syntenic P. berghei locus
`PBANKA_1003900`, which is also called Pbg16. The proteins share a signal
peptide, single TM segment and charged C-terminus but have low overall sequence
identity. PBANKA_1003900:mCherry was detected in gametocytes, and deletion did
not alter sexual development or ookinete formation but did reduce oocyst counts
[source: PMID:29307698 "The P. berghei gene PBANKA_1003900 is syntenic with pfs16. The encoded proteins have a similar domain structure but the overall protein similarity is low."].

The later Pfs16 mosquito-midgut work makes this phenotype tantalizing: both
Pfs16 and Pbg16 can affect the mosquito oocyst stage, but the Pbg16 knockout is
much weaker than the P. falciparum anti-Pfs16 block, and there is no direct
Pbg16 mosquito-immunity assay yet.

## PANTHER and PAINT follow-up

Pfs16 is another Plasmodium-specific, no-PANTHER first-batch gene. A PAINT
request therefore starts with classification: add a PANTHER family for the
Pfs16/Pbg16-like gametocyte ETRAMP proteins, including at least P. falciparum
`Q6ZMA7` and the divergent P. berghei `PBANKA_1003900` product. Once that clade
exists, the P. falciparum and P. berghei experiments support review of
gametocyte PVM localization and mosquito-stage oocyst biology; only the
P. falciparum experiments currently support `GO:0052170 symbiont-mediated
suppression of host innate immune response`.

`UniProtKB:P17503` is the reviewed Pfs16 entry for the P. falciparum NF54
isolate. Its live UniProtKB record directly cites `PMID:34262880` for
mosquito-midgut binding and transmission-blocking biology, but its GO
cross-references stop at `GO:0020005 symbiont-containing vacuole membrane` and
`GO:0005773 vacuole`, so the caspase-linked `GO:0052170` proposal here is not a
duplicate of a sibling isolate annotation.

The `food vacuole membrane` proposed term intentionally keeps a broader
definition than the current `projects/PROTISTS.md` canonical wording. The
earlier canonical draft names the acidic intraerythrocytic digestive
compartment where host hemoglobin is degraded, whereas Pfs16 marks gametocyte
food-vacuole membranes formed from cytosomes. That still needs one consolidated
Plasmodium request, but the definition should cover both digestive and
gametocyte food vacuoles. Unlike the dropped MSP1 proposal, Pfs16 has direct
immuno-EM evidence from two localization studies for a food-vacuole membrane
pool, so it remains useful as an ontology-gap witness even though the pool is
not the main site of the mosquito immune-suppression function.

As noted in the zero-IBA diagnostic, adding the P. berghei member to PANTHER
will not itself export a terminal IBA to the PLABA reference proteome until the
GO/PANTHER reference-proteome export gap for this Plasmodium taxon is fixed.
