# RECQL5 review notes

## 2026-11-29 manual RecQ-family review

`just deep-research-falcon human WRN --fallback perplexity-lite` failed before provider output because the local
deep-research configuration exposed only `claude_code`, not `falcon` or `perplexity`. I therefore used the fetched
GOA/UniProt records, the cached RECQL5 primary papers, and the PTHR13710 PAINT context directly.

- RECQL5 beta is the long nucleoplasmic isoform that carries the helicase module and RNA polymerase II interaction
  region. The original RecQ5 cloning paper distinguishes beta from the shorter cytoplasmic alpha and gamma isoforms
  and reports that beta "exists exclusively in the nucleoplasm" [PMID:10710432].
- The core MF is ATP-dependent DNA helicase activity. The TOP2A study used RECQL5 as an active helicase, and the
  RECQL5 truncation/structure work directly measured "ATPase, helicase and DNA binding properties" [PMID:28100692].
- RECQL5 should not inherit a BLM-like positive homologous-recombination effector role from broad PAINT: the focused
  RAD51 paper instead framed RECQL5 as an anti-recombinase, "preventing inappropriate HR events via Rad51
  presynaptic filament disruption" [PMID:18003859].
- Two genome-maintenance processes were kept as core or near-core: TOP2A cooperation during replication-linked
  decatenation, supported by undercondensed and entangled metaphase chromosomes after RECQL5 loss [PMID:22013166],
  and MUS81-dependent processing of common fragile sites in mitosis [PMID:28575661].
- RECQL5's Pol II branch is direct, not a generic transcriptional phenotype. The elongation paper maps RECQL5 to
  the Rpb1 jaw, where it is "positioned to sterically block elongation" [PMID:23748380].
