# PP_0401 / KsgA curation notes

## 2026-12-18 — methyltransferase boundary case

Q88QT6/PP_0401 is the 267-residue KsgA (UniProt primary name rsmA) 16S rRNA dimethyltransferase. This is not the small CsrA-family regulatory RsmA at PP_4472. The review uses ksgA with the source alias rsmA retained and a stable-locus directory. No transcription-factor targets, effector or regulatory sign are assigned to this enzyme.

UniProt HAMAP MF_00607, EC:2.1.1.182 and RHEA:19609 specify dimethylation of A1518/A1519 in 16S rRNA. The conserved reaction is accepted; no direct biochemical assay of Q88QT6 is claimed. Searches on 2026-12-18 for `"Pseudomonas putida" "PP_0401" KsgA` and `"Pseudomonas putida" "Q88QT6" methyltransferase` found database/orthology records but no locus-specific primary biochemical study. This bounded search is not a claim that none exists. A commercial recombinant-protein listing is not functional evidence and is not used.

## Source tracing and ontology

The original IPR011530 rRNA-processing source was inspected at https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011530/ on 2026-12-18. It states:

> The bacterial enzyme KsgA catalyses the transfer of a total of four methyl groups from S-adenosyl-l-methionine (S-AdoMet) to two adjacent adenosine bases in 16S rRNA.

Its later discussion of yeast Dim1 pre-rRNA processing and mitochondrial TFB transcription must not be transferred as distinct bacterial functions. GO:0031167 rRNA methylation is a descendant of both rRNA modification and rRNA processing in the live QuickGO is_a/part_of closure inspected on 2026-12-18, so those broad process rows can be refined using their own KsgA methylation evidence. The specific methylation process also satisfies participation: KsgA catalyses the modification.

IPR020596 and IPR020598 describe the conserved site and N-terminal domain of this methylase family. The IPR011530 member signatures are HAMAP MF_00607 and NCBIfam TIGR00755; this original source chain identifies the A1518/A1519-specific enzyme and supports refining the combined InterPro/TreeGrafter dimethyltransferase row to GO:0052908. The UniRule UR000098205 / HAMAP MF_00607 row supports the finer A1518/A1519 activity through its own functional record. The EC/Rhea row independently asserts that exact reaction. No new GO annotation is needed.

## Acquisition limits

Falcon generation was attempted only for this previously missing research: authentication failed (403). The perplexity-lite fallback failed with insufficient quota (401). No provider report was produced and no existing provider output was edited or refreshed. Manual source research is recorded here. GOA publication caching found no PMID rows. FEBA could not reach a local or remote data source and wrote no artifact; this is a data-access limit, not evidence of no phenotype. MOD description acquisition correctly skipped PSEPK. The PTHR11727 metadata endpoint returned 404 during fetch; no PAINT or family-wide loss conclusion follows. All seed rows are IEA, not IBA. Conserved enzyme function can be assessed from the downloaded record and original mapping sources despite the missing family metadata.

## 2026-12-21 — PR review follow-up

Bacterial cytoplasm is retained as ACCEPT because it is the functional intracellular compartment; it is not subject to the eukaryotic TOO_GENERAL rule. The compatible cytosol row remains.
Removed evidence-assessment wording from the biological description.
