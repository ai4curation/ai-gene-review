# Hmgcs2 (rat) - Research Notes

## Gene Identity

- **Gene**: Hmgcs2 (3-hydroxy-3-methylglutaryl-CoA synthase, mitochondrial)
- **UniProt**: P22791
- **EC**: 2.3.3.10
- **Species**: Rattus norvegicus
- **NCBI Gene**: 24450

## Core Biochemistry

Hmgcs2 catalyzes the condensation of acetyl-CoA with acetoacetyl-CoA to form
HMG-CoA in the mitochondrial matrix. This is the committed and rate-limiting
step of ketogenesis. The product HMG-CoA is cleaved by HMG-CoA lyase (Hmgcl) to
yield acetoacetate (the first ketone body) and acetyl-CoA.

Key references:
- [source: PMID:1971108 "We report the isolation and characterization of a 1994-base-pair cDNA that encompasses the entire transcription unit of the mitochondrial 3-hydroxy-3-methylglutaryl coenzyme A (HMG-CoA) synthase (EC 4.1.3.5.) gene from rat"]
- [source: PMID:8097464 "Mitochondrial 3-hydroxy-3-methylglutaryl-coenzyme-A (HMG-CoA) synthase, a liver-specific enzyme, is a constituent of the HMG-CoA cycle responsible for ketone-body synthesis"]

## Regulation

### Succinylation control by glucagon
Glucagon activates HMG-CoA synthase by decreasing succinylation. In fed rats,
the enzyme is ~40% succinylated and inactive; glucagon lowers succinyl-CoA and
decreases succinylation to <10%, activating the enzyme.
- [source: PMID:1967579 "mitochondrial HMG-CoA synthase in fed rats is normally substantially succinylated (about 40%) and inactivated, and that glucagon increases the activity of HMG-CoA synthase by lowering the concentration of succinyl-CoA"]

### Insulin repression via FKHRL1
Insulin inhibits HMGCS2 gene expression through the forkhead transcription
factor FKHRL1 (FOXO3a). An FKHRL1-responsive element (AAAAATA) at -211 bp
mediates transcriptional repression.
- [source: PMID:12027802 "(FKHR) subclass of the Fox family of transcription factors, stimulates transcription from transfected 3-hydroxy-3-methylglutaryl-CoA synthase promoter-luciferase reporter constructs, and that this stimulation is repressed by insulin."]

### Starvation, fat feeding, diabetes
Protein rapidly increases in response to cAMP, dexamethasone, starvation, fat
feeding, and diabetes; decreased by insulin and refeeding.
- [source: PMID:7902069 "The amount of mitochondrial HMG-CoA synthase protein rapidly increased in response to cyclic AMP, dexamethasone, starvation, fat feeding, and diabetes, whereas it was decreased by insulin and refeeding"]

### Glucocorticoid regulation
Dexamethasone effects: decreases mit. HMG-CoA synthase activity in suckling
rat liver and intestine.
- [source: PMID:9546617 "Dexamethasone produced a 2 fold increase in mRNA and activity of CPT I in intestine, but led to a decrease in mit. HMG-CoA synthase"]
- [source: PMID:9798904 "glucocorticoid hydrocortisone effects a selective fourfold increase in mHS mRNA abundances in both neonatal meningeal fibroblasts and neonatal cortical astrocytes"]

### Succinylation/desuccinylation (post-translational)
UniProt notes that SIRT5 desuccinylates HMGCS2; succinylation at Lys-83 and
Lys-310 inhibits activity.

## Tissue Expression and Development

### Developmental expression
Expressed in liver, intestine, and kidney of suckling rats. Postnatal increase
correlates with glucagon levels. Expression disappears from intestine and kidney
upon weaning to high-carbohydrate diet but is re-induced by high-fat diet.
- [source: PMID:8099282 "Hepatic, intestinal and renal HMG-CoA synthase mRNA levels increased slowly during foetal life and markedly after birth"]
- "The expression of mitochondrial 3-hydroxy-3-methylglutaryl-coenzyme-A synthase in neonatal rat intestine and liver is under transcriptional control" (PMID:8620869)

### Adipose tissue expression
Atypical expression in subcutaneous adipose tissue of male rats, dependent on
age (from 9 weeks) and sex (higher in males). Testosterone-dependent.
- [source: PMID:10357839 "The expression of mtHMG-CoA synthase is suppressed in SC fat pads of castrated male rats whereas treatment of castrated rats with testosterone restores a normal level of expression"]

### Colonic mucosa
Expression modulated by bacterial species, particularly butyrate-producing
bacteria (Clostridium paraputrificum).
- [source: PMID:14686922 "the intestinal flora, through butyrate production, could control the expression of colonic mHMGCoA synthase and glutaminase"]

## Response Annotations Assessment

Most IEP annotations represent expression changes (mRNA or protein levels)
in response to various stimuli. These are valid IEP annotations as they show
differential expression, but they do NOT indicate direct involvement of
Hmgcs2 in those processes -- they indicate the gene is regulated by those
conditions as part of metabolic adaptation.

### Key response annotations verified:
- Response to starvation (PMID:10357839): mRNA measured in adipose tissue
- Response to glucagon (PMID:1967579): direct enzyme activation via desuccinylation
- Response to insulin (PMID:9143333): decreased mRNA/activity in suckling rat
- Response to cAMP (PMID:7902069): protein increased by cAMP treatment
- Response to glucocorticoid (PMID:9546617, PMID:9798904): regulation in suckling rats
- Response to ethanol (PMID:17964421): 4-HNE adduct formation, protein elevation
- Response to fatty acid (PMID:10796071, PMID:20508999): regulation by 3-thia fatty acids and trans fatty acids
- Response to LPS (PMID:11578593): upregulated in astrocytes by LPS
- Response to xenobiotic (PMID:11323196, PMID:15107969): fluvastatin and phenobarbital effects

## BioReason Deep Research Assessment

The BioReason SFT document accurately identifies:
1. The thiolase-like fold architecture
2. The core HMG-CoA synthase catalytic activity
3. Mitochondrial matrix localization
4. Connection to ketogenesis

However, it makes several errors:
- The UniProt summary incorrectly states HMG-CoA is "converted to acetoacetate by
  HMG-CoA reductase (HMGCR)". Actually HMG-CoA lyase (HMGCL) converts HMG-CoA to
  acetoacetate. HMGCR converts HMG-CoA to mevalonate in the cytosol. This is a
  significant factual error in the BioReason document.
- The "GO Term Predictions" sections are empty -- no actual predictions were made
- BioReason does NOT cite any specific PMIDs to support its claims

## Annotation Notes

### Mevalonate pathway annotations
The GO:0010142 (farnesyl diphosphate biosynthetic process, mevalonate pathway) and
GO:0008299 (isoprenoid biosynthetic process) annotations are from phylogenetic/
InterPro inference. While the cytosolic HMGCS1 feeds the mevalonate pathway for
sterol/isoprenoid synthesis, the mitochondrial HMGCS2 predominantly feeds
ketogenesis. The IBA annotation lumps both paralogs. These annotations are
misleading for the mitochondrial isoform.

### GO:0006695 cholesterol biosynthetic process
This is an IEA annotation from UniProtKB-KW. The mitochondrial isoform is not
directly involved in cholesterol biosynthesis; that is the cytosolic HMGCS1.
This is a clear case of paralog confusion.

### identical protein binding (GO:0042802)
ISS/ISO from human P54868. Not informative about specific function.


## Evidence re-review, 2026-09-20

Reviewed all 55 rows against the 29 existing references, available primary abstracts, UniProt and PTHR43323. Newly retrieved PMID:7961793 shows mitochondrial HMG-CoA synthase restoring growth and acetate-to-cholesterol labeling in engineered mevalonate-auxotrophic CHO cells. This disproves an absolute compartment barrier but does not establish physiological rat isoprenoid flux; the mevalonate/FPP and isoprenoid rows are UNDECIDED pending adjudication. The GOA source PTN000222418 remains in the current PAINT slice for synthase/acetyl-CoA functions, but its FPP assertion is absent; this version discrepancy cannot prove why PAINT changed. Acetyl-CoA metabolism, acyltransferase activity and mitochondrial parent terms are valid core properties, and homodimer-based identical-protein binding is retained as non-core. Lung-development, adipose-development and amino-acid-response judgments are UNDECIDED because abstract-only coverage cannot overrule the curated specific experimental claims. The temperature-response challenge is retained in the conditions explicitly reported as showing no effect. New source: [PMID:7961793](https://pubmed.ncbi.nlm.nih.gov/7961793/).


## 2026-09-21: focused OpenScientist report incorporated

Read the entire `mevalonate-and-isoprenoid-synthesis/openscientist.md` report and both delivered CSV artifacts. The report supports the established ketogenic core and emphasizes the HMGCR/mitochondrial compartment distinction. It also acknowledges absence of native compartment-resolved isotope tracing. Those findings do not establish universal exclusion from the pathway. Its recommended removal/NOT rests partly on a failed literature search: PMID:7961793, independently checked against PubMed, explicitly reports cholesterol labeling after mitochondrial HMG-CoA synthase complementation and mitochondrial immunolocalization. The cached paper is abstract-only; no unobserved transport mechanism, rat construct identity or physiological in-vivo flux is inferred. The engineered system is evidence of capacity, not a new core rat pathway assertion.

Live QuickGO returned 55 P22791 annotations, including GO:0008299 IEA (InterPro IPR000590/IPR010122), contrary to the report and its CSV. The earlier GO:0010142 rows are absent from that current release, matching the previously observed PAINT-slice drift, but the original source rows remain intact. Snapshot: `projects/IBA_REVIEW/rereview-2026-09-20/hmgcs2-live-annotations.json`. The report's evidence-code hierarchy is not a substitute for an ancestral-node argument. All three reviewed pathway rows remain UNDECIDED; no NOT assertion is added. Native flux and curator clarification remain follow-up questions.

## Re-review 2026-10-10

GOA refresh (commit a3cf70b6d) changes:
- 2 new rows, both HMG-CoA synthase activity (GO:0004421) from human HMGCS2 (UniProtKB:P54868): one ISO (a donor-split duplicate of the mouse-donor ISO row) and one ISS. Both ACCEPT, matching the direct rat evidence [source: PMID:1971108 "The expression product of the cDNA in Escherichia coli has HMG-CoA synthase activity"].
- 2 rows retired: the GO:0010142 (farnesyl diphosphate biosynthetic process, mevalonate pathway) IBA and IEA rows. GO:0010142 is obsolete (see projects/MEVALONATE_PATHWAY_OBSOLETION.md). Both stay UNDECIDED as set in the 2026-09 reviews; a sentence was added confirming that GOA has withdrawn them.

Other changes:
- The ISO HMG-CoA synthase row whose donor is MGI:MGI:101939 (mouse Hmgcs2) had a summary saying "from human ortholog". It was corrected to name the mouse donor and given a reason and support.
- 12 ACCEPT/KEEP_AS_NON_CORE rows (acetyl-CoA metabolism, mitochondrion, HMG-CoA synthase IEA, acyltransferase, identical protein binding, ketone body biosynthesis ISO) had no `supported_by`. They now cite UniProt CC text (FUNCTION, "SUBCELLULAR LOCATION: Mitochondrion", "SUBUNIT: Homodimer.") or cached papers (PMID:1971108, PMID:17971398, PMID:8097464). No actions changed.
- No stale UniProt quotes were found.

Open questions (unchanged from the 2026-09 reviews):
- UNDECIDED rows needing full text or physiological data: lung development (PMID:7911291), adipose tissue development (PMID:10357839), cellular response to amino acid stimulus (PMID:20508999), isoprenoid biosynthetic process (IEA), and the two retired GO:0010142 rows.
- Response to temperature stimulus (IEP, PMID:10357839) is MARK_AS_OVER_ANNOTATED because the abstract reports expression "independent of ... the thermic environment". The full text has not been read.

Review follow-up 2026-10-17 (PR #4619): four IEP rows went from ACCEPT to KEEP_AS_NON_CORE, each with a term-specific reason: cellular response to insulin stimulus (GO:0032869, PMID:12027802), response to glucagon (GO:0033762, PMID:1967579), response to cAMP (GO:0051591, PMID:7902069) and response to insulin (GO:0032868, PMID:9143333). Each records Hmgcs2 being regulated (transcription repressed, activity changed by desuccinylation, protein induced) rather than Hmgcs2 performing a step of the response. This matches the other IEP response rows here and the standard applied in the Crot review. The GO:0032868 summary claimed insulin lowers Hmgcs2 mRNA, but its own quote says "little effect on the mRNA levels"; the summary was corrected. Response to starvation (GO:0042594) stays ACCEPT, because ketone body synthesis by Hmgcs2 is itself the hepatic starvation response.
