# MED1 review notes

## Research inputs

- `just fetch-gene human MED1` seeded 161 existing GOA rows for the reviewed human
  Swiss-Prot entry Q15648 and fetched the PTHR12881 PANTHER family, whose only
  reviewed human member is MED1.
- `just fetch-panther-paint PTHR12881` found two relevant PAINT nodes: a broad
  chordate node for vitamin D, retinoic-acid, thyroid-hormone and thyroid-response
  rows, and the all-family node for Mediator complex, transcription coregulator
  activity and regulation of transcription by RNA polymerase II.
- `just paint-losses human MED1` reported no IRD or IKR losses on the human MED1
  lineage.
- Falcon/perplexity deep research was unavailable in this checkout because the
  installed research backend exposed only `claude_code`; the review below was built
  manually from the cached UniProt/GOA records, Reactome records, PAINT rows, QuickGO
  source checks and primary PMID caches.

## Ortholog and source checks

- QuickGO for mouse UniProtKB:Q925J9 showed that the inherited angiogenesis, lens
  development, ventricular trabecula morphogenesis, retinal pigment epithelium
  development, megakaryocyte development and erythrocyte-development rows all trace to
  mouse PMID:11724781. The abstract reports that PBP/MED1-null embryos have defects in
  heart, eye, vascular and hematopoietic systems, including noncompacted ventricular
  myocardium, excessive systemic angiogenesis, defective lens formation, paucity of
  retinal pigment, megakaryocyte deficiency and arrested erythrocytic differentiation.
- The angiogenesis rows are directionally wrong as plain `GO:0001525`: PMID:11724781
  reports excessive systemic angiogenesis in PBP-null embryos, which supports a
  negative-regulation replacement rather than a direct angiogenesis assertion.
- QuickGO for mouse UniProtKB:Q925J9 showed that the inherited negative transcription,
  corepressor, mRNA-transcription, negative-apoptosis and negative neuron-differentiation
  rows trace to mouse PMID:16723356. The cached abstract describes Med1 depletion in
  retinoid-treated P19 cells, so these rows are kept as retinoid/RAR-context regulatory
  roles rather than treated as MED1's main Mediator coactivator function.
- The Human Protein Atlas MED1 subcellular page reports that MED1 is "Mainly localized
  to the nucleoplasm." This direct IF call supports the HPA nucleoplasm row and backs
  up Reactome nucleoplasm locations whose cached event summaries do not repeat their
  compartment field.

## Row-level decisions

- Bare `GO:0005515` protein-binding rows were removed under the repository policy for
  uninformative generic binding annotations. This does not say the reported pairwise
  interactions are false; specific receptor, GATA, MED7 and PSIP1 interactions are
  kept on more informative terms.
- Obsolete nuclear receptor-specific binding terms were modified to
  `GO:0016922 nuclear receptor binding`. The source evidence supports direct binding
  of MED1/TRAP220/DRIP205 to ligand-bound nuclear receptors, while the obsolete
  GO terms should no longer be retained as asserted terms.
- Rat Ensembl transfers from unreviewed UniProtKB:D3ZRN2 that asserted
  sequence-specific DNA binding, chromatin DNA binding, ubiquitin-ligase activity,
  ubiquitination and ubiquitin-ligase-complex membership were removed. Human MED1 is a
  Mediator coactivator recruited by DNA-bound transcription factors and nuclear
  receptors; the cached human evidence does not show direct DNA binding or E3 ligase
  activity.
