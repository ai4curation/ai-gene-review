# ntrC audit notes

## 2026-12-10

Corrected the DNA-binding review action from MARK_AS_OVER_ANNOTATED to MODIFY: the claim is true and the supported descendant GO:0000976 is already annotated. PMID:19648236 and PMID:20735780 establish promoter binding by footprinting. Machine annotation fields are preserved.


## 2026-12-12 — PR #7956 review follow-up

Added verbatim footprinting passages from PMID:19648236 and PMID:20735780 to the existing DNA-binding refinement. The action and original annotation payload are unchanged.


## 2026-12-19 — nitrogen-regulation audit

The principal nitrogen reporters in PMID:19648236 and PMID:20735780 use KT2442 and its ΔntrC derivative MPO201; KT2440 is the reference background. The 2009 IHF comparison additionally uses KT2440 and KT2440-IHF3. Preserve that distinction rather than relabelling every experiment KT2440.

[PMID:19648236](https://journals.asm.org/doi/full/10.1128/jb.00744-09), full text, Figures 3–4 and 6–8: purified constitutive NtrC(D55E,S161F) supports glnK footprinting and heparin-resistant open-complex formation with sigma54/core RNAP and IHF. codB/ureD activation combines reporters and binding, not full-length purified transcription assays. dppA binding does not establish a signed functional edge. Reference-locus anchors are glnK PP_5234, codB PP_3187, ureD PP_2842 and gdhA PP_0675.

[PMID:20735780](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2958.2010.07329.x), full text: gdhA reporters, binding and transcription support direct repression. The proposed repressor loop enhances repression but is not obligatory. Repression can occur without NtrC phosphorylation; do not extend the phosphorylation requirement for activation to this target.

Electronic-source review: IPR010114 identifies the NtrC transcription-regulator family and supports refining generic DNA binding to regulatory-region binding. The original IPR002078 sigma54-interaction-domain source supports activation, not target-specific repression: refine GO:0006355 only to GO:0045893. The separate experimental negative-regulation row remains accepted. UniProt Q88CY1 independently records the receiver/AAA+/DNA-binding architecture and RuleBase RU365013 mechanism.

GO:0032993 definition/comment checked via the [QuickGO API](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0032993): "Protein complexes that interact with DNA e.g. transcription factor complexes should not be classified here." The three generic component rows are over-annotated; the promoter-binding assays remain valid. A proposed regulatory DNA loop is insufficient here to assert a separate obligatory nucleoprotein assembly.

Existing Falcon research and downloaded publications are preserved verbatim. The Falcon report already distinguishes KT2442; the correction belongs in the curated review. No new GO process is inferred from nitrogen-source utilization or oxidative-stress phenotypes. The sidecar is a supported target subset, not the full regulon. FEBA acquisition was attempted separately; see batch validation record for the outcome.

Original InterPro signature text checked on 2026-12-19 at https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002078/: "This entry represents the whole ATP-binding domain, including the ATP-binding motif A and the motif B."

FEBA retrieval failed because neither a local database nor the remote data source was reachable; no fitness artifact was written. This is not evidence of no fitness phenotype.

## 2026-12-21 — review follow-up

Database quotations now cite GO:0032993 and InterPro directly rather than mutable notes. The sources are https://www.ebi.ac.uk/QuickGO/term/GO:0032993 and https://www.ebi.ac.uk/interpro/entry/InterPro/IPR002078/. These externally checked database excerpts are not certified by cached-publication quote matching.
Annotation summaries now state biological claims; source-specific rationale remains in reason. The sidecar records nitrogen acquisition and assimilation as regulated pathway context.


## 2026-12-22 — protein-DNA complex scope correction

The earlier scope exclusion is withdrawn after distinguishing a protein-only TF complex from a functional assembly containing promoter DNA. GO:0032993 includes DNA as a constituent; its is_a child GO:0034206 (enhanceosome) explicitly contains transcription factors and enhancer DNA. This ontology example establishes that functional TF–DNA assemblies are not categorically excluded; it does not assign an enhanceosome to this bacterial protein. The primary promoter-binding evidence supports the DNA-containing assembly as core. This is consistent with the HexR/PtxS control interpretation in COLLECTF_EVALUATION. It is not evidence of a CollecTF or PANTHER source error. Existing provider and publication files remain unchanged.

Ontology checked: [GO:0032993](https://www.ebi.ac.uk/QuickGO/term/GO:0032993) and its [GO:0034206 child](https://www.ebi.ac.uk/QuickGO/term/GO:0034206). This supersedes the earlier categorical over-annotation decision and any corresponding unreported source query. All original annotation payloads and experimental strain limits are preserved.

## 2026-12-22 — review provenance and pathway identifiers

Replaced a protein-name label in core-function support with the UniProt CC:FUNCTION statement identifying the NtrB/NtrC system, explicitly tagged as CC:FUNCTION; the primary PMID:17965157 evidence remains alongside it. This is an inferred functional statement, not a new experimental claim.

The sidecar process now names GO:0019740 nitrogen utilization, the process being regulated; GO:0006808 regulation of nitrogen utilization remains the regulator's own process annotation. QuickGO confirms that GO:0006808 regulates GO:0019740 (checked 2026-12-22). No new direct-participation annotation is proposed. A suggested question records the remaining ontology-comment ambiguity about operator-bound assemblies; it is not a source defect or an upstream notification.

Corrected the earlier 04:36 history record's section list in place because that session did not edit a sidecar. This follow-up does edit the NtrC sidecar, and its own new history record lists it.
