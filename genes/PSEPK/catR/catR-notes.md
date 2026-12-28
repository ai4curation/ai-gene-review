# CatR / PP_3716 review notes

## 2026-12-21 — strain and promoter evidence

Q88GK5 is the KT2440 reference CatR; catB, catC and catA-I are PP_3715, PP_3714 and PP_3713 respectively. The review retains all 13 original assertion payloads. The existing Falcon report and all downloaded records are preserved verbatim.

[PMID:1649820](https://journals.asm.org/doi/pdf/10.1128/jb.173.15.4717-4724.1991), full text: PRS2000 and its catR-mutant derivative PRS3026, mobility shifts, hydroxyl-radical footprinting and reporters establish CatR binding and activation. The abstract states “CatR has been shown to specifically bind the catRBC promoter region”. These are comparative P. putida experiments, not native KT2440 occupancy measurements. Table 1 tests catR-lacZ only in PRS2000 with/without benzoate; the mutant comparison tests catBC-lacZ. Historical negative autoregulation is discussed with reference to prior 1990 work. The table does not itself demonstrate KT2440 autorepression; no new negative-regulation annotation is added.

[PMID:9079907](https://journals.asm.org/doi/pdf/10.1128/jb.179.7.2221-2227.1997), full text: Table 1 again identifies PRS2000 lineage. Figure 4 uses DNase I footprinting, not the 1991 hydroxyl-radical assay. Reconstituted catBCA transcription uses E. coli RNA polymerase and requires CatR plus cis,cis-muconate. The short Figure 4 assay-name quotation is attributed to this PMID using supporting_text_fulltext because the preserved cache is abstract-only. The tested promoter mutations and plasmid-borne PaW85 pheBA do not establish additional native KT2440 targets. Regulation of the catBCA operon does not imply a separate catA promoter.

[PMID:18156252](https://journals.asm.org/doi/full/10.1128/jb.01604-07), full text: KT2442 (rifampin-resistant KT2440 derivative) and crc mutant KT2442C1. Cat-gene transcript changes and the authors' statement of CatR-dependent expression supply lineage context; this paper does not assay purified CatR binding or use a catR deletion to isolate that edge. The sidecar therefore records one catBCA promoter relationship with unresolved directness for KT2440, despite direct comparative PRS2000 biochemistry. Downstream catechol catabolism is regulated pathway context, not an involved_in annotation on CatR.

## Electronic and ontology scope

The original combined IEA transcription-factor and transcription-regulation rows cite IPR000847/PTN002411085; the TreeGrafter row is protein-DNA complex. The authored GO_REF findings previously reversed these assignments and are corrected. Broad TF activity remains ACCEPT at its own source granularity. Generic transcription regulation is TOO_GENERAL beside supported positive regulation.

The [GO:0032993 comment](https://www.ebi.ac.uk/QuickGO/term/GO:0032993), checked 2026-12-21, excludes transcription-factor complexes merely interacting with DNA. All four corresponding CC rows are marked over-annotated while retaining binding evidence. This is ontology scope, not a wrong-gene accusation. The comment is cited directly as GO:0032993; locally copied notes do not substitute for source verification.

## Acquisition and limits

Existing provider output was reused, not regenerated. FEBA retrieval was unavailable and produced no artifact; this is not evidence of no fitness phenotype. No IBA rows are present. No additional ligand-binding, dimerization, autorepression or pathway-execution annotation is proposed. Unresolved provider claims remain explicitly bounded in reference_review.

## PR #9223 follow-up — ontology scope query

The GO:0032993 comment retrieved from [QuickGO](https://www.ebi.ac.uk/QuickGO/term/GO:0032993) on 2026-12-21 is:

> Note that this term is intended to classify complexes that have DNA as one of the members of the complex, that is, the complex does not exist if DNA is not present. Protein complexes that interact with DNA e.g. transcription factor complexes should not be classified here.

The three CollecTF rows now carry WRONG_TERM / PROBABLE / CHECK queries addressed to CollecTF (resource COLLECTF). The TreeGrafter row carries a separate PANTHER query. The three reviewed CollecTF assertions cover four upstream CC rows: the two PMID:9079907 IPI rows differ in ECO code and are collapsed in the seeded review. These are unreported scope questions, not confirmed correction notices. CollecTF's bundled binding-site annotations are deliberate practice; the proposed CC interpretation should be considered across sources and sibling reviews. The same issue is relevant to the COLLECTF_EVALUATION project and is recorded in this batch page rather than silently changing other genes.

No new cytoplasm annotation is added simply to fill an aspect. The sources reviewed establish DNA-binding regulation, but no independent localization assay for native KT2440 CatR was verified. A cellular-component gap does not undermine the supported molecular function. The 1997 binding row now quotes the footprint caption alone; the activation excerpt remains on activation claims.

### Export routing correction

The prior claim that the enum lacked COLLECTF was incorrect. All three CollecTF queries now use the existing dedicated resource category, so the exporter routes them to COLLECTF rather than OTHER. The TreeGrafter query remains PANTHER.


## 2026-12-22 — protein-DNA complex scope correction

The earlier scope exclusion is withdrawn after distinguishing a protein-only TF complex from a functional assembly containing promoter DNA. GO:0032993 includes DNA as a constituent; its is_a child GO:0034206 (enhanceosome) explicitly contains transcription factors and enhancer DNA. This ontology example establishes that functional TF–DNA assemblies are not categorically excluded; it does not assign an enhanceosome to this bacterial protein. The primary promoter-binding evidence supports the DNA-containing assembly as core. This is consistent with the HexR/PtxS control interpretation in COLLECTF_EVALUATION. It is not evidence of a CollecTF or PANTHER source error. Existing provider and publication files remain unchanged.

Ontology checked: [GO:0032993](https://www.ebi.ac.uk/QuickGO/term/GO:0032993) and its [GO:0034206 child](https://www.ebi.ac.uk/QuickGO/term/GO:0034206). This supersedes the earlier categorical over-annotation decision and any corresponding unreported source query. All original annotation payloads and experimental strain limits are preserved.
