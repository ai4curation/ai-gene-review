# PP_5140 / CadR evidence notes

## Identity and sequence evidence

Q88CP0 is the 147-residue PP_5140 MerR-family protein of KT2440. InterPro IPR011791 and NCBIfam TIGR02047 place it in the CadR/PbrR group. These signatures support metal-responsive transcriptional regulation, but do not identify one physiological metal. The PANTHER subfamily label ZntR is not a native zinc-affinity measurement.

## Primary reporter paper and strain scope

[PMID:31730797](https://doi.org/10.1016/j.resmic.2019.11.001) was checked against PubMed and its full author manuscript (Methods 2.2, Results 3.1, Fig. 1–2), accessed 2026-12-23 at https://www.academia.edu/117357969/Original_sequence_divergence_among_Pseudomonas_putida_CadRs_drive_specificity . The local cache is abstract-only and remains unchanged. A short exact Methods excerpt identifying the assay host is: “Escherichia coli K12 strain W3110”.

The native KT2440 construct contains PP_5140 and the divergent PP_5139 promoter region; the latter is called cadA2 here and cadA-3 in the 2025 paper. It responds more strongly to Hg than Cd; weak Zn/Co/Ni responses and no specific Pb/Cu response were reported under the tested conditions. This establishes a target-specific reporter effect in a heterologous host, not native promoter occupancy, direct metal affinity, or mercury detoxification. Hybrid proteins and the 06909 strain have distinct response profiles and are not substituted for Q88CP0. Physical directness remains unresolved. A short exact Results 3.1 excerpt confirms the heterologous context: “reporter system was introduced in E. coli”.

## Native tolerance evidence

[PMID:40302248](https://pmc.ncbi.nlm.nih.gov/articles/PMC12041740/), Table 1 and Results section 4/Fig. 2, links PP_5140 disruption to impaired fitness with Cd and Zn; the deletion competition experiments confirm the pooled-screen result. This supports native tolerance but does not identify a zinc-regulated target or prove zinc binding. In contrast, PP_5139 deletion did not reproduce the Zn phenotype. Do not explain all CadR phenotypes through that one target.

Section 3.3.5.3 calls the PP_5139 screen phenotype cobalt even though Table 1 and section 3.3.2 identify cadmium. Its discussion also combines homologs from multiple strains. These narrative statements are not used to assign native ligand affinity or new targets. The cache is preserved verbatim.

## Annotation decisions

Retain DNA-binding TF activity, positive transcriptional regulation, and general metal ion binding. The mapping signature spans CadR/PbrR and does not warrant converting its metal-binding row to one ion. Reporter output is not a binding assay. The original CueR/CadR-PbrR family-specific DNA-binding mapping supports refinement to sequence-specific DNA binding (GO:0043565, checked live in QuickGO). Mark the generic transcription row over-annotated: regulatory control is already represented and a separate RNA-synthesis role is unestablished. Record promoter activation and metal-efflux pathway context in a sidecar, without adding a transporter activity or asserting that CadR performs the transport step. A role in Cd/Zn tolerance does not by itself identify the molecular mechanism of each phenotype.

## Retrieval provenance — 2026-12-23 UTC

The review was seeded with `just fetch-gene` using the exact UniProt accession and locus alias. Existing source records and publication caches were preserved. Falcon returned HTTP 403 authentication failure; the Perplexity-lite fallback returned HTTP 401 insufficient quota. Neither produced research content. These are authored notes, not a provider report. `fetch-gene-pmids` found no PMID-backed original GOA rows. FEBA acquisition failed because neither a local database nor the remote source was reachable; no fitness artifact or negative biological conclusion was generated. MOD retrieval correctly skipped PSEPK. No original row has an IBA evidence code, so no PAINT-loss adjudication is required.
