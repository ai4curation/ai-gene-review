## Manual review notes

Perplexity-lite deep research was unavailable in this workspace, so this review used manual evidence
notes against the fetched GOA, UniProt and publication cache.

- DNAL4 sits in PANTHER subfamily `PTHR11886:SF2`, `DYNEIN AXONEMAL LIGHT CHAIN 4`, rather than the
  cytoplasmic DYNLL1/DYNLL2 LC8 subfamilies.
- UniProt describes DNAL4 as a respiratory-cilium axonemal dynein light chain and records
  `Cytoplasm, cytoskeleton, cilium axoneme`, supporting the generic dynein-complex and axoneme rows
  while still leaving the exact human axonemal dynein assembly unclear.
- The Reactome `R-HSA-177479` rows describe axonal transport of NGF:Trk vesicles by cytoplasmic
  dynein, not an axonemal DNAL4 event, so the inherited motor-activity, plasma-membrane and
  axonal-transport process annotations are treated as pathway-context overreach pending a Reactome
  participant check.
- Bare `GO:0005515` interaction rows were removed under the repository protein-binding policy; the
  HuRI DNAL4 self-interaction was retained only as contextual identical-protein binding.
