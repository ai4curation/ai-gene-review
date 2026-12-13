# ADPGK review notes

## Scope

- Seed: human reviewed ADPGK, UniProtKB:Q9BRR6.
- PANTHER family: PTHR21208, two reviewed subfamilies both officially named
  `ADP-DEPENDENT GLUCOKINASE`.
- Human reviewed members: ADPGK only.
- No ADPGK production GO-CAM appears in `gocams/index.tsv`.
- No new module was added. ADPGK participates in a single glucose
  phosphorylation reaction; the ER glucose-sensing model is biologically
  interesting but still lacks a curated multi-gene mechanistic module in the
  repository.

## Publication review

- PMID:22219026 is abstract-only in the cache. I used it only for the abstract's
  recombinant human ADPGK in vitro glucose-phosphorylation statement and the
  negative tumor-cell glycolysis summary.
- PMID:23168256 is abstract-only in the cache. I used it for the abstract's
  direct ER-localization statement, the TCR-activated ADPGK statement and the
  glycolytic-remodeling wording, and did not treat it as resolving ER membrane
  topology.
- PMID:26555263 is abstract-only in the cache. Its abstract is strong enough for
  the structural/biochemical conclusion that mammalian ADPGK is a
  glucose-specific ADP-dependent glucokinase with conserved active-site residues.
- PMID:31582762 has full text cached. I used its Results text to refine the ER
  annotation to the ER lumen and to weigh the older ER-membrane interpretation
  against the amphipathic glucose-binding helix.
- PMID:19946888 is abstract-only in the cache and is a YTS Natural Killer-like
  membrane-proteome screen. The abstract says about 40% of 1843 high-confidence
  hits were predicted plausible membrane proteins, so the ADPGK HDA membrane
  row was marked over-annotated rather than treated as definitive.

## PAINT and family review

PTHR21208 mixes metazoan ADPGK and ADP-dependent archaeal glucose/glucosamine
kinases and phosphofructokinases. The root-level carbohydrate metabolic process
IBD is broad but safe for the reviewed members because both glucokinases and
phosphofructokinases act in carbohydrate metabolism.

The three human IBA rows descend from PTN000476517 at Eukaryota:

- `GO:0005783` has a single seed, human Q9BRR6, 18 steps below the node.
- `GO:0006006` and `GO:0043843` have human Q9BRR6 and mouse MGI:MGI:1919391 as
  seeds, with a seed MRCA at PTN000476542, Euarchontoglires, 14 steps below the
  asserted Eukaryota node.

Those shallow IBDs are accepted for the human review because human ADPGK is a
self seed and because independent enzymology and ER-localization papers support
the claims. The family review records the Eukaryota placements as unresolved
for non-human descendants rather than asking for a specific PAINT move from a
review that only examined the single human member.

## Row-level decisions

- ACCEPT: all ADP-specific glucokinase activity rows, all GO:0006006 glucose
  metabolic process rows, and the ER rows.
- NEW: GO:0005788 endoplasmic reticulum lumen, by IC from the 2019 lumenal
  localization evidence.
- KEEP_AS_NON_CORE: GO:0006096 glycolysis. The enzyme can feed glycolytic
  remodeling in activated T cells, but Richter 2012 did not find a measurable
  tumor-cell glycolytic contribution, so glycolysis is not the constitutive core
  ADPGK process.
- TOO_GENERAL: carbohydrate metabolic process and phosphotransferase activity,
  alcohol group as acceptor.
- MODIFY: obsolete GO:0061620 to GO:0006096 glycolysis, mirroring the existing
  yeast handling of this obsolete YeastPathways/Reactome term.
- MARK_AS_OVER_ANNOTATED: extracellular region, ER membrane and generic membrane.
  These rows are either unsupported SubCell inference, older Reactome membrane
  topology, or a broad HDA membrane-proteome hit; none outweighs the direct
  ER-lumen evidence.

## Deep research

`just deep-research-perplexity-lite human ADPGK` was attempted during setup but
the local environment only exposed the `claude_code` provider, so no provider
deep-research artifact was generated. The notes above were written from the
cached UniProt, GOA, Reactome, PAINT and PMID records only.
