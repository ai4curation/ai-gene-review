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
- The abstract's predicted 65-amino acid precursor decomposes exactly into a
  26-amino acid N-terminal signal peptide, a 13-amino acid mature NETNES
  peptide, and a 26-amino acid C-terminal GPI-addition signal peptide. The
  `DE   Flags: Fragment` and `FT   NON_TER 1` lines on P84883 therefore mark a
  mature-product entry rather than evidence for a missing mature NETNES
  residue.
- The curated UniProt record lists the subcellular location as `Cell membrane;
  Lipid-anchor, GPI-anchor.` and annotates Asp13 as a GPI-anchored residue.
- P84883 has no PANTHER, Pfam, or InterPro line in the UniProt record, and
  `just fetch-gene` reported no PANTHER family.

## Annotation decisions

- Accept both original `GO:0005886` plasma membrane rows and add a new IC
  `GO:0009897` external side of plasma membrane row. The structural paper
  describes mature NETNES as an epimastigote surface glycopeptide and
  identifies a GPI membrane anchor on the C-terminal Asp13; the obsolete
  GPI-anchored plasma-membrane component terms cannot carry that assertion
  directly.
- Accept the IEA `GO:0005886` row from UniProtKB-SubCell as a correct mapping
  of the curated cell-membrane location. This propagated row stops at the
  plasma-membrane parent by construction, so the review keeps the parent term.
- Do not add a molecular-function or biological-process row. The 2005 paper
  structurally characterized an unusually small, heavily modified GPI-anchored
  glycopeptide but did not identify a catalytic, binding, transporter, or
  regulatory activity for NETNES.
