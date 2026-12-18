# microplusin review notes

## 2026-12-05 VectorBase review

- Reviewed `microplusin` as a tick vector gene in the VectorBase slice of
  EUKARYOTIC_PATHOGENS.
- `just fetch-gene IXOSC microplusin --uniprot-id B7PCF6` created the UniProt,
  GOA and review files for reviewed UniProtKB:B7PCF6.
- `just fetch-gene-pmids IXOSC microplusin` found no PMIDs because every GOA row
  on B7PCF6 cites `GO_REF:0000024` or `GO_REF:0000044`, so PMID:14642886,
  PMID:19828445 and PMID:22092765 were fetched manually as the primary Rhipicephalus
  microplus microplusin papers needed to judge the ISS transfers from
  UniProtKB:Q86LE5.
- `just deep-research IXOSC microplusin --provider perplexity --fallback
  perplexity-lite --timeout 600` could not run because Perplexity and
  Perplexity Lite were unavailable in this runtime and the only reported
  fallback provider was `claude_code`; no sub-workers are allowed in this
  VectorBase lane, so this notes file records the manual synthesis instead of
  generated provider research.
- The B7PCF6 UniProt record has no PANTHER family and the GOA file contains no
  IBA rows, so there is no PAINT node to inspect for this gene.

## Annotation decisions

- The I. scapularis target is a reviewed 107-aa precursor with a predicted
  signal peptide, an InterPro `Microplusin` family assignment, a mature
  peptide from residues 20-107, six cysteines and histidine-rich N- and
  C-terminal regions. Its GO rows are all transferred from the characterized
  R. microplus peptide Q86LE5 or from the UniProt secreted-location mapping.
- PMID:14642886 isolated the founding R. microplus microplusin from cell-free
  hemolymph and showed that it is synthesized as a prepeptide, supporting
  extracellular localization.
- PMID:19828445 showed that R. microplus microplusin binds Cu(II) and Fe(II),
  inhibits Micrococcus luteus without permeabilizing the bacterial membrane,
  and depends on Cu(II) sequestration for antibacterial activity. Copper, but
  not iron, supplementation reversed the bacteriostatic effect, so
  `iron ion binding` was kept as a secondary molecular activity while
  `metal chelating activity` was treated as the core function.
- PMID:22092765 showed that R. microplus microplusin is fungistatic toward
  Cryptococcus neoformans and that copper supplementation abrogates the
  inhibition, supporting the fungal-defense ISS row.
- The UniProt similarity summary also says microplusin has bacteriostatic
  activity against Gram-positive but not Gram-negative bacteria and fungistatic
  activity against some but not all fungi. The review therefore does not add a
  Gram-negative defense row or generalize the fungal row beyond the existing
  `defense response to fungus`.
- `GO:0016531` copper chaperone activity names copper delivery to a target
  protein, but the R. microplus evidence shows extracellular copper
  sequestration. A 2026-12-05 QuickGO lookup found that the R. microplus
  Q86LE5 UniProt copper-chaperone row is an IDA row from PMID:14642886, the
  isolation and cDNA-cloning paper rather than the later copper-binding study.
  The B7PCF6 ISS row was therefore changed to `MODIFY` with `copper ion
  binding` as the supported lateral replacement and a UniProt `WRONG_TERM`
  source defect.
- `microplusin-goa.tsv` carries the UniProt ISS extracellular-region assertion
  twice with different assignment dates. The review intentionally keeps two
  `GO:0005576`/ISS rows so the YAML has one `existing_annotations` entry per
  GOA row and records the extra upstream assertion as a UniProt
  `DUPLICATE_ASSERTION` source defect.
- B7PCF6 is a reviewed PE 3 entry: every functional annotation on this Ixodes
  peptide is inferred from the R. microplus family member, so direct metal
  binding and antimicrobial rescue assays remain an I. scapularis biology gap.
