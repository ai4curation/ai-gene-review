# IXOSC B7PDC5 / gatA review notes

## Manual deep research

Falcon and the configured Perplexity fallback were unavailable in this runtime
(`deep-research-client` reported only the local `claude_code` provider), so this
review used the cached UniProt/HAMAP record, the generated PANTHER 19.0 phylo
extract, and primary GatCAB papers.

B7PDC5 is the Ixodes scapularis ortholog of metazoan QRSL1/GatA. UniProt places
it in PTHR11895:SF7 and HAMAP MF_03150 as a mitochondrial GatA subunit with
three predicted charge-relay residues and four L-glutamine-binding positions.
The entry has no Ixodes-specific wet-lab paper; all functional claims are
orthology/HAMAP/PAINT inferences.

The direct activity is the GatA glutaminase half-reaction. Araiso et al. 2014
(PMID:24692665) solved Saccharomyces cerevisiae mitochondrial GatFAB and
summarizes the conserved GatA/GatB chemistry: GatA hydrolyzes glutamine to
release ammonia, and the ammonia travels through an intramolecular tunnel to
GatB, where it reacts with gamma-phosphoryl-Glu-tRNA(Gln). The yeast complex
uses GatF rather than the metazoan GatC subunit, so GatF-specific stabilizing
features should not be transferred to Ixodes.

Friederich et al. 2018 (PMID:30283131) establishes the metazoan mitochondrial
GatCAB context: human QRSL1/GatA, GATB and GATC form the complex that converts
misacylated Glu-mt-tRNA(Gln) to Gln-mt-tRNA(Gln), and patient variants in all
three subunits reduce mt-tRNA(Gln) aminoacylation and mitochondrial translation.

## PAINT notes

PTHR11895 has no family review in this checkout. The B7PDC5 PAINT extract
reports no IRD or IKR loss on the lineage.

Five IBA rows are present:

- `GO:0050567` is placed at Eukaryota (`PTN000224056`) from a single human QRSL1
  seed twenty steps below the node. That is sparse, but the target sits in the
  same GatA subfamily, there is no duplication on the path, and the activity is
  supported independently by HAMAP and yeast/human GatCAB literature, so I kept
  the row.
- `GO:0032543` mitochondrial translation is placed at Unikonts
  (`PTN000224178`) from human and mouse seeds whose MRCA is deep inside
  Euarchontoglires; B7PDC5 lies outside that seed clade. The term is kept as a
  downstream non-core consequence rather than as the core GatA process.
- `GO:0005739`, `GO:0030956`, and obsolete `GO:0070681` are also at
  `PTN000224178`; their yeast/human seed clade contains B7PDC5.

## Obsolete GO:0070681

`GO:0070681 obsolete glutaminyl-tRNAGln biosynthesis via transamidation` is
still exported by both PAINT and UniProt IEA. Existing Pseudomonas and Populus
GatCAB reviews use `GO:0019988 charged-tRNA amino acid modification` as the live
direct process term because GatCAB modifies an amino acid already attached to
tRNA rather than catalyzing the initial aminoacylation step.
