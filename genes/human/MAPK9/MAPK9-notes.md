# MAPK9 curation notes

- 2026-11-29: `just deep-research human MAPK9 --provider perplexity` could not run because
  the checkout only exposes the `claude_code` deep-research provider and `agentapi` is not
  installed. I therefore curated this review from the cached UniProt record, GOA rows,
  PTHR24055 PAINT rows, Reactome records and the primary publication caches.
- `just paint-losses human MAPK9` reported no IRD or IKR losses on the MAPK9 lineage. The
  PTHR24055 family review is explicitly fungal-scoped, so this human split cites the
  cached `PTHR24055-paint.tsv` evidence for the root MAPK and JNK nodes and leaves the
  family review unchanged.
- Core kinase evidence: MAPK9/JNK2 is the 55 kDa JNK cloned in the early JNK literature,
  binds and phosphorylates c-Jun more efficiently than JNK1 in vitro [source: PMID:8001819 "JNK2 binds c-Jun approximately 25 times more efficiently than JNK1"], phosphorylates
  AP-1/ATF substrates in the panel of human JNK isoforms [source: PMID:8654373 "The protein kinase activity of these JNK isoforms was measured using the transcription factors ATF2, Elk-1 and members of the Jun family as substrates"], and is activated
  synergistically by MKK4 and MKK7 [source: PMID:11062067 "MKK4 and MKK7 together produce a synergistic increase in the activity of each SAPK1/JNK isoform in vitro"].
- JNK2-specific substrate papers in GOA support additional Ser/Thr kinase rows: JNK2
  phosphorylates TIF-IA at Thr200 to suppress Pol I transcription [source: PMID:15805466 "Inactivation is due to phosphorylation of TIF-IA by c-Jun N-terminal kinase (JNK) at a single threonine residue"], is assembled with MKK7 and TAK1 by Bcl10 after TCR
  stimulation [source: PMID:17189706 "Bcl10...served as a JNK-interacting protein (JIP)-like scaffold to assemble the kinases JNK2, MKK7, and TAK1"], phosphorylates p53
  at Ser6 [source: PMID:17525747 "p53 is directly phosphorylated by JNK2 at Ser6"], and
  contributes to BMAL1/CLOCK and ALKBH5 phosphorylation in circadian and ROS responses
  [source: PMID:22441692 "preactivated JNK1, JNK2 or JNK3 phosphorylated glutathione S -transferase (GST)-BMAL1"] [source: PMID:34048572 "activated JNK promoted serine but not tyrosine and threonine phosphorylation of ALKBH5"].
- Most MAPK9 `GO:0005515` rows come from broad binary-interactome or kinase-interactome
  screens. They were left as distinct rows but reviewed under the generic protein-binding
  policy: partner rows that directly identify an upstream MAP2K, a JNK paralog or a DUSP
  phosphatase were modified to that more specific partner class, while the rest were
  removed as bare binding annotations rather than treated as evidence against the reported
  interactions.
