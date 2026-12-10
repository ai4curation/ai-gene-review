# TRIP6 manual review notes

External deep-research providers were unavailable in this runtime on 2026-12-10:
the Falcon provider and the perplexity-lite fallback both reported that only the
unusable `claude_code` provider was available. This review was therefore grounded
in the cached GOA publications, the UniProt record, the generated
`TRIP6-phylo.yaml` PAINT context, and the PTHR24212 member inventory.

## Primary-function synthesis

- TRIP6 is the PTHR24212:SF7 paralog. It has the same N-terminal
  proline-rich/C-terminal triple-LIM architecture as ZYX, but the curated human
  biology is a more signaling-biased adhesion adaptor: it binds LPAR2 and focal
  adhesion components during lysophosphatidic-acid stimulation, binds the RIP2
  kinase and receptors in inflammatory NF-kappaB pathways, and can shuttle
  between focal adhesions/cytoskeleton, cytoplasm and the nucleus.
- PMID:14688263 is the key LPA paper. Its abstract supports direct LPA2
  receptor binding through TRIP6 LIM domains, recruitment to the plasma membrane
  followed by focal-adhesion targeting and actin-stress-fiber colocalization,
  assembly with focal-complex proteins, and a requirement for endogenous TRIP6
  in LPA-induced SKOV3 migration.
- PMID:15657077 is the key NF-kappaB/RIP2 paper. Its abstract supports TRIP6
  binding to RIP2 and to TNF, IL-1, TLR2 and NOD1 pathway components, plus a
  functional requirement for TRIP6 in ligand-induced NF-kappaB activation.
  These pathways are canonical NF-kappaB pathways; the existing
  `GO:1901224` non-canonical NF-kappaB rows are therefore modified to
  `GO:0043123`.
- The broad PAINT `signal transduction` row is retained as secondary context for
  the LPA-adhesion and canonical NF-kappaB branches. The PAINT
  stress-fiber row is inherited through the ZYX branch, but the specific
  TRIP6/LPA paper independently places TRIP6 at actin stress fibers, so the
  row is accepted rather than removed.
- The HDA RNA-binding row, the mouse embryonic-development Compara row, and the
  many large-scale bare protein-binding rows are not core TRIP6 activities.
  GO:0005515 rows are either refined to specific domain-binding activities or
  removed under the repository protein-binding policy while the specific
  receptor/kinase/nuclear-receptor binding rows are retained or refined.
- The mouse chordate-embryonic-development Compara row projects a source that
  was not traced here. The direct human TRIP6 papers establish focal-adhesion,
  LPA2 and RIP2/NF-kappaB adaptor functions but do not test chordate embryonic
  development, so this review leaves the transfer unresolved.
