# Curation Notes for *Caenorhabditis elegans* `ikb-1` (`UniProtKB:G5EFS1`)

## 1. Protein Architecture, Absence of Nematode NF-kappaB, and PANTHER Classification
- **Canonical UniProtKB record**: `UniProtKB:G5EFS1` (`G5EFS1_CAEEL`, unreviewed TrEMBL, 597 aa, sequence version 1; WormBase `WB:WBGene00002069`, cosmid ORF `C04F12.3`).
- **PANTHER classification**: Assigned to polyphyletic `PANTHER:PTHR24118:SF99` (`POTE ANKYRIN DOMAIN FAMILY MEMBER 3C-RELATED`) in PANTHER 19.0 (outside all active PAINT IBD clades, carrying zero IBA annotations), and reassigned to `PANTHER:PTHR24198:SF165` (`ANKYRIN REPEAT-CONTAINING PROTEIN-RELATED`) in current UniProt `DR PANTHER`.
- **Verified domain coordinates on `G5EFS1` (597 aa)**:
  - N-terminal disordered region: `FT   REGION 1..37`.
  - Central ankyrin-repeat array (`FT   REPEAT` in `ikb-1-uniprot.txt`): four PROSITE-annotated repeats at **`212..244`**, **`282..314`**, **`316..348`**, and **`349..381`** (`DR   SMART; SM00248; ANK; 6.`).
  - Internal disordered linker: `FT   REGION 420..501`.
  - C-terminal Death domain: `FT   DOMAIN` **`502..595`** (`Note="Death"`, `InterPro:IPR000488`), sharing the ankyrin-repeat plus C-terminal Death-domain architecture of NF-kappaB p100/p105 precursors rather than Death-domain-less human `BCL3`.
- **Evolutionary context**: *C. elegans* completely lacks Rel/NF-kappaB transcription factors (`PMID:17975555`, `PMID:32999373`), making `IKB-1` (and its paralog `NFKI-1`) a decisive evolutionary test case for NF-kappaB-independent functions of IkappaB-like ankyrin proteins.

## 2. Molecular Mechanism Synthesis (`PMID:32999373`)
- **Ancestral chromatin and histone regulation**: Brena et al., 2020 (`PMID:32999373`) demonstrated that *C. elegans* `IKB-1` and `NFKI-1`:
  1. Physically bind histones (H2A, H3, H4) and Polycomb repressive complex 2 (`PRC2` / `MES-2`/`MES-3`/`MES-6`) components (`GO:0042393` `histone binding`).
  2. Associate with chromatin in vivo (`GO:0003682` `chromatin binding`, `GO:0000785` `chromatin`).
  3. Regulate developmental H3K27me3/H3K36me2 chromatin marks and Hox/developmental gene expression, with *ikb-1* loss-of-function mutants displaying developmental phenotypes that phenocopy Polycomb and *utx-1* histone demethylase mutants (`GO:0006325` `chromatin organization`).
- **Cytoplasmic pool**: In body-wall muscle GFP imaging (`PMID:21611156`), `C04F12.3` (`IKB-1`) was also observed in Category 13 (`Other Cytoplasmic or Cytosol`), consistent with nucleocytoplasmic partitioning reported by `PMID:32999373`.

## 3. WormBase MOD Description Audit (`ikb-1-deep-research-wormbase.md`)
- `ikb-1-deep-research-wormbase.md` (`WB:WBGene00002069`) states verbatim: `"ikb-1 encodes an ortholog of human BCL3 (OMIM:109560) that physically interacts with the checkpoint protein MRT-2; ikb-1(nr2019) and ikb-1(nr2027) mutants display no obvious phenotype other than shortened lifespan; mutation of BCL3 is frequently associated with recurring translocations found in the neoplastic cells of patients with chronic lymphocytic leukemia, and has been implicated in cell cycle control (perhaps via apoptosis)."`
- This legacy summary predates Brena et al., 2020 (`PMID:32999373`), which showed that *ikb-1* mutants exhibit penetrant developmental and chromatin-mark defects and established IKB-1's direct histone- and Polycomb-binding chromatin function; moreover, over half of the WormBase blurb describes human *BCL3* CLL pathology rather than worm `ikb-1`. Recorded as an `OUTDATED_STATEMENT` `source_defect` (`resource: WORMBASE`, `record: WB:WBGene00002069`, `slot: MOD_provided_gene_description`, `requested_change: CHECK`).

## 4. Key GOA Annotation Curation Decisions
- **Removed**: Four high-throughput Y2H `GO:0005515` rows (`PMID:14704431`, `PMID:19123269` with `nhl-1` and `meg-4`) under the generic protein-binding policy.
- **Kept as non-core**:
  - `GO:0005737` (`cytoplasm`, HDA `PMID:21611156`), compliant with `projects/CYTOPLASM.md` because Category 13 (`Other Cytoplasmic or Cytosol`) cannot resolve cytosol versus cytoplasmic organelles (`PMID:32999373` Introduction's mention of muscle cytosol merely cites `PMID:21611156` as ref. 7, while `PMID:32999373` Figure S2C `IKB-1::mCherry` confocal microscopy resolves only cytoplasmic localization) and no cytoplasmic child term is asserted.
  - `GO:0050829` (`defense response to Gram-negative bacterium`, IMP `PMID:17975555`, `WB:WBVar00091385`), because although cached `PMID_17975555.md` is abstract-only, full-text `PMID:32999373` (citing `PMID:17975555` as ref. 9) independently corroborates that *ikb-1* mutants are less resistant to *Salmonella enterica*-mediated killing, supporting retention as non-core downstream pleiotropy relative to IKB-1's primary chromatin function.
- **Over-annotated (`source_defect` on `INTERPRO`)**: `GO:0007165` (`signal transduction`, IEA `InterPro:IPR000488` Death domain) — over-reach of the Death-domain InterPro2GO mapping onto a chromatin-regulating ankyrin+Death protein in NF-kappaB-less *C. elegans*.
- **Proposed `NEW` annotations (`PMID:32999373`)**: `GO:0042393` (`histone binding`, `IDA`), `GO:0003682` (`chromatin binding`, `IDA`), `GO:0000785` (`chromatin`, `IDA`), and `GO:0006325` (`chromatin organization`, `IMP`).
