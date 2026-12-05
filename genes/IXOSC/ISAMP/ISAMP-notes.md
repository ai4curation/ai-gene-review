# ISAMP notes

- Deep research generation was unavailable in this sparse checkout/runtime. The
  first `just deep-research IXOSC ISAMP --provider perplexity --fallback
  perplexity-lite --timeout 600` run failed because `templates/` was missing
  from the sparse checkout and the Perplexity client was unavailable; after
  adding `templates/`, `just deep-research-codex IXOSC ISAMP --timeout 600`
  also failed because the Cyberian/Codex provider requires `agentapi`, which is
  not installed here. No provider-authored `ISAMP-deep-research-*.md` file was
  created.
- Manual literature searches for `"ISAMP" "Ixodes scapularis"`, `"I. scapularis
  Antimicrobial Peptide"`, `"Q8MVA6" ISAMP`, `"AAM93656"`, and
  `"AF483734" ISAMP` found one direct functional paper: Pichu et al. 2009,
  which purified ISAMP from saliva, matched it to the AAM93656 precursor,
  measured antibacterial activity, and profiled transcript distribution.
  Database pages such as DRAMP02432 repeat the Pichu et al. MICs and add no
  independent functional evidence.
- PMID:12177149 is the abstract-only 2002 I. scapularis sialome survey that
  produced the salivary-gland cDNA sequence later identified as ISAMP. It is
  useful for sequence provenance but not for the antibacterial annotation.
- Q8MVA6 has no PANTHER family cross-reference in UniProt, and `just fetch-gene`
  therefore reported "No PANTHER family found in UniProt data". There is no
  PAINT request to make for this short tick-specific peptide.
- The local GO cache has antibacterial and antimicrobial peptide process terms
  but no specific molecular-function term for a secreted antimicrobial peptide,
  so this review keeps the existing `defense response to bacterium` BP row and
  does not force a molecular-function annotation.
