# OSM (human, UniProt P13725) — review notes

Reviewed 2026-12-23. Status DRAFT. All 45 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Oncostatin M, a secreted four-helix-bundle cytokine of the IL-6/gp130 family that signals through two
receptor complexes, gp130 with LIFR (type I) and gp130 with OSMR (type II)
[source: file:human/OSM/OSM-uniprot.txt "Functions as a cytokine that uses both type I OSM receptor (heterodimers composed of LIFR and IL6ST) and type II OSM receptor (heterodimers composed of OSMR and IL6ST)"]
[source: PMID:39532904 "While type I OSM receptor complex is formed by glycoprotein 130 (gp130) heterodimerization with Leukemia Inhibitory Factor receptor (LIFR), type II OSM receptor complex is composed of gp130 and OSM receptor (OSMR)."].
Site 2 of the bundle binds gp130 and site 3 binds LIFR or OSMR
[source: file:human/OSM/OSM-uniprot.txt "The site 3 motif is responsible for LIFR and OSMR binding"].

## Sources and limits

- `OSM-uniprot.txt`: FUNCTION, INTERACTION, SUBCELLULAR LOCATION, DOMAIN (the three receptor-binding
  sites), PTM and SIMILARITY.
- Cached publications for all 16 GOA PMIDs. Full text is cached for PMID:21912637 and PMID:39532904;
  the rest are abstract-only, which each `reference_review` states. Several key facts (the two receptor
  types, the site 2/site 3 epitopes, the growth-inhibitory and mitogenic effects) are in the abstracts.
- Three Reactome events (R-HSA-6783524, R-HSA-6783552, R-HSA-6789615) exist at HEAD and were read with
  `git show`, but `reactome/` is outside this sparse checkout, so they are not quoted and their titles
  come from the cached display names.
- QuickGO: term search for "oncostatin" and ancestor queries for GO:0038165, GO:0002675, GO:0050729,
  GO:0008284 and GO:0042531. These settled two calls: GO:0002675 is a child of GO:0050729 (so the two
  rows are not independent claims), and GO:0038165 is **not** under GO:0023051/GO:0010646, so the two
  ARBA regulation-of-signalling rows are kept rather than marked as entailed.
- No PANTHER/phylo extract (PANTHER data unreachable); neither IBA row is overruled, and the node
  (PTN008352321) is seeded by human OSM itself.
- No provider deep research.

## Decisions

- Core: cytokine activity and oncostatin-M receptor binding, in the oncostatin-M-mediated signalling
  pathway and positive regulation of the inflammatory response, in the extracellular region.
- The four bare `GO:0005515` rows REMOVE under the protein-binding policy; the partner in all four is
  gp130 (IL6ST, P40189), whose binding is recorded by the receptor-binding rows.
- Everything downstream of receptor activation (STAT and peptidyl-tyrosine/serine phosphorylation, MAPK
  cascade, Pol II transcription, PI3K/AKT, IL-17 production) is KEEP_AS_NON_CORE: true consequences of
  the accepted pathway, mostly with acts_upstream_of qualifiers, not separate core functions.
- The opposite-direction proliferation rows (`GO:0008284` positive, `GO:0008285` negative) are both
  KEEP_AS_NON_CORE: oncostatin M is a mitogen for Kaposi's sarcoma-derived cells and haemangioblasts and
  a growth inhibitor for melanoma cells, so both are genuine in their own cell types. A suggested
  question asks whether GO wants the cell type recorded as an extension.
- `GO:0002675` positive regulation of acute inflammatory response KEEP_AS_NON_CORE: the IC rests only on
  cytokine activity, so the "acute" specialisation is not established by this row, though the
  inflammatory role is.
- `GO:0006955` immune response (InterPro2GO) and the two ARBA regulation-of-signalling rows
  KEEP_AS_NON_CORE rather than TOO_GENERAL, since nothing asserted here is a GO descendant of them.
- No source defects recorded. PMID:7867561 is a mouse-placenta experiment annotated to the human
  cytokine; that is noted in its `reference_review` rather than faulted.
