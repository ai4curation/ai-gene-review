# SUBPM notes

## Literature and provider status

`just fetch-gene PLAF7 C0H4D0 --uniprot-id C0H4D0 --alias SUBPM` created the
GOA and UniProt records for the reviewed Swiss-Prot entry `SUBPM_PLAF7`.
`just fetch-gene-pmids PLAF7 SUBPM` found one direct paper, PMID:31942933, and
it was already cached in full text.

`just deep-research-falcon PLAF7 SUBPM --fallback perplexity-lite` failed before
creating a provider file because only the `claude_code` deep-research provider
was available in this environment. This review therefore uses the cached
publication, the fetched UniProt record, and current QuickGO term checks rather
than a generated `SUBPM-deep-research-*` file.

## Functional evidence

PMID:31942933 identified PF3D7_0507400 as `SUB1-ProM`, a 153-residue
signal-peptide protein next to the Plasmodium `SUB1`, `PIMMS2/SOPT`, and `SUB3`
loci. Structure prediction repeatedly selected the P. falciparum and P. vivax
SUB1 propeptides as the closest templates, and the authors renamed the protein
for the predicted SUB1 propeptide mimic fold.

The key biochemical experiment used purified mature recombinant P. falciparum
SUB1-ProM against recombinant PfSUB1 and a fluorogenic SERA4 peptide. Addition
of SUB1-ProM rapidly slowed SERA4 cleavage and gave a mean apparent Ki of
5.67 nM. The same recombinant inhibitor did not detectably inhibit PfSUB2 in a
merozoite MSP1-shedding assay at 4.95 uM, and it did not inhibit bacterial
subtilisin Carlsberg or pronase at the highest assayed concentrations.

The same paper placed the protein in late asexual blood-stage schizonts by mass
spectrometry and fixed-cell immunofluorescence. The IFA signal overlapped both
the PV marker SERA5 and the merozoite-surface marker MSP4; the authors were
appropriately cautious because light microscopy cannot resolve the
parasitophorous-vacuole lumen from the nearby merozoite plasma membrane in
segmented schizonts. The mature protein is predicted soluble, making the
parasitophorous vacuolar space the most useful current term, while the
UniProt-derived plasma-membrane IEA row should be treated as more specific than
the experiment establishes.

The C-terminal truncation experiment should not be read as a full null. It
removed the SUB1-ProM C-terminal capping residues in blood-stage P. falciparum
and caused no detectable in-vitro growth effect, but did not remove the whole
protein or test egress timing under in-vivo immune and physiological pressures.

## Orthologs and PANTHER/PAINT

Tarr et al. identified clear Plasmodium orthologs by synteny, including
`PVX_097930` in P. vivax Sal-1 and `PBANCA_1107000` in P. berghei ANKA; the
P. berghei locus appears in UniProt and PlasmoDB as `PBANKA_1107000`. UniProt
currently groups 21 Plasmodium proteins under Pfam `PF30120` and InterPro
`IPR062603`, including `A5KB02` for `PVX_097930` and `A0A509ALQ2` for
`PBANKA_1107000`. No P. vivax or P. berghei experiment was done in PMID:31942933,
so this first review stays on the P. falciparum entry.

`C0H4D0` has no PANTHER cross-reference in its UniProt entry. The PANTHER
candidate is therefore a classification request first: add a PANTHER family, or
a new subfamily if this clade attaches to an existing subtilisin-propeptide
family, for the Plasmodium `SUBPM`/`PF30120` proteins. If PAINT adopts the
family, the experimentally supported P. falciparum functions are good candidate
placements for the ancestral Plasmodium SUB1-ProM node, with terminal gain/loss
review in the P. vivax and P. berghei lineages before propagation because those
species do not currently receive exported IBA rows.
