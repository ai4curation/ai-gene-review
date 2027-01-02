# PET100 curation notes

## IBA / PAINT

- The pinned GOA snapshot has three `GO_REF:0000033` rows, all with
  `PANTHER:PTN002143768|SGD:S000002486` in `WITH/FROM`.
- Current local PAINT for `PTHR33968` places four IBDs on `PTN002143768`:
  `GO:0005743` mitochondrial inner membrane, `GO:0044183` protein folding
  chaperone, `GO:0033617` mitochondrial respiratory chain complex IV assembly,
  and `GO:0051131` chaperone-mediated protein complex assembly.
- The `GO:0005743` and `GO:0033617` IBAs are retained as `NO_FAILURE_CORE`.
  They are placed at the PET100-family PTN and match direct yeast evidence.
- The pinned `GO:0051082` unfolded protein binding IBA is stale relative to
  current PAINT, which now uses `GO:0044183` at the same node. The human PET100
  review marks that replacement MF as over-annotated because PET100 family
  proteins are COX-specific assembly factors, not demonstrated general
  foldases. The unfolded-protein-binding project likewise lists yeast PET100 as
  an over-annotated COX assembly factor. The same reasoning applies here: keep
  the stale row as over-annotated rather than rewriting it to another generic
  chaperone MF.
- `GO:0051131` chaperone-mediated protein complex assembly is now an IBD at the
  same PAINT node, seeded by yeast Pet100p, and should appear as an IBA after a
  GOA refresh. I left it out of `proposed_new_terms` because the retained
  `GO:0033617` IBA already captures the specific respiratory-chain complex IV
  assembly process.
- The direct `GO:0051082` row is over-annotated for the same biological reason.

## Cached literature

- The three older PMID caches used by the review are abstract-only. PMID:38612624
  is a full-text review used only as recent background.
- PMID:11498004 reports Pet100 topology in the inner mitochondrial membrane and
  describes the C-terminal domain as essential for its function as a COX-specific
  assembly facilitator.
- PMID:15507444 places Pet100 in an inner-membrane subassembly with Cox7, Cox8
  and Cox9, absent from mature holoenzyme, supporting a late complex-IV assembly
  role instead of a generic unfolded-client binding activity.
- PMID:16823961 is high-throughput mitochondrial proteomics support for a broad
  mitochondrion location only.

## 2024-2026 literature check

- PubMed searches for recent `PET100`/`Pet100` papers found no new yeast primary
  studies that change the annotation. The 2024 yeast-to-human COX-deficiency
  review keeps PET100 in late complex IV biogenesis: [source: PMID:38612624 "PET100 was first identified in yeast [74] as being required for COX assembly. PET100 was found to be associated with two different subassembly complexes"].

## 2026-10-01 current GOA refresh

- `just fetch-gene yeast PET100 --force` expanded the live GOA from 10 to 15
  rows. Current PAINT now emits four PET100-family IBAs from
  `PANTHER:PTN002143768`: accepted `GO:0005743` mitochondrial inner membrane
  and `GO:0033617` mitochondrial respiratory chain complex IV assembly, the
  overbroad live `GO:0044183` protein folding chaperone replacement modified
  to `GO:0140597`, and accepted `GO:0051131` chaperone-mediated protein complex
  assembly.
- The historical `GO:0051082` unfolded protein binding IBA and IDA rows are no
  longer in live GOA and are marked `retired: true`; they remain reviewed so
  the obsolete source assertions are preserved for the IBA/chaperone audit.
- Live GOA now also has a logical `GO_REF:0000108` `GO:0006457` protein folding
  row from `GO:0044183`; this is marked over-annotated because Pet100 carries a
  Cox7/Cox8/Cox9 module in complex IV assembly rather than executing generic
  protein folding.
- SGD's 2026 recuration of PMID:15507444 added `GO:0140597` protein carrier
  activity and a direct `GO:0051131` row supported by Cox7/Cox9/Cox8 physical
  interactions. These are accepted because the cached abstract places Pet100 in
  Complex A with those subunits and concludes that Pet100 facilitates
  interaction between the Pet100-lacking Complex A' and other COX
  subassemblies: [source: PMID:15507444 "facilitate the interaction(s) between Complex A' and other cytochrome c oxidase subassemblies and subunits"]. This supersedes
  the older `projects/UNFOLDED_PROTEIN_BINDING.md` PET100 row that marked the
  gene `OVER_ANNOTATED` and floated `GO:0140777 protein-containing complex
  stabilizing activity` for respiratory-chain assembly factors; GO:0140777 remains
  a useful question if Pet100 primarily stabilizes the Complex A module rather
  than directly carrying it to another assembly intermediate.
