# ENAH manual review notes

Provider deep research failed in this worktree because the OpenAI gene-research template was unavailable and the fallback provider was not installed, so this pass used cached UniProt, PAINT/phylo outputs, Reactome summaries and primary literature caches.

- ENAH/Mena shares the Ena/VASP EVH1, proline-rich and EVH2 architecture with VASP and EVL. UniProt curates the same EVH2 Block A/B/C model for G-actin binding, F-actin binding and tetramerization, and PAINT places profilin binding at the chordate Ena/VASP node PTN000128520.
- PMID:10801818 demonstrates that zyxin proline-rich motifs position Mena/VASP proteins at focal contacts and promote actin-rich structures, supporting focal adhesion as a recruitment site rather than a separate catalytic function.
- WW-domain and partner-binding rows are treated as peripheral adaptor interactions; the central function is Ena/VASP-family actin remodeling at focal adhesions and protrusive actin structures.
- The Human Protein Atlas ENAH subcellular page reported `Plasma membrane (supported), Focal adhesion sites (enhanced), Cytosol (enhanced)`.
- Reactome ContentService data/query/R-HSA-428534 included the compartment record `"displayName":"cytosol","accession":"0005829"` for the recruitment of profilin by Ena/VASP proteins.
