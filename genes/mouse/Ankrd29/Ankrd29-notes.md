# Ankrd29 (Mus musculus, UniProtKB:D3YVV3) Curation Notes

## Identity & Sequence Architecture
- **Gene / Accession**: Mouse `Ankrd29` (`MGI:2687055`, `GeneID:225187`, chromosome 18), `UniProtKB:D3YVV3` (`D3YVV3_MOUSE`, unreviewed TrEMBL, 309 aa, sequence version 1, `PE 1: Evidence at protein level`).
- **Domain & repeat features (`Ankrd29-uniprot.txt`)**:
  - Solitary tandem ankyrin-repeat protein: six PROSITE-ProRule `FT REPEAT` annotations (`45..77`, `78..110`, `111..139`, `144..176`, `177..209`, `242..274`; `PROSITE:PS50088; ANK_REPEAT; 6`) within an eight-repeat solenoid called by SMART (`SM00248; ANK; 8`, matching the eight `FT REPEAT` units at `11..271` of 301-aa human ortholog `ANKRD29` `UniProtKB:Q8N6D5`).
  - Completely lacks a C-terminal `SOCS box` (`InterPro:IPR001496`), BC box, Cul5 box, catalytic domain, or transmembrane/signal peptide feature (`275..309` is a short polar C-terminal tail).
- **Phylogenetic / PANTHER placement**:
  - 1:1 mouse ortholog of human `ANKRD29` (`UniProtKB:Q8N6D5`) in `PANTHER:PTHR24120:SF3` (`ANKYRIN REPEAT DOMAIN-CONTAINING PROTEIN 29`, clade `PANTHER:PTN002791132`; `HOGENOM:CLU_000134_18_0_1`, `OrthoDB:7464126at2759`, `GeneTree:ENSGT00940000153902`). Unlike `PTHR24120:SF8` (`ASB12`), `SF3` carries zero PAINT annotations (`PTN002791132` is unannotated because `ANKRD29` lacks the C-terminal SOCS box that restricts CRL5 ligase annotations to `SF8` node `PTN002791126`).

## Literature Search & ND Verification
- **Documented literature search**: Targeted PubMed searches for `"Ankrd29"[tiab]`, `"ANKRD29"[tiab] AND (mouse OR Mus OR murine)`, `"D3YVV3"[All Fields]`, `"MGI:2687055"[All Fields]`, and `"225187"[uid]` returned zero publications characterizing the molecular function, subcellular localization, protein interactions, or biological process of mouse Ankrd29.
- **Audit of UniProt-cited publications (`Ankrd29-uniprot.txt`)**:
  - `PMID:19468303` (Church et al. 2009, C57BL/6J finished mouse genome assembly) and `PMID:21750661` (Church et al. 2011, reference genome assembly modernization) provide genomic sequence models only.
  - `PMID:21183079` (Huttlin et al. 2010, nine-organ mouse proteomic and phosphoproteomic atlas) provides mass-spectrometric peptide/protein detection (`PE 1: Evidence at protein level`, alongside `PeptideAtlas:D3YVV3` and `ProteomicsDB:D3YVV3`) without testing molecular activity, subcellular compartment, or physiological role.
  - Human ortholog `ANKRD29` (`UniProtKB:Q8N6D5`, reviewed as `WHOLLY_DARK` in `genes/human/ANKRD29/ANKRD29-ai-review.yaml`) likewise has no established molecular activity, binding partner beyond unvalidated HuRI yeast two-hybrid hits, or normal subcellular localization (only cancer cell-line overexpression/methylation studies `PMID:37277814` and `PMID:41662930`).

## GOA Annotation Decisions (`projects/NO_DATA.md`)
- All three existing GOA rows (`GO:0003674` `molecular_function`, `GO:0005575` `cellular_component`, `GO:0008150` `biological_process`, all `ND` with `GO_REF:0000015`) are **ACCEPT**ed with `nd_case: TRUE_GAP`, paired with a `WHOLLY_DARK` `BIOLOGY` entry in `knowledge_gaps` and `core_functions: []`.
