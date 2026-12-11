# P14699 notes

- Fetched `LEIMA/P14699` from UniProt/QuickGO. The seeded review has no
  existing GOA rows.
- The configured Falcon research path with `perplexity-lite` fallback was
  unavailable, so the review uses `P14699-deep-research-manual.md` as a manual
  synthesis of cached evidence.
- Cached PMID:3502718, the Wallis and McMaster paper that identified clone 20 as
  an *L. major* genomic expression-library clone encoding 14-amino-acid tandem
  repeats.
- No `NEW` GO rows were added. The cloned fragment is a membrane-antiserum hit
  and the anti-clone-20 fusion-protein antibodies recognized high-molecular
  weight parasite proteins, but the cached abstract does not establish a
  molecular activity, subcellular location, or cellular role for P14699.
- A manual look at the PMC2188794 full text reinforced the empty GO review: the
  authors reported that anti-clone-20 fusion-protein antibodies did not
  significantly surface-label promastigotes and noted that the 250 kDa proteins
  could still be intracellular or secreted.
- No candidate PAINT request was recorded because UniProt maps P14699 to no
  PANTHER family. The record's only orthology cross-reference is eggNOG
  `KOG0241`, a kinesin-like group; P14699 has no annotated kinesin motor domain
  or InterPro/PANTHER model, so this lone KOG assignment does not change the
  no-curatable-family conclusion.
- The reviewed UniProt sequence is assembled from two sources: PMID:3502718
  supplies residues 1-115, while residues 116-214 come from an unpublished
  Wallis direct submission to EMBL/GenBank/DDBJ from 1989.
