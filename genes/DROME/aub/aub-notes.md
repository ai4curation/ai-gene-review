# aub review notes

- Deep research: SKIPPED (falcon times out in this environment; perplexity-lite not installed). No deep-research file was generated or fabricated.
- Evidence sources: cached publications (`just fetch-gene-pmids DROME aub`), the UniProt record (aub-uniprot.txt), and additional mouse/fly
  primary papers fetched with `just fetch-pmid` (e.g. PMID:18922463, PMID:22020280, PMID:29437694, PMID:20011505, PMID:22902557).
- Reviewed as an exemplar for a generalized animal piRNA silencing module.

## Key points
- Cytoplasmic nuage slicer of ping-pong; also germ plasm mRNA trapping and maternal mRNA decay [source: PMID:33376130 "Aub guided by piRNAs ensures genome integrity by cleaving retrotransposons, and genome propagation by trapping mRNAs to form the germplasm that instructs germ cell formation."].
- Yb body IDA (PMID:21106531) REMOVED: the cited full text says Aub is not detectable in somatic cells, where Yb bodies are.
- Heterochromatin formation IMPs marked over-annotated (indirect, Aub is cytoplasmic).

## 2026-12-26 audit of REMOVE and over-annotated calls

- Aub is not limited to the germline. It is induced in midgut stem cells after damage
  [source: PMID:41894395 "upregulation of Aub by damage-induced reactive oxygen species drives regenerative ISC proliferation through increased protein synthesis"].
- Aub's closest relative in the tree is nuclear Piwi, so there is no separate cytoplasmic Aub and Ago3 lineage. The
  nucleus IBA stays over-annotated on direct evidence
  [source: PMID:24184635 "Unlike Piwi, Aub and Ago3 remain in the cytoplasm throughout the cell cycle during cycle 11-13."].
- Yb body: the full text of PMID:21106531 says Aub is not detectable in somatic cells, where Yb bodies are. REMOVE stands,
  and P granule (GO:0043186) is recorded as the candidate intended term because AGO3 got it in the same batch.
- Cytoplasm rows (GO:0005737) are now TOO_GENERAL under `projects/CYTOPLASM.md`. The review already asserts cytosol,
  perinuclear region of cytoplasm and P granule.
