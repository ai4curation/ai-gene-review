# P84883 / NETNES - Trypanosoma cruzi - curation notes

## Scope

- UniProt P84883 is the reviewed NETNE_TRYCR entry for the mature NETNES
  glycopeptide. The entry has no `GN` line; the EUKARYOTIC_PATHOGENS
  candidate table lists the UniProt accession and entry name with an empty gene
  symbol.
- `just fetch-gene TRYCR NETNES` could not resolve `NETNES`, so the seed was
  fetched with `just fetch-gene TRYCR P84883`.
- `just deep-research-falcon TRYCR P84883 --alias NETNES --fallback
  perplexity-lite` could not produce a provider report on 2026-12-05. The
  Falcon wrapper lacked required template variables, and the fallback then
  failed because the deep-research client exposed only `claude_code`;
  `perplexity` was unavailable. The manual fallback is in
  `P84883-deep-research-manual.md`.

## Evidence

- PMID:15649890 is abstract-only in the local cache. The abstract reports that
  NETNES is a minor glycoprotein that coexists with the epimastigote surface
  GPI-linked coat components and that the mature molecule carries a GPI
  membrane anchor on its C-terminal aspartate.
- The curated UniProt record lists the subcellular location as `Cell membrane;
  Lipid-anchor, GPI-anchor.` and annotates Asp13 as a GPI-anchored residue.
- P84883 has no PANTHER, Pfam, or InterPro line in the UniProt record, and
  `just fetch-gene` reported no PANTHER family.

## Annotation decisions

- Accept both `GO:0005886` plasma membrane rows. The direct row traces to the
  structural paper describing mature NETNES as an epimastigote GPI-anchored
  surface glycoconjugate, and the IEA row is a correct UniProtKB-SubCell
  mapping of the curated cell-membrane location.
- Do not add a molecular-function or biological-process row. The 2005 paper
  structurally characterized an unusually small, heavily modified GPI-anchored
  glycopeptide but did not identify a catalytic, binding, transporter, or
  regulatory activity for NETNES.
