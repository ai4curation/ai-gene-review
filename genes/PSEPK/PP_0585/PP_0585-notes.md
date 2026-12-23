# PP_0585 / predicted CueR evidence notes

## Identity and sequence evidence

Q88QA9 is the 136-residue PP_0585 protein of KT2440. Its UniProt record carries the independent NCBIfam TIGR02044 CueR classification, CDD HTH_CueR and InterPro IPR011789, in addition to the MerR HTH domain. The PANTHER family name dominated by SoxR is not evidence that this member senses redox-cycling drugs.

The live InterPro API entry IPR011789 (accessed 2026-12-23, https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011789/) describes monovalent-metal-responsive transcriptional activators and the Cys-X7-Cys metal-binding loop. Counting from the immutable sequence gives C112 and C120, consistent with that loop; C134/C135 are not assigned metal contacts here. This supports copper-binding and activator predictions without claiming a KT2440 biochemical assay. No direct copper affinity, occupancy, or native transcription assay was found.

A soluble bacterial DNA-binding regulator acts on chromosomal DNA in the cytoplasm. This is a functional location inference from the HTH domain and CueR classification, not reliance on the record's ARBA-only cytoplasm statement. No localization experiment is claimed.

## Target and pathway scope

[PMID:40302248](https://pmc.ncbi.nlm.nih.gov/articles/PMC12041740/), section 3.3.1.1, explicitly states that CueR regulation of KT2440 copA1 has not been verified. Its discussion distinguishes P. aeruginosa experiments from a predicted KT2440 binding motif. This paper is primary research on metal-tolerance fitness, not a CueR perturbation or occupancy assay.

[RegPrecise regulon 50910](https://regprecise.lbl.gov/regulon.jsp?regulon_id=50910), inspected 2026-12-23, predicts copper resistance regulation by PP_0585, including copA/PP_0586 and copper-chaperone loci. This is comparative genomic inference. Predicted targets are retained here rather than entered into the experimental regulatory sidecar; motif occurrence does not establish occupancy or activation in KT2440. The gene's predicted core is copper-responsive transcriptional activation, not copper translocation itself.

## Literature search and annotation decisions

Searched PP_0585 plus copper/regulation, CueR plus KT2440, and the 2025 metal-tolerance paper and its cited 2020 CadR paper. The latter identifies PP_0585 as a CueR homolog but studies PP_5140. Retain the specific family-based TF, copper-binding and activation claims as computational inferences. The original CueR/CadR-PbrR family-specific DNA-binding mapping supports refinement to sequence-specific DNA binding (GO:0043565, checked live in QuickGO). The generic transcription row reflects regulatory control, not RNA synthesis; mark it over-annotated beside the accepted regulation terms. No copper transport, redox-sensing or measured direct-target annotation is added.

## Retrieval provenance — 2026-12-23 UTC

The review was seeded with `just fetch-gene` using the exact UniProt accession and locus alias. Existing source records and publication caches were preserved. Falcon returned HTTP 403 authentication failure; the Perplexity-lite fallback returned HTTP 401 insufficient quota. Neither produced research content. These are authored notes, not a provider report. `fetch-gene-pmids` found no PMID-backed original GOA rows. FEBA acquisition failed because neither a local database nor the remote source was reachable; no fitness artifact or negative biological conclusion was generated. MOD retrieval correctly skipped PSEPK. No original row has an IBA evidence code, so no PAINT-loss adjudication is required.
