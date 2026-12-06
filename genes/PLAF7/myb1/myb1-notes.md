# myb1 curation notes

## Evidence summary

PfMyb1/Q8IEF6 is a 414 aa nuclear Myb-family transcription factor. UniProt
curates it as a transcriptional activator that binds Myb regulatory elements and
directly regulates erythrocytic-cycle genes involved in cell-cycle regulation
and progression.

`just fetch-gene` found 11 current GOA rows and fetched only two GOA-cited
PMIDs. Both PMID caches are abstract-only, and the `PMID:15500927` cache has no
abstract text beyond citation metadata. The later Gissot et al. abstract
summarizes that Boschet et al. had shown PfMyb1 in nuclear extracts with DNA
binding activity and specific binding to Myb regulatory elements. Gissot et al.
then reduced pfmyb1 transcript and protein with long dsRNA, observed 40 percent
growth inhibition and mortality during the trophozoite-to-schizont transition,
found differentially expressed transcripts on a thematic array, and used ChIP
to detect PfMyb1 bound to several promoters in parasite nuclei.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0003700 DNA-binding transcription factor activity` | `ACCEPT` | Core molecular function; supported by the Boschet et al. EMSA work as summarized in the 2005 abstract and curated by UniProt. |
| `GO:0005634 nucleus` | `ACCEPT` | Core location; PfMyb1 was assayed from nuclear extracts and by ChIP in parasite nuclei. |
| `GO:0006355 regulation of DNA-templated transcription` | `TOO_GENERAL` | True but less informative than the positive-regulation descendant already asserted for PfMyb1. |
| `GO:0007346 regulation of mitotic cell cycle` | `ACCEPT` | The 2005 knockdown and microarray data connect PfMyb1 to trophozoite-to-schizont progression and cell-cycle-gene regulation. |
| `GO:0045893 positive regulation of DNA-templated transcription` | `ACCEPT` | UniProt curates PfMyb1 as a transcriptional activator, and the 2005 ChIP/knockdown work supports direct regulation of target promoters. |

## PANTHER and PAINT note

The current PLAF7 QuickGO snapshot has no IBA rows for myb1 even though UniProt
places the entry in the broad `PTHR46621` Myb-like DNA-binding family. `just
paint-losses PLAF7 myb1` reports that Q8IEF6 is not a leaf of this tree. Because
`PTHR46621` is a broad Myb-like DNA-binding family rather than a PfMyb1-specific
transcription-factor tree, the first PAINT request is tree placement/review for
Q8IEF6 rather than propagation of these Plasmodium-stage terms across the whole
family.

## Deep research

`just deep-research-falcon PLAF7 myb1 --fallback perplexity-lite` failed in this
checkout because neither the Falcon nor Perplexity provider was available. The
manual review therefore used the current UniProt and QuickGO fetches, the two
cached GOA PMID records, and the 2005 abstract's summary of the 2004 PfMyb1
DNA-binding paper.
