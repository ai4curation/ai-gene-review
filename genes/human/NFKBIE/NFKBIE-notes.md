# Curation Notes for Human `NFKBIE` (`UniProtKB:O00221`)

## 1. Protein Architecture, Internal `Met140` Initiation (+139 Offset), and PANTHER Classification
- **Canonical UniProtKB record**: `UniProtKB:O00221` (`IKBE_HUMAN`, 500 aa, sequence version 3).
- **PANTHER classification**: Assigned to `PANTHER:PTHR24118:SF37` (`NF-KAPPA-B INHIBITOR EPSILON`) under PAINT node `PANTHER:PTN002791018` in PANTHER 19.0, and reassigned to `PANTHER:PTHR46680:SF5` (`NFKB INHIBITOR EPSILON`) in current UniProt `DR PANTHER`.
- **Internal `Met140` translation start (+139 coordinate offset)**: Whiteside et al. (`PMID:9135156`) demonstrated that physiological human IkappaB-epsilon translation initiates at an internal ATG codon corresponding to **`Met140`** of the 500-aa `O00221` cDNA ORF, yielding the 361-aa (~45 kDa) protein conserved with mouse `O54910` (364 aa) and rat `Q6P780` (365 aa). Consequently, biochemical coordinates reported in `PMID:9135156` and `PMID:11970947` shift by **+139** on `UniProtKB:O00221`:
  - Dispensable N-terminal lysine `Lys6` (`PMID:9135156`) -> **`Lys145`** (`FT   MUTAGEN 145`).
  - Conserved IKK phosphodegron `Asp17-Ser18-Gly19-Ile20-Glu21-Ser22` (`Ser18`/`Ser22`, `PMID:9135156`) -> **`Asp156-Ser157-Gly158-Ile159-Glu160-Ser161`** (`FT   MOD_RES 157`, `FT   MOD_RES 161`, `FT   MUTAGEN 157`, `FT   MUTAGEN 161`).
  - Rheumatoid arthritis polymorphism `rs2233434` (`FT   VARIANT 194`, `Val194Ala` in `O00221` numbering; `PMID:23028356`).
  - Six central ankyrin repeats (`FT   REPEAT` in `NFKBIE-uniprot.txt`): `ANK 1` **`258..291`**, `ANK 2` **`293..322`**, `ANK 3` **`326..355`**, `ANK 4` **`369..398`**, `ANK 5` **`403..432`**, `ANK 6` **`436..465`**.
  - C-terminal leucine-rich CRM1-dependent nuclear export sequence `(343)VLLPFDDLKI(352)` (`PMID:11970947`) -> **`Val482-Leu483-Leu484-Pro485-Phe486-Asp487-Asp488-Leu489-Lys490-Ile491`** (`482..491` in `O00221`), with no C-terminal PEST sequence (`PMID:9135156`).

## 2. Molecular Mechanism Synthesis
- **Delayed negative-feedback cytosolic sequestration of RelA and c-Rel dimers**: Unlike `NFKBIA` (IkappaB-alpha) and `NFKBIB` (IkappaB-beta), `NFKBIE` (IkappaB-epsilon) associates almost exclusively with `RELA` (p65) and `REL` (c-Rel) homodimers and heterodimers in the cytosol (`PMID:9135156`). Following canonical IKK activation, phosphorylation at `Ser157` and `Ser161` recruits SCF(beta-TrCP) (`BTRC`/`FBXW11`) for K48-linked polyubiquitination and proteasomal degradation with slower kinetics than IkappaB-alpha, while NF-kappaB transcriptionally upregulates *NFKBIE* to damp late RelA/c-Rel oscillation and restrain B-cell proliferation (`PMID:9135156`, `PMID:27670424`, `PMID:32170099`, `PMID:38486128`).
- **Slow nucleocytoplasmic shuttling**: IkappaB-epsilon shuttles between the cytosol and nucleoplasm via Ran-independent ankyrin-repeat nuclear import and CRM1-dependent export through `482-VLLPFDDLKI-491`, enabling post-induction nuclear export and cytoplasmic retention of c-Rel (`PMID:11970947`).

## 3. Affinage Deep-Research Audit (`NFKBIE-deep-research-affinage.md`)
- `NFKBIE-deep-research-affinage.md` (`n_discoveries: 7`) captures recent lymphoma/melanoma/RA genetics (`PMID:23028356`, `PMID:26343386`, `PMID:27670424`, `PMID:32170099`, `PMID:38486128`) but omits the foundational biochemical characterization papers (`PMID:9135156`, `PMID:11970947`) and exhibits two `mechanism_profile` defects recorded in `source_defects` (`correctness: DISPUTED`; never cited in `supported_by`):
  1. `molecular_activity` asserts **`GO:0140110` (`transcription regulator activity`)**, conflating cytosolic sequestration of NF-kappaB transcription factors (`GO:0140311`) with direct transcriptional regulator activity.
  2. `partners` lists **`MYD88`** while omitting `RELA` and `REL`, misreading genetic cooperation between *Nfkbie* loss and oncogenic *MYD88* signaling in mouse B cells (`PMID:32170099`) as a physical interaction.

## 4. Key GOA Annotation Curation Decisions
- **Removed**: `GO:0001650` (`fibrillar center`, HPA IDA) as an off-target nucleolar antibody artifact, and all 14 bare `GO:0005515` IPI rows under the generic protein-binding policy.
- **Cytoplasmic hierarchy (`projects/CYTOPLASM.md`)**: Retaining all five `GO:0005829` (`cytosol`) rows as `ACCEPT` requires marking all three `GO:0005737` (`cytoplasm`) rows `TOO_GENERAL`; `GO:0005654` (`nucleoplasm`, HPA IDA) is `KEEP_AS_NON_CORE` because CRM1-regulated nucleocytoplasmic shuttling is experimentally verified (`PMID:11970947`).
- **Proposed `NEW` annotations**: `GO:0051059` (`NF-kappaB binding`, `IDA`, `PMID:9135156`) and `GO:0033256` (`I-kappaB/NF-kappaB complex`, `IDA`, `PMID:9135156`).
