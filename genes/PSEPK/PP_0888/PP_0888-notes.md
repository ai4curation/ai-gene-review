# PP_0888 / RoxR evidence audit

## Identity and regulatory architecture

UniProt Q88PG2 is a 186-residue receiver-plus-HTH protein. Pfam Response_reg and HTH_8, CDD REC_RegA-like and a predicted aspartyl-phosphate site support a DNA-binding response regulator. This is not a demonstration of native phosphotransfer. The short sequence has no annotated central AAA+ domain; the PANTHER SF57 DctD name and broad family summary do not establish sigma-54-dependent ATPase activity for this member.

[PMID:18820016](https://doi.org/10.1128/JB.00868-08) identifies PP_0888 as roxR, alongside PP_0887/roxS. UniProt's imported photosynthetic-apparatus name is a misleading homolog-context description. A PROBABLE/CHECK source-text query requests a RoxR description; regA is retained as a possible historical alias, not called a wrong-gene identifier. The immutable record is not edited.

## Perturbation and target attribution

The 2008 publisher full text was read at https://journals.asm.org/doi/full/10.1128/jb.00868-08 (Results, identification and complementation; accessed 2026-12-23). The cache is abstract-only. Exact short excerpts: “mini-Tn5 inserted in locus PP_0887.” and “ddcA::lacZ fusion was restored”.

EU58 disrupts roxS; complementation supplies roxSR. The ddcA reporter therefore establishes a positive system-level effect. Attribution to the DNA-binding output protein RoxR is inferred, not isolated genetically. The sidecar preserves both this attribution uncertainty and unresolved physical binding. Transcriptome changes are not enumerated as direct targets; the recognition motif was proposed computationally.

[PMID:31237428](https://doi.org/10.1111/1751-7915.13455), full cache inspected, shows density-dependent function of ddcA/PP_3332-derived promoters. This does not supply an isolated-RoxR perturbation or occupancy assay. Engineered promoter changes are not native mechanisms.

[PMID:40302248](https://pmc.ncbi.nlm.nih.gov/articles/PMC12041740/), section 4 and Fig. 3, tests a roxSR double deletion and operon complementation under cadmium stress. It supports system-level tolerance; neither Cd binding by RoxR nor a specific cadmium-regulated promoter follows.

## Curation judgement and open biology

Keep phosphorelay signaling and sequence-specific DNA binding; add DNA-binding TF activity as IC from domain architecture plus locus-resolved system experiments. Do not label this as isolated-RoxR IDA/IMP. No sigma-54, photosynthesis, respiratory catalysis, cadmium-binding or transporter function is assigned. [PMID:23760827](https://doi.org/10.1111/j.1758-2229.2012.00349.x) was cached after one rate-limit retry. Its PubMed abstract reports fatty-acid-mediated density signaling through RoxSR. Publisher full text was not retrievable, so this is retained only as an abstract-level system-signaling claim; direct ligand binding and isolated RoxR dependence are not inferred.

## Acquisition and preservation — 2026-12-23 UTC

Seeded with exact UniProt accession and locus alias. The original GOA annotation payloads and downloaded source records are preserved. Falcon failed authentication (403); Perplexity-lite failed for insufficient quota (401); neither produced a report. The retained research-client interpreter was reused without installing another runtime. FEBA data were unreachable, so no fitness artifact or negative biological inference was created. MOD retrieval skipped PSEPK. These notes are authored evidence synthesis, not provider output. Neither gene has an original IBA row; TreeGrafter IEA is not mislabeled as IBA.
