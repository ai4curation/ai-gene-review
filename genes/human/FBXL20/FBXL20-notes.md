# FBXL20 re-review notes (2026-12)

Second look at `FBXL20-ai-review.yaml`, which had no `history/` record. The batch question
for this gene was whether rows transferred from rodent evidence are sound.

## Data refresh

`just fetch-gene human FBXL20 --force` added two PAINT rows, `GO:0019005` and `GO:0031146`
(IBA, `GO_REF:0000033`, node `PTN002547163`). UniProt Q96IG2 is live (entry version 186).

## Phylogeny (`FBXL20-phylo.yaml`)

Both IBA rows propagate from the family-root node `PTN002547163`; FBXL20
(`PTHR13318:SF47`) is 19 steps below it, inside the seed clade, no PAINT loss. The nearest
`GO:0031146` seed is mouse Fbxl20 (MGI:1919429) at 78% identity. ACCEPT both.

## Are the rodent-derived rows sound?

Yes, and they are now cited from the donor's own experiments rather than from UniProt's
"Role in neural transmission (By similarity)". Six rows (`GO:0045202`, `GO:0098685`,
`GO:0098978`, `GO:0099575`, `GO:2000300` by Ensembl Compara from mouse Q9CZV8, plus the
GOC inter-ontology `GO:0098793`) all trace to PMID:17803915, where mouse SCRAPPER forms an
SCF with Skp1/Cullin1 in brain, binds the RIM1 C2B domain directly, ubiquitinates it, and
restrains vesicle release [source: PMID:17803915 "Thus, SCRAPPER has an essential function in regulating proteasome-mediated degradation of RIM1 required for synaptic tuning."]. Human
and mouse are one-to-one orthologs sharing the CAAX motif, so the transfer is sound.

They stay KEEP_AS_NON_CORE, not ACCEPT, because nothing has been shown for the human
protein; the mouse review accepts the corresponding rows on the donor, which is the right
asymmetry. For the same reason the presynaptic SCRAPPER core function was removed from
this human review: all three of its terms are non-core rows and no human experiment
supports it. It remains in `description` and as an explicit open question. Mouse
`Fbxl20-ai-review.yaml` keeps that core function, where it belongs.

## Other substantive changes

- **VPS34 axis cited from the paper.** PMID:25593308 was already cached (and already cited
  by the mouse review) but the human review supported the VPS34 core function only through
  the Falcon report's DOI lead. Now cited directly [source: PMID:25593308 "Here we show that FBXL20 regulates the abundance of Vps34 through SCF complex-mediated ubiquitination and proteasomal degradation in a phosphorylation-dependent manner."]. The report's T159
  framing checks out; the paper attributes that phosphorylation to CDK1.
- **Protein binding policy.** Five bare `GO:0005515` rows were KEEP_AS_NON_CORE. The four
  high-throughput SKP1 rows are REMOVE; the PR55alpha/PPP2R2A row (PMID:34731788) is MODIFY
  to `GO:1990756`, since the same study shows FBXL20 drives its ubiquitination.
- **Cytoplasm policy.** `GO:0005737` IEA was ACCEPT, which `projects/CYTOPLASM.md` forbids
  in a eukaryote (the UniProt location is itself ECO:0000250); now KEEP_AS_NON_CORE, and
  removed from both remaining core functions' `locations`.

## Literature checked but not used

Further reported human substrates: PUMA/BAX (PMID:34587475), 4-1BB/TNFRSF9
(PMID:35112462), and vesicle-associated proteins in a depression model (PMID:38211741).
None is in the GOA; none added as a `NEW` term, for the same reason as FBXL14 - the
generic SCF-catabolism terms already cover substrate turnover.

## Open

Whether CAAX prenylation and membrane targeting gate which substrates FBXL20 engages
(VPS34 and RIM1 are both membrane-proximal, PR55alpha is not).
