# speB (P60651) curation notes

Deep research: no provider run (no API keys in this session); the review was built
from the Swiss-Prot record and the cached publications.

- Purified AUH converts agmatine to putrescine (Km 1.2 mM).
  [source: PMID:3081491 "The Km of purified AUH for agmatine is 1.2 mM; the pH optimum is 7.3."]
- Mn2+ essential. [source: PMID:10329468 "Manganese-free species, obtained by treatment with EDTA and guanidinium chloride (3 M), were active only in the presence of added Mn2+."]
- Hexamer by SEC and crystallography. [source: PMID:33857156 "The elution profile from SEC suggested that SPEB was a hexamer, as expected"]
- PANTHER PTHR11358:SF26 is shared with guanidino-acid hydrolases (P. aeruginosa GbuA,
  GpuA), so the subfamily alone does not identify agmatinase; the HAMAP MF_01418 SpeB
  rule and the direct assays do.


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `speB-phylo.yaml` (`PTHR11358:SF26`, leaf `PTN000144578`, 306 aa).
- Audited all 3 GOA `IBA` rows and aligned `propagation_review` with `interpro/panther/PTHR11358/PTHR11358-review.yaml`:
  - `GO:0005829` (`cytosol`, `PTN002603449`, Proteobacteria speciation node, 3 steps, path length 0.275): `ACCEPT` (`NO_FAILURE_CORE`), sole seed *E. coli* `SpeB` (`UniProtKB:P60651`, `SUPPORTS_TRANSFER`).
  - `GO:0008783` (`agmatinase activity`, `PTN000144486`, LUCA root, 7 steps across 1 duplication and 1 horizontal-transfer node `PTN008966330`, path length 2.284): `ACCEPT` (`NO_FAILURE_CORE`), self-seeded by `UniProtKB:P60651` (`SUPPORTS_TRANSFER`) plus 5 archaeal, fungal, and plant xenologs (nearest *M. jannaschii* `UniProtKB:Q57757`, 30.5% identity over 256 columns); downstream pruning on diverged APAUH, `SF35` HutG, and vertebrate AGMAT branches does not affect canonical bacterial `SpeB`.
  - `GO:0009446` (`putrescine biosynthetic process`, `PTN000144486`, LUCA root): `ACCEPT` (`NO_FAILURE_CORE`), seeded by *Arabidopsis* `ARGAH1`/`ARGAH2` (`AGI_LocusCode:AT4G08900`, 25.7% identity over 276 columns, and `AGI_LocusCode:AT4G08870`), matching the SpeA/SpeB arginine-to-agmatine-to-putrescine biosynthetic route in *E. coli*.
