# EED review notes

## 2026-11-29

### Data fetch and research

- `just fetch-gene human EED` seeded 96 GOA rows and fetched the reviewed
  UniProt record.
- `just deep-research-falcon human EED --fallback perplexity-lite` could not run
  in the retained offline runtime because the local `deep_research` CLI exposes
  only the `claude_code` provider. This file records the manual review instead.
- `just fetch-panther-paint PTHR10253` fetched six PAINT IBD rows for the
  EED/ESC/FIE/MES-6 family; `just paint-losses human EED` reported no IRD/IKR
  losses on the human EED lineage.

### Family and module scope

PTHR10253 is a coherent Polycomb WD40-repeat family. The reviewed local members
are human EED, mouse Eed, Drosophila esc, C. elegans mes-6 and plant FIE1/FIE2
orthologs, all PRC2-family subunits. The five PAINT rows inherited by human EED
all describe PRC2 core biology: ESC/E(Z) complex membership, EED allosteric
enzyme activation, nucleosome binding contributed by the PRC2 complex, H3K27me3
heterochromatin formation and negative regulation of transcription by RNA
polymerase II. The sixth PAINT row, `PTN008303550` / `GO:0005677`, is confined
to a plant FIE-containing node and does not reach human EED.

No new module is needed for this PR. The existing
`modules/polycomb_repressive_complexes.yaml` already models EED as the WD40
subunit of the human PRC2 core, records its allosteric H3K27me3-reader effect,
and grounds the PRC2 core in the production EZH2 GO-CAMs. The only cached
GO-CAM that names `UniProtKB:O75530` directly is
`gocams/6516135700000211/6516135700000211-src.yaml`; it uses human EED as ISO
support for a mouse Eed enzyme-activator activity in a TNF receptor / neutral
sphingomyelinase model, so it is not a production human Polycomb model to
review here.

### Annotation calls

The HPA subcellular page for `ENSG00000074266-EED`
(`https://www.proteinatlas.org/ENSG00000074266-EED/subcellular`) lists the main
location as nucleoplasm and states: "Localized to the Nucleoplasm (supported)".
That supports the HPA `GO:0005654` row and gives independent exact support for
the old Reactome TAS nucleoplasm rows, whose local summaries establish a PRC2
or EED-transcription context but do not print the reaction compartment that
Reactome exported to GOA.

Bare `GO:0005515` protein-binding IPIs were all removed under the repository
protein-binding policy. The interactions in those rows are useful evidence of
PRC2 and chromatin-regulatory partners, but the bare parent term does not name
EED's function.

The Ensembl-transfer rows for mouse/rat spinal cord development and pronucleus
were marked over-annotated. They come from developmental contexts downstream of
EED/PRC2 in model mammals, while the human product's conserved direct role is
histone-tail recognition and PRC2 allosteric activation in nuclear chromatin.
The sex-chromatin row was kept as non-core because the human UniProt record
itself states that EED transiently colocalizes with XIST at inactive X
chromosomes.
