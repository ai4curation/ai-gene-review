# ACP1 (YKL192C) notes

UniProt P32463; module `type_ii_fatty_acid_synthesis` (acyl carrier annoton, GO:0000036).

## Evidence journal
- Lipoate deficiency [source: PMID:9187370 "The resulting acp1-deficient mutants had only 5-10% of the wild-type lipoic acid content remaining"].
- Fe-S assembly complex subunit [source: PMID:27540631 "Acp1 is a stable and evolutionarily conserved subunit of the ISU complex with Nfs1, Isd11, and Isu1"]; [source: PMID:27540631 "in the absence of Acp1, the Nfs1-Isd11 complex is destabilized, most likely causing a loss of cysteine desulfurase activity"].
- UniProt FUNCTION text still carries a by-similarity Complex I subunit statement [UniProt:P32463], inapplicable to S. cerevisiae (no Complex I).

## Curation decisions
- GO:0009107 (obsolete lipoate biosynthetic process) -> MODIFY to GO:0009249 protein lipoylation (GO replaced_by).
- Second core function: FeS assembly complex subunit contributing to cysteine desulfurase activity.

## 2026-12-15 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `ACP1-phylo.yaml` (`PANTHER:PTHR20863`, 318 leaves across 130 species; `ACP1` / `UniProtKB:P32463` at leaf `PTN000466671` in `PTHR20863:SF28`, 12 steps below LUCA family root `PTN000466551` across post-LUCA duplication `PTN009042222` and 10 steps below Eukaryota speciation node `PTN000466616` across 0 duplications, path lengths 2.684 / 1.953).
- Added structured `propagation_review` and verbatim `ACP1-phylo.yaml` quotes (cross-referencing `interpro/panther/PTHR20863/PTHR20863-review.yaml`) on all 3 GOA `IBA` rows, and marked broad `GO:1990229` (`iron-sulfur cluster assembly complex`, `NAS`, `PMID:34199378`) `TOO_GENERAL` alongside `ACCEPT`ed child `GO:0099128`:
  - `GO:0000035` (`acyl binding`, LUCA root `PTN000466551`, 2 bacterial `SF76` seeds in Eubacteria branch `PTN000466714` outside `ACP1`: `UniProtKB:P0A6A8` *E. coli* `acpP` at 40% identity and `UniProtKB:P9WQF3` *M. tuberculosis* `acpM` at 29% identity): `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`).
  - `GO:0000036` (`acyl carrier activity`, LUCA root `PTN000466551`, 7 bacterial + plant + trypanosome seeds including 1:1 ortholog `UniProtKB:Q57WW9` at 43% identity): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0005739` (`mitochondrion`, Eukaryota node `PTN000466616`, 8 eukaryotic mitochondrial ACP seeds including self `SGD:S000001675`, human `UniProtKB:O14561` `NDUFAB1`, and mouse `MGI:MGI:1917566`): `ACCEPT` (`NO_FAILURE_CORE`).
