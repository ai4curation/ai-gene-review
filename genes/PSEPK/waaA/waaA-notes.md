# waaA (PP_5306, Q88D99) — Pseudomonas putida KT2440

## Identity and typing

UniProt Q88D99 is **unreviewed** (TrEMBL), 423 residues
[file:PSEPK/waaA/waaA-uniprot.txt "ID   Q88D99_PSEPK            Unreviewed;       423 AA."].
This matters for how its statements may be used: the protein name is supported
jointly by an ARBA association rule and the curated RuleBase system
[file:PSEPK/waaA/waaA-uniprot.txt "RecName: Full=3-deoxy-D-manno-octulosonic acid transferase {ECO:0000256|ARBA:ARBA00019077, ECO:0000256|RuleBase:RU365103};"],
and per CLAUDE.md only the RuleBase half counts as support; the ARBA half is an
unvetted prediction. The family assignment is independent of both, via the
Kdo-transferase-specific InterPro entry
[file:PSEPK/waaA/waaA-uniprot.txt "DR   InterPro; IPR039901; Kdotransferase."]
and an NCBIfam model
[file:PSEPK/waaA/waaA-uniprot.txt "DR   NCBIfam; NF004388; PRK05749.1-4; 1."].
The fold is glycosyltransferase group 1
[file:PSEPK/waaA/waaA-uniprot.txt "CC   -!- SIMILARITY: Belongs to the glycosyltransferase group 1 family."].

## Reaction and pathway position

EC 2.4.99.12
[file:PSEPK/waaA/waaA-uniprot.txt "ChEBI:CHEBI:60364, ChEBI:CHEBI:60377, ChEBI:CHEBI:85987;"],
transferring Kdo from CMP-Kdo onto lipid IV(A)
[file:PSEPK/waaA/waaA-uniprot.txt "CC   -!- FUNCTION: Involved in lipopolysaccharide (LPS) biosynthesis. Catalyzes"].
UniProt places it in
[file:PSEPK/waaA/waaA-uniprot.txt "Bacterial outer membrane biogenesis; LPS core biosynthesis."].

WaaA therefore sits exactly at the lipid A / core junction: its acceptor is the
final lipid A pathway product (lipid IV(A), made by LpxK) and its product is the
first core-bearing species. That is why the review ACCEPTs both `GO:0009244`
(core region biosynthetic process — the reaction's direct consequence) and
`GO:0009245` (lipid A biosynthetic process — it modifies the lipid A precursor),
and why the `GO:0009244` `REMOVE` on `lpxK` in this same batch is consistent
rather than contradictory: the core-region boundary is drawn at this enzyme, one
step after LpxK.

## Topology

Inner membrane, single-pass, cytoplasmic side
[file:PSEPK/waaA/waaA-uniprot.txt "CC   -!- SUBCELLULAR LOCATION: Cell inner membrane"],
continuing "Single-pass membrane protein ... Cytoplasmic side". Note that this
block's evidence is `ECO:0000256|ARBA` for the topology detail and
`RuleBase:RU365103` for the bare "Cell membrane" claim, so the review ACCEPTs
`GO:0005886` plasma membrane (RuleBase-backed, and coherent with a cytoplasmic
lipid IV(A) acceptor) without asserting a `NEW` single-pass topology term that
would rest on ARBA alone.

## Provenance of the non-ACCEPT calls

- `GO:0016020` membrane -> `MARK_AS_OVER_ANNOTATED`. A generic CC parent of the
  `GO:0005886` plasma membrane row asserted on the same gene.
- `GO:0016740` transferase activity and `GO:0016757` glycosyltransferase
  activity -> `MARK_AS_OVER_ANNOTATED`. Both are generic parents of the exact
  `GO:0043842` Kdo transferase activity asserted on the same gene. Neither is a
  `MODIFY`: the rows are electronic mappings from generic signatures
  (`GO_REF:0000002`, `GO_REF:0000120`) with no row-level evidence for the
  substrate-defined child.

## Caveats

- No experimental literature on *P. putida* WaaA was found.
- Because the entry is unreviewed, several of its statements carry ARBA-only
  evidence. The review's support is drawn from the RuleBase statements, the
  InterPro/NCBIfam family assignments, and the catalytic reaction, not from the
  ARBA lines.
- No deep-research file exists for this gene; the batch TSV still records
  `openscientist_research_status = RUNNING`.
- PANTHER names this family `PTHR42755` under a misleading name; the review's
  module grounding confirmed it really is the WaaA family via its `IPR039901`
  integration.
