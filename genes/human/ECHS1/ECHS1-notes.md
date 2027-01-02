# ECHS1 (P30084) research notes

Human short-chain enoyl-CoA hydratase 1 / mitochondrial enoyl-CoA hydratase ("crotonase"); EC 4.2.1.17. HGNC:3151, chromosome 10q26.2-q26.3.

## Core enzymatic function

ECHS1 catalyses the second step of the mitochondrial beta-oxidation spiral: reversible hydration of a 2-trans-enoyl-CoA to the corresponding (3S)-3-hydroxyacyl-CoA.

- UniProt FUNCTION: "Converts unsaturated trans-2-enoyl-CoA species ((2E)-enoyl-CoA) to the corresponding (3S)-3hydroxyacyl-CoA species through addition of a water molecule to the double bond" and "Plays a key role in the beta-oxidation spiral of short- and medium-chain fatty acid oxidation" (UniProtKB P30084, ECO:0000269|PubMed:25125611, PubMed:26251176).
- Catalyzes hydration of medium- and short-chain enoyl-CoA from C4 up to C16 [source: file:human/ECHS1/ECHS1-uniprot.txt "Catalyzes the hydration of medium- and short-chained fatty enoyl-CoA thioesters from 4 carbons long (C4) up to C16"] (UniProt).
- Catalytic activity EC 4.2.1.17 experimentally established [UniProt EC=4.2.1.17 {ECO:0000269|PubMed:26251176}].
- Also has a slower secondary delta(3)-delta(2)-enoyl-CoA isomerase activity (EC 5.3.3.8), by similarity to rat (P14604); UniProt: "At a lower rate than the hydratase reaction, catalyzes the isomerase reaction of trans-3-enoyl-CoA species ... to trans-2-enoyl-CoA species" (ECO:0000250|UniProtKB:P14604). This isomerase activity is NOT experimentally demonstrated in human ECHS1 (electronic/by-similarity only).

### Substrate range (PMID:26251176, abstract)
"Human ECHS1 catalyses the hydration of five substrates via different metabolic pathways, with the highest specificity for crotonyl-CoA and the lowest specificity for tiglyl-CoA." [PMID:26251176 abstract]. UniProt records experimental KM/Vmax: KM=12.75 uM crotonyl-CoA, 34.04 uM acryloyl-CoA, 45.83 uM 3-methylcrotonyl-CoA, 57.87 uM tiglyl-CoA. So ECHS1 acts on crotonyl-CoA (beta-oxidation), acryloyl-CoA, 3-methylcrotonyl-CoA, methacrylyl-CoA, tiglyl-CoA — bridging fatty-acid beta-oxidation and branched-chain amino acid catabolism.

## Branched-chain amino acid / valine catabolism role

ECHS1 deficiency (ECHS1D, MIM:616277) is "A severe, autosomal recessive inborn error affecting valine metabolism" [UniProt DISEASE]. Disease attributed largely to toxic accumulation of valine-pathway intermediates (methacrylyl-CoA, acryloyl-CoA) rather than the beta-oxidation defect.

- PMID:26251176 abstract: "Short-chain enoyl-CoA hydratase-ECHS1-catalyses many metabolic pathways, including mitochondrial short-chain fatty acid β-oxidation and branched-chain amino acid catabolic pathways". The mild patients "have a mild form of ECHS1 deficiency harbouring defective valine catabolic and β-oxidation pathways." Affected patients excrete "N-acetyl-S-(2-carboxypropyl)cysteine, a metabolite of methacrylyl-CoA."
- In valine catabolism, ECHS1 hydrates methacrylyl-CoA to (S)-3-hydroxyisobutyryl-CoA (Reactome R-HSA-70870 "ECHS1 hydrates methacrylyl-CoA"; UniProt CATALYTIC ACTIVITY: "2-methylpropenoyl-CoA + H2O = (S)-3-hydroxyisobutanoyl-CoA"). HIBCH acts downstream. ECHS1 also hydrates 3-methylcrotonyl-CoA (leucine pathway) and tiglyl-CoA (isoleucine pathway), per substrate panel.
- PMID:40056416 (Cell Rep 2025, abstract): loss of ECHS1 or HIBCH causes "abnormal mitochondrial morphology and respiratory defects"; "Elevated lysine methacrylation (Kmea) is observed in both HIBCH- and ECHS1-deficient cells and fly tissues." Provides the FlyBase IMP for L-valine catabolic process (PMID:40056416) and IDA for mitochondrial matrix localization. The proposed mechanism is that accumulating methacrylyl-CoA drives ectopic protein lysine methacrylation. Supports ECHS1's role in valine catabolism (its loss accumulates valine-pathway intermediate methacrylyl-CoA).

## Subcellular localization

- Soluble homohexamer (dimer of trimers) in the mitochondrial matrix [source: file:human/ECHS1/ECHS1-uniprot.txt "Homohexamer; dimer of trimers"] (UniProt SUBUNIT) [source: file:human/ECHS1/ECHS1-uniprot.txt "Mitochondrion matrix"] (SUBCELLULAR LOCATION). Crystal/EM structures: PDB 2HW5 (with crotonyl-CoA), 8ZRU-8ZRY.
- N-terminal mitochondrial transit peptide (residues 1-27), cleaved after Phe-27 [UniProt TRANSIT 1..27; PubMed:25944712].
- Experimental localization: mitochondrial matrix IDA from PMID:40056416 (FlyBase); mitochondrion IDA from HPA; mitochondrion HTP from PMID:34800366 (mitochondrial proteome). All consistent.

## Protein-protein interactions (IPI annotations, GO:0005515)

All "protein binding" annotations are from interaction screens; none is the core function, and bare "protein binding" is uninformative per curation guidelines.
- STAT3 (P40763, P42227 mouse): PMID:23416296 "ECHS1 interacts with STAT3 and negatively regulates STAT3 signaling" — yeast two-hybrid + GST-pulldown + co-IP; "ECHS1 specifically represses STAT3 activity ... through inhibiting STAT3 phosphorylation." Possible moonlighting/regulatory role but not metabolic core function.
- LRRK2 (Q5S007): PMID:24510904 (LRRK2 interactor screen, Parkinson disease), PMID:24947832 (LRRK1/LRRK2 interactome), PMID:31046837 (LRRK2-G2019S/SERCA in astrocytes). These are large-scale interactor screens; ECHS1 appears as a hit but no dedicated functional follow-up establishing a metabolic role.
- AIP/Tom20 system (Q15388 = AIP, Q9NS69 = ?): PMID:14557246 "AIP is a mitochondrial import mediator that binds to both import receptor Tom20 and preproteins." ECHS1 is a model mitochondrial preprotein/import substrate here, not a functional partner.

## Annotation-specific notes

- GO:0003824 "catalytic activity" (IEA, InterPro): correct but uninformatively broad; subsumed by enoyl-CoA hydratase activity. MARK_AS_OVER_ANNOTATED / generalize-down.
- GO:0004165 "delta(3)-delta(2)-enoyl-CoA isomerase activity" (IEA, EC 5.3.3.8): by-similarity only (ECO:0000250 from rat P14604); not experimentally shown in human. Keep as non-core (plausible secondary activity).
- GO:0004300 "enoyl-CoA hydratase activity": the CORE MF. EXP/IDA from PMID:26251176 directly support.
- GO:0018812 "3-hydroxyacyl-CoA dehydratase activity" (IEA RHEA): RHEA:16105 = EC 4.2.1.17 reaction written in dehydratase direction; this is the same reaction as enoyl-CoA hydratase activity. Essentially synonymous/parent-ish of the hydratase MF.
- GO:0043956 "3-hydroxypropionyl-CoA dehydratase activity" (IDA PMID:26251176 + IEA RHEA:26518): acryloyl-CoA hydration (3-hydroxypropanoyl-CoA <=> acryloyl-CoA + H2O). Experimentally supported (acryloyl-CoA in substrate panel). Specific, valid.
- GO:0120092 "(2E)-butenoyl-CoA hydratase activity" (IEA RHEA): crotonyl-CoA hydration — the highest-specificity substrate, experimentally measured. Valid, specific.
- GO:0006635 "fatty acid beta-oxidation": core BP; IDA from PMID:26251176, plus IBA/IEA/TAS. ACCEPT.
- GO:0006574 "L-valine catabolic process": core BP; IMP from PMID:40056416 (FlyBase), IEA. ACCEPT.
- GO:0009083 "branched-chain amino acid catabolic process": valid BP (parent of valine catabolism); TAS Reactome + IEA. Keep; valine catabolism is the more specific term.
- GO:0170035 "L-amino acid catabolic process" (IEA ARBA): overly broad parent of valine/BCAA catabolism. MARK_AS_OVER_ANNOTATED.
- GO:0019477 "L-lysine catabolic process" (IMP PMID:37198486, FlyBase): PMID:37198486 (glioma stem cells) shows ECHS1 is the crotonyl-CoA HYDRATASE whose downregulation accumulates crotonyl-CoA (a product of lysine catabolism via GCDH) and drives histone crotonylation. ECHS1 consumes crotonyl-CoA (a lysine-catabolism intermediate); whether ECHS1 is truly "involved in" L-lysine catabolic process vs. acting on a shared crotonyl-CoA pool is debatable. The IMP is curator-assigned from experimental data (full text available, confirms ECHS1 KD increases crotonyl-CoA). Defer to curator; keep as non-core.
- GO:0005759 "mitochondrial matrix" / GO:0005739 "mitochondrion": correct localization (IDA PMID:40056416, IDA HPA, TAS Reactome). Matrix is the precise term. ACCEPT matrix as core location; mitochondrion is the less specific parent.
- GO:0005515 "protein binding" (multiple IPI): keep as non-core (real interactions, uninformative term).

## Disease (context, not for GO core)

ECHS1D (MIM:616277): Leigh-like mitochondrial encephalopathy; basal ganglia lesions, neurodegeneration, psychomotor delay, hypotonia, spasticity, lactic acidosis [UniProt DISEASE; PMIDs 25125611, 25393721, 26000322, 26251176, 26741492, 27221955]. PMID:25125611 (Brain 2014) framed it as "a new inborn error of metabolism affecting valine metabolism" (title). Note: PMID:25125611 NOT cached in publications/ (abstract-only / not available); cited in UniProt only, not a GOA reference here.


## 2026-10-18 source reassessment

This dated assessment supersedes the earlier reaction, interaction-identity and access interpretations while retaining the original notes above. The 53 reviewed source assertions comprise 49 historical assertions and four newly explicit partner contexts. The decisions are 40 ACCEPT, eight MODIFY and five KEEP_AS_NON_CORE; none is NEW. The [evidence guide](ECHS1-source-guide.md) provides source locators and assay limits, and the [reproducible extracts](ECHS1-evidence/README.md) expose selected interaction and mitochondrial-inventory records.

The biochemical synthesis is one mitochondrial enoyl-CoA hydratase function with fatty acid beta-oxidation and valine-catabolism contexts. The original human PMID:26251176 was recovered separately from the unchanged abstract-only cache. Its 51-fold partially purified HEK293 preparation supports direct hydration of several substrates; methacrylyl-CoA was assessed with a rat-HIBCH coupled assay. Acryloyl-CoA is chemically distinct from the methacrylyl-CoA used in the valine step. The old second core paired GO:0043956 with the wrong substrate/process description; its supported acryloyl reaction is now described within the same enzyme core. Weak tiglyl turnover is retained without claiming dominant isoleucine flux. The 290-residue precursor and mature residues 28–290 are processed forms, not alternative splice products.

The rat PMID:10074351 abstract directly supports a minor isomerase activity, which positively grounds the human similarity annotation. A human isomerase assay remains unresolved. In the human glioma study PMID:37198486, ECHS1 perturbation affects a lysine-derived crotonyl-CoA pool and downstream histone crotonylation; this supports a contextual lysine-catabolism role. ECHS1 is not assigned the histone-modifying activity performed by other enzymes.

The STAT3 evidence distinguishes human STAT3 from mouse Stat3 constructs in human HEK293T host cells. Verified DNA-binding transcription-factor identity supports a binding-class refinement without making ECHS1 a transcription factor. Three LRRK2 associations support protein kinase binding, with protein-array and AP-MS scope stated explicitly and no inferred ECHS1 phosphorylation. The actual import partners are TOMM20/Q15388 and TOMM22/Q9NS69; the old identity shorthand in these notes was incorrect. Their precursor-recognition interactions remain positive generic protein binding, retained as non-core under the explicit [project policy](../../../projects/CLINGEN_MENDELIAN.md) when no informative supported refinement is established.

Positive mitochondrial observations remain core at their actual resolution. HPA labels the individual mitochondrial location as enhanced, and the MitoCoP supplementary workbook contains the exact human target. Neither source is converted into a matrix-specific imaging claim. The 2025 original body and the endothelial-proteomics target table were not recovered; correct established assertions are retained with curator deference and explicit access limits. All inherited excerpts and their cache-related flags remain preserved, while reference assessments separately describe recovered originals.

Reactome R-HSA-9916717 is explicitly a failed mutant reaction linked to normal reaction R-HSA-70870, not evidence that the mutant set catalyzes hydration. Its gene-level activity and matrix assertions are retained with that context. Normal beta-oxidation and valine events resolve to the human ECHS1 mature-chain hexamer. The PAINT mitochondrial and beta-oxidation IBDs lie on the exact human target lineage without a target-lineage loss event; legitimate self-grounding and donor counts are not reasons to reject them.

The old GOA bytes are preserved in [the historical source snapshot](source-snapshots/2026-10-18-main-79a54db788da/ECHS1-goa.tsv); [source provenance](ECHS1-source-provenance.yaml) records both hashes and the current import. Only historical index 10 receives a retirement flag for snapshot absence, independently of its biological refinement from obsolete GO:0170035 to valine catabolism. Four genuine current partner assertions are appended without changing the historical identities. Existing UniProt and publication caches remain unchanged; independent downloaded variants are not substituted. The configured automated literature provider and fallback returned access/quota failures, so the scientific assessment used the cited primary and database sources.


## Follow-up source reconciliation (2026-10-18)

All 53 source dictionaries and all 27 inherited supporting-text occurrences are preserved. The historical GOA had 51 raw contexts represented by 49 review rows: human STAT3/P40763 and mouse Stat3/P42227 were collapsed into one review, and TOMM20/Q15388 and TOMM22/Q9NS69 into another. Those four explicit partner contexts are restored at indices 49–52. The superseded aggregates at indices 11 and 45 are retained with `retired: true`; their positive binding reviews remain. Index 10 has a different lifecycle: its exact obsolete-term source context is absent from current GOA. This leaves 50 active contexts and three retained historical representations. The three LRRK2 rows have one-to-one source joins and are not duplicates. See [source provenance](ECHS1-source-provenance.yaml).

The InterPro IPR018376 hydratase/isomerase conserved site supports broad catalysis without identifying a particular reaction. Its root catalytic-activity assertion is TOO_GENERAL; the independently supported specific hydratase assertions remain accepted. The broader branched-chain catabolism rows remain ACCEPT because ECHS1 performs the valine-branch hydration step. They do not assert equal physiological contributions to all branches. Literal RHEA/EC mapping identifiers and upstream rat isomerase evidence are distinguished in the propagation assessment.

Reference availability and quotation origin are separate. PMID:26251176 was read as an external original although its normal cache remains abstract-only. Its 13 inherited supporting passages are now marked ABSTRACT; the inherited PMID:14557246 title passage is marked TITLE. Stale per-passage availability flags have been removed without changing any passage. The two different PMID:26251176 core passages are retained as source excerpts, not counted as independent experiments. PMID:25125611 now has a normal abstract-only cache; the earlier statement that it was not cached records the earlier state and is superseded here.

The biological description now states the measured substrate range without carrying the assay-interpretation caveat. These in vitro substrates do not establish equal physiological contributions to the corresponding pathways. The GO:0043956 decision rests on the existing curator IDA assertion and an independent reading of the original Methods, Results and page-6 Table 2, not solely on the inherited abstract quotation. The externally read original is identifiable by DOI, archived URL and SHA256 in the source guide; it has not replaced the normal abstract cache. No new publication quotations have been introduced.

The [offline evidence package](ECHS1-evidence/README.md) includes the exact three raw inputs, acquisition receipts, a generated source manifest and the unchanged extraction program. Its replay reproduces five IntAct records, six MINT records and two workbook rows byte-for-byte. These records retain species, assay and selection limits, and do not imply ECHS1 phosphorylation, native signaling or matrix-specific imaging.

The preceding strict validation passed with three generic-binding advisories at indices 45, 51 and 52. Supported biologically correct generic binding is retained as non-core under the explicit CLINGEN_MENDELIAN exception when no supported informative binding class is available. The provisional DRAFT status is retained pending the normal status computation for this follow-up; successful checks are not described as warning-free.
