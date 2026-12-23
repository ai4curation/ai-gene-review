# Q5Q995 / KRTCAP2 review notes

## Inputs and evidence

- `just fetch-gene IXOSC Q5Q995` seeded three GOA rows from UniProt, GO
  Central PAINT, and the 2008 UniProt extracellular-region row.
- `just phylo IXOSC Q5Q995` placed Q5Q995 in PTHR32001:SF1 and traced the
  single IBA row for `GO:0006487` protein N-linked glycosylation to
  PTN001278656 at the KRTCAP2 family root. The only seed is human Q8N6L1, an
  ortholog by the PANTHER tree with 48% identity over 134 aligned columns that
  span 99% of Q5Q995.
- The generated phylo file has `paint_slice: false`, and no
  `interpro/panther/PTHR32001/PTHR32001-paint.tsv` slice was available for
  this content PR. The review therefore does not assert a verified absence of
  PTHR32001 PAINT losses.
- A read-only query of the PANTHER 19 release bundle found a second IXOSC leaf
  under the same PTN008643493 duplication: UniProtKB:B7PWJ5,
  EnsemblGenome=ISCW008252, 135 aa, same PTHR32001:SF1 subfamily, and
  near-identical to the reviewed Q5Q995 sequence. The Q5Q995 UniProt flatfile
  also cross-references `VectorBase:ISCW008252`, while Q5Q995 is the reviewed
  accession carrying the GOA rows, so the ISS rows in this review are made to
  the reviewed Q5Q995/KTAP2_IXOSC representative of this KRTCAP2 locus rather
  than assuming a single tick copy.
- `just deep-research-falcon IXOSC Q5Q995 --fallback perplexity-lite` did not
  create a deep-research file because the configured environment only exposed
  `claude_code` and the fallback Perplexity provider was unavailable.
- `uv run ai-gene-review fetch-pmid 22266900` hit NCBI HTTP 429 and wrote no
  publication file. The cached Roboti and High 2012 abstract
  (PMID:22467853), Shibatani et al. 2005 abstract (PMID:15835887), Shrimal et
  al. 2017 full text (PMID:28860277), Q5Q995 UniProt record, and Q5Q995
  PANTHER extract were sufficient for the review.
- I found no paper that directly assays I. scapularis Q5Q995/KRTCAP2
  molecular activity, OST membership, ER localization, or glycosylation
  phenotype. The only accession-specific PMID in UniProt is the Ribeiro et al.
  salivary-gland EST catalog.

## PAINT candidate

PTHR32001 currently propagates `GO:0006487` protein N-linked glycosylation to
Q5Q995 but no OST complex, ER membrane, or protein-macromolecule adaptor rows
despite the direct human KCP2 evidence behind Q8N6L1.

Q5Q995 is outside the human seed leaf itself but remains in the same
Bilateria-spanning KRTCAP2 subfamily. PTHR32001 is therefore a candidate for
PAINT propagation of:

- `GO:0008250` oligosaccharyltransferase complex, from human KCP2/STT3A-OST
  evidence.
- `GO:0030674` protein-macromolecule adaptor activity, from the human evidence
  that DC2/KCP2 help mediate the STT3A complex interaction with the Sec61
  translocon.

The ER membrane row is proposed here from the same conserved KCP2 complex role
plus Q5Q995 transmembrane predictions, but the location has a less direct
PAINT route than the complex and adaptor terms.
