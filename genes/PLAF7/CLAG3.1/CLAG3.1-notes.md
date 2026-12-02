# CLAG3.1 notes

Perplexity deep research was attempted for `PLAF7 CLAG3.1`, but this runtime
reported only the `claude_code` provider as available. The synthesis below is
therefore a manual review of the cached UniProt record, the seeded GOA rows, and
cached RhopH/CLAG primary papers.

## Existing GO rows

- The two `host cell plasma membrane` rows are biologically right for CLAG3.1:
  UniProt maps its infected-erythrocyte membrane location, and the GeneDB TAS
  row's term is supported by later work even though the row cites a CLAG9 paper.
  Gupta et al. showed that tagged Dd2 and 3D7 CLAG3.1 isoforms both traffic to
  the host membrane and that extracellular pronase releases epitope-tagged
  fragments from both isoforms [PMID:29739907].
- The GeneDB `PMID:10737759` TAS rows are CLAG9-derived. That paper disrupted
  `clag9` and tested CD36/C32 cytoadherence, so it does not support CLAG3.1
  adhesion to microvasculature or cell-adhesion-molecule binding.
- The InterPro2GO mapping from `IPR005553` to `GO:0020035` is overbroad for
  CLAG3.1. The CLAG signature spans functionally divergent RhopH1 paralogs,
  while chromosome 3 CLAG3.1 is the PSAC/nutrient-channel subunit rather than a
  demonstrated cytoadherence factor [PMID:29739907].
- The host cell cytoplasm row is real but non-core. CLAG3.1 is injected
  directly into the erythrocyte cytoplasm during invasion, waits there in
  ring-stage infected erythrocytes, and is incorporated into the erythrocyte
  membrane only once RhopH2 and RhopH3 are exported [PMID:35393572].

## Missing CLAG3.1 annotations

- `structural molecule activity` captures the direct cryo-EM observation that
  native soluble RhopH is a 1:1:1 complex with CLAG3.1 positioned between
  RhopH2 and RhopH3. Both partner subunits bind CLAG3.1 over broad interfaces
  and make little direct contact with each other [PMID:34446549].
- `contributes_to channel activity` is the conservative molecular-function call
  for PSAC. CLAG3.1 sequence determines ISPA-28 sensitivity of the
  host-membrane channel and CLAG3.1 isoforms self-associate
  [PMID:29739907], but the exact pore stoichiometry and membrane-integral
  structure remain unknown.
- `acquisition of nutrients from host` is supported because CLAG3.1 is a RhopH
  subunit at the infected erythrocyte membrane, and CLAG3.1 allele selections
  under ISPA-28 pressure preserve channel-mediated nutrient uptake
  [PMID:29739907].

## PAINT

`just fetch-gene` fetched `PTHR31802`, a CLAG-family PANTHER family with no IBA
rows on CLAG3.1. A PAINT pass could place the shared Plasmodium RhopH1/CLAG
locations and the host-nutrient uptake role on the supported Plasmodium node,
but it should not propagate the CLAG9 microvascular cytoadherence annotation to
chromosome 3 CLAG paralogs.
