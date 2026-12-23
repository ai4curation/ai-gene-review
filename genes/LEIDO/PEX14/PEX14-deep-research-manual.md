# Manual deep research fallback for L. donovani PEX14

`just deep-research-falcon LEIDO PEX14 --fallback perplexity-lite` was attempted on 2026-12-06. The Falcon run failed because `templates/gene_research_go_focused.md` was absent from the sparse checkout, and the Perplexity fallback failed because `agentapi` was not available in the runtime. This file therefore records the manually checked primary evidence used for the review.

## Primary evidence

- PMID:12387850 cloned and characterized LdPEX14. Its abstract reports direct in vitro binding between purified recombinant LdPEX14 and LdPEX5, increased PEX14-PEX5 affinity when PEX5 was loaded with a PTS1 peptide, N-terminal interaction domains in both proteins, and confocal microscopy, subcellular fractionation, and differential extraction data placing LdPEX14 tightly at the glycosomal membrane.
- PMID:18178267 focuses on the PTS2 receptor PEX7 and reports that Leishmania PEX7 associates with the PTS1 receptor PEX5 and with LdPEX14, described as a glycosomal peripheral membrane protein required for glycosomal protein import.
- PMID:29259081 purified L. donovani promastigote glycosomes, built glycosome-mimetic liposomes, mapped LdPEX14 membrane-binding activity to the predicted transmembrane helix in residues 149-179, and showed that LdPEX5 or LdPEX5-PTS1 receptor-cargo binding to the liposomes depended on LdPEX14.

## PANTHER/PAINT

UniProt places A0A3S7WWU5 in PANTHER family PTHR23058 and subfamily PTHR23058:SF0. The cached PAINT snapshot for PTHR23058 asserts peroxisomal membrane, peroxisomal importomer complex, protein-macromolecule adaptor activity, and protein import into peroxisome matrix docking at the Eukaryota-level node PTN000551635. The current L. donovani GOA rows receive PEX14-family electronic annotations from TreeGrafter and InterPro, but no GO-Central IBA rows.
