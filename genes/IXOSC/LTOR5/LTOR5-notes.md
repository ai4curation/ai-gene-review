# LTOR5 review notes

## Setup

- Candidate row: `projects/EUKARYOTIC_PATHOGENS/candidate_genes.tsv` lists
  `IXOSC` accession `Q4PM15`, UniProt entry `LTOR5_IXOSC`, protein "Ragulator
  complex protein LAMTOR5 homolog".
- `just fetch-gene IXOSC LTOR5` did not resolve a gene symbol, because the
  Q4PM15 UniProt record has no `GN` line.
- `just fetch-gene IXOSC Q4PM15 --alias LTOR5` seeded the local
  `genes/IXOSC/LTOR5/` review and 15 GOA rows.
- `just fetch-gene-pmids IXOSC LTOR5` found no PMIDs in the seeded GOA file.
- `just deep-research-falcon IXOSC LTOR5 --fallback perplexity-lite` failed:
  Falcon and Perplexity providers were unavailable in this shell.
- `just paint-losses IXOSC LTOR5` reported that Q4PM15 is not a leaf of
  `PTHR13342`, so losses could not be checked, and no IRD or IKR loss was
  visible on this lineage.
- `just phylo IXOSC LTOR5` failed because
  `.cache/panther_release/PANTHER19.0.sqlite` is absent.

## Curation notes

The Ixodes Q4PM15 record is a compact 91 aa Swiss-Prot LAMTOR5-family protein.
UniProt assigns it to InterPro `IPR024135`, PANTHER family `PTHR13342`, and
`PTHR13342:SF2`, the same LAMTOR5 subfamily that contains human O43504/LAMTOR5.

The seeded rows are all homology or family transfers. The strongest direct
paper is Bar-Peled et al. 2012, which identified human HBXIP/LAMTOR5 and
C7orf59/LAMTOR4 as additional Ragulator components and showed that the expanded
Ragulator has RagA/RagB nucleotide-exchange activity. Its abstract also states
that the Ragulator complex tethers Rag GTPases at lysosomes in the amino acid
sensing system for mTORC1.

Shen and Sabatini 2018 confirms at abstract level that Ragulator is a Rag-family
GEF, with SLC38A9 and Ragulator acting together to push the Rag heterodimer to
the active state in response to nutrient sufficiency. The cached paper is
abstract-only, so the review uses it only as confirmatory support for the GEF
and TORC1-signaling conclusions.

InterPro maps `IPR024135` to `GO:0043066 negative regulation of apoptotic
process`. That row is over-annotated for Q4PM15: the conserved family support is
for the Ragulator subunit, not for propagation of the separable human
HBXIP/survivin anti-apoptotic activity to an Ixodes LAMTOR5 homolog without
direct BIRC5-binding or apoptosis evidence.
