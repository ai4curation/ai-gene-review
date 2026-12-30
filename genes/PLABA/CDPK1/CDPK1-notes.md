# CDPK1 notes

## Evidence summary

`CDPK1_PLABA` (A0A509AHB6; PBANKA_0314200) is the reviewed 523 aa
*Plasmodium berghei* ANKA calcium-dependent protein kinase 1. UniProt places the
N-terminal protein kinase domain at residues 57-324, followed by a J domain and
four EF-hand domains. The serine/threonine kinase catalytic activity, Mg2+ use,
ATP-binding sites, EF-hand calcium-binding sites and calcium activation model are
transferred from the *P. falciparum* 3D7 ortholog P62344.

PMID:22817984 is full text in the repository cache. Sebastian et al. generated a
functional endogenous `CDPK1-GFP` fusion and detected peripheral fluorescence in
schizonts, gametocytes, ookinetes and young oocysts. Their clag-promoter
knockdown retained enough CDPK1 for asexual blood-stage growth but depleted
CDPK1 in gametocytes and ookinetes, causing delayed male-gametocyte emergence,
developmental arrest at a retort-like point in zygote-to-ookinete development
and a greater than 2000-fold reduction in mosquito midgut oocysts. Quantitative
proteomics and transcriptomics showed that many ookinete proteins, including
MyoA and MTIP, were depleted at the protein but not transcript level. The MTIP
UTR reporter assay placed translational activation in ookinetes under CDPK1
control. The direct kinase substrates that connect CDPK1 to this translational
response remain unknown.

PMID:24265753 is full text in the cache. Jebiwott et al. recovered a direct
`cdpk1-` knockout, confirming that PbCDPK1 is dispensable for asexual
erythrocytic-stage growth while still being required for mosquito-stage
transmission. The same paper's Flp/FRT `CDPK1 cKO` sporozoites formed normal
numbers of HepG2 liver stages and gave normal mouse patency. Govindasamy and
Bhanot later reconciled that negative sporozoite phenotype by detecting
residual CDPK1 protein in the `CDPK1 cKO` sporozoites and showing that acute
AID-mediated CDPK1 depletion impairs sporozoite gliding and HepG2 invasion.

PMID:32866196 is full text in the cache. Govindasamy and Bhanot used
auxin-inducible depletion to re-test CDPK1 in pre-erythrocytic stages. CDPK1 was
detected in sporozoites but not liver stages. Acute depletion in sporozoites
left substrate attachment and traversal detectable but abolished sustained
circular gliding and reduced invasion of HepG2 cells by about half. Depleting
CDPK1 later in liver stages did not reduce merosome formation, consistent with
the absence of detectable CDPK1 protein in liver stages.

## PANTHER / PAINT

A0A509AHB6 maps to PTHR24349, the broad PANTHER serine/threonine protein kinase
family. *P. berghei* is not in the PAINT reference-proteome export set, and
`just paint-losses PLABA CDPK1` reports that A0A509AHB6 is not a leaf in the
PTHR24349 tree. The tree already has a broad `PTN000681419` row for
`GO:0009931` calcium-dependent protein serine/threonine kinase activity seeded
by *P. falciparum* CDPK1 (P62344), so a candidate PAINT request is to add the
*P. berghei* CDPK1 leaf where that molecular-function IBD would reach it. The
stage-specific ookinete translational-activation and sporozoite-motility roles
should not be asserted at the PTHR24349 root.

## Follow-up comparator checks

The PbCDPK1 host cell plasma membrane and symbiont-containing vacuole membrane
rows inherit from the *P. falciparum* 3D7 CDPK1 donor P62344. The donor carries
`GO:0020002` by IDA from PMID:23204525 and `GO:0020005` by IDA/EXP from
PMID:15491359, PMID:23204525 and PMID:29716996, so these are experimentally
grounded ortholog transfers rather than weak SubCell-only predictions. They are
still non-core here because the direct *P. berghei* phenotypes are in sexual
stages and sporozoites rather than exported erythrocytic-stage pools.

The `GO:0031514` motile cilium row is different: the UniProt transfer is from
*P. falciparum* NF54 CDPK1, and the same SubCell mapping on the reviewed Pf3D7
entry is only an IEA GO_REF:0000044 row. No experimental GOA row grounds a
CDPK1 flagellum location in that chain.

The CDPK1-aid-HA invasion assay in PMID:32866196 leaves HepG2 invasion reduced
by about half but does not make PbCDPK1 an entry ligand like CSP, RH5 or CyRPA.
PfCDPK1 likewise has multiple IDA rows for kinase activity and regulated
secretion but no host-entry term, so the PLABA review keeps the sporozoite
phenotype as `GO:2000147` positive regulation of cell motility rather than
adding `GO:0044409` or `GO:0085017`.

## Research log

- 2026-12-09: `just deep-research-falcon PLABA CDPK1` and
  `just deep-research-openai PLABA CDPK1` both failed before writing provider
  reports; the wrapper listed only `claude_code` as an available provider.
