# Insr (mouse, UniProtKB:P15208) curation notes

## Provenance of these notes

No provider deep-research report (Falcon, Perplexity, OpenAI) was available for
this gene, and none was generated. These notes replace it: they were compiled by
reading the UniProt record (`Insr-uniprot.txt`), the PANTHER tree extract
(`Insr-phylo.yaml`) and the cached publications under `publications/`. Every
literature claim below carries an inline quote taken verbatim from the cached
paper. Most cached papers are abstract-only; the exceptions read in full text are
PMID:23300479, PMID:23906066, PMID:23382219, PMID:31217420, PMID:22428016,
PMID:19188609 and PMID:38061240.

Papers fetched into `publications/` during this review (new cache files):
PMID:8528241, PMID:8612577, PMID:9844629, PMID:10949030, PMID:11000114,
PMID:10025399, PMID:12110165, PMID:1448116, PMID:17274632, PMID:38061240,
PMID:12021765.

## Identity and architecture

- Insr encodes the insulin receptor precursor, cleaved into an extracellular alpha
  chain (28-748, ligand binding) and a beta chain (753-1372) with a single
  transmembrane helix (947-967) and a cytoplasmic tyrosine kinase domain
  (1013-1288). UniProt: "Tetramer of 2 alpha and 2 beta chains linked by disulfide
  bonds. The alpha chains carry the insulin-binding regions, while the beta chains
  carry the kinase domain."
- PANTHER family PTHR24416 (TYROSINE-PROTEIN KINASE RECEPTOR), subfamily
  PTHR24416:SF535 (INSULIN RECEPTOR). The catalytic triad is retained (phylo extract:
  "Insr has K1047 ... (retained), N1154 ... (retained) and D1167 ... (retained)").
- Forms hybrid receptors with IGF1R (UniProt: "Forms a hybrid receptor with IGF1R").

## Molecular function: insulin receptor tyrosine kinase

- Insulin binding triggers trans-autophosphorylation of the activation loop and
  substrate phosphorylation. On the mouse receptor itself
  [PMID:2557333 "insulin stimulates sequential autophosphorylation of tyrosines 1148, 1152
  and 1153, and that the transition from the doubly to the triply phosphorylated
  forms is primarily responsible for the activation of substrate phosphorylation"].
- The receptor phosphorylates IRS proteins; IRS-1 was identified as the major
  insulin-elicited phosphotyrosine protein in mouse adipocytes
  [PMID:8448209 "pp160 is highly homologous to the insulin receptor substrate 1"].
- Recent mouse work: insulin binding by liver plasma membranes and receptor
  phosphorylation measured ex vivo [PMID:35248691 "Mice fed a HFD demonstrated decreased
  insulin signalling compared to mice fed a normal chow diet (ND), indicated by a 3-fold
  decrease in insulin binding"].
- IGF-II signals through the IR-A isoform in fetal liver
  [PMID:20032056 "we propose Igf2 as
  a major regulator of fetal hepatic glycogen metabolism, the insulin receptor as
  its target receptor, and phosphoinositide 3-kinase as the signaling pathway
  leading to glycogen formation in the fetal liver"].

## Signalling partners (protein-binding IPI rows)

- SH2-domain adaptors bind phosphotyrosines on the activated receptor:
  APS/SH2B2 [PMID:10196204 "APS associates with phosphotyrosines situated within the activation
  loop of the insulin receptor via the APS Src homology 2 domain"]; Grb10
  [PMID:8621530 "it exhibited highest affinity for a
  phosphopeptide containing Tyr(P)-1322"].
- Negative regulators: SOCS1/SOCS3 [PMID:15169905 "both SOCS-1 and
  SOCS-3 bind to the insulin receptor in vivo in an insulin-dependent fashion"];
  MG53/TRIM72 ubiquitinates the receptor for degradation [PMID:23354051 "MG53 acts as
  an E3 ligase targeting the insulin receptor and IRS1 for ubiquitin-dependent
  degradation"].
- Trafficking partners: SORLA redirects internalised receptor to the surface
  [PMID:27322061 "SORLA acts as a sorting factor for the insulin receptor (IR)
  that redirects internalized receptor molecules from endosomes to the plasma
  membrane"]; LMBD1 adapts the receptor to clathrin endocytosis
  [PMID:24078630 "LMBD1 interacts with adaptor
  protein-2 and is involved in the unique clathrin-mediated endocytosis of the IR"].
- Caveolar/raft partners: caveolin-1 [PMID:17699617 "IR form complexes
  with Cav1 and GM3 independently"], caveolin-3/flotillin-1 in muscle (PMID:16455755).
- PMID:22428016 (systemic IL-12 and hepatic dendritic cells) is cited by MGI for an
  Insr protein-binding IPI with IGF1 (P05017). The cached full text never mentions
  insulin or its receptor (0 occurrences of "insulin"), so the reference is wrong for
  this row.

## Localisation

- Plasma membrane, with internalisation to endosomes; lysosomal degradation after
  ligand binding [UniProt: "Binding of insulin to INSR induces internalization and
  lysosomal degradation of the receptor"]; SORLA-dependent recycling (PMID:27322061).
- Caveolae in MEFs [PMID:16513830 "its receptor (IR) is enriched in caveolae, cholesterol-rich
  microdomains of plasma membrane"].

## Mouse genetics: what the knockouts show (necessity, not always participation)

- Global null: neonatal diabetic ketoacidosis and death [PMID:8612577 "they rapidly developed
  diabetic ketoacidosis accompanied by a marked post-natal growth retardation"]; title of
  PMID:8528241 "Early neonatal death in mice homozygous for a null allele of the insulin
  receptor gene".
- Muscle (MIRKO): [PMID:9844629 "These mice display
  elevated fat mass, serum triglycerides, and free fatty acids, but blood glucose,
  serum insulin, and glucose tolerance are normal"].
- Liver (LIRKO): [PMID:10949030 "a failure of insulin to suppress
  hepatic glucose production and to regulate hepatic gene expression"].
- Neurons (NIRKO): [PMID:11000114 "female NIRKO mice showed
  increased food intake"]; in rat, hypothalamic knockdown causes hyperphagia
  [PMID:12021765 "accompanied by rapid onset
  of hyperphagia and increased fat mass"].
- Beta cells (betaIRKO): [PMID:10025399 "The resultant mice
  exhibit a selective loss of insulin secretion in response to glucose"].
- Fat (FIRKO): [PMID:12110165 "These
  mice have low fat mass"].
- Insr;Igf1r double knockouts: exocrine pancreas hypoplasia [PMID:12101187 "Combined inactivation of insulin receptor (Insr) and Igf1
  receptor (Igf1r), but not of either receptor alone, resulted in a 90% decrease
  in the size of the exocrine pancreas"]; adrenal agenesis and gonadal sex reversal
  [PMID:23300479 "embryos lacking
  functional insulin/IGF signaling exhibit (i) complete agenesis of the adrenal
  cortex, (ii) embryonic XY gonadal sex reversal"]; triple Ir/Igf1r/Irr knockout
  [PMID:14628051 "XY mice that are mutant for all three
  receptors develop ovaries"]; epidermis [PMID:23906066 "Loss of epidermal IIS leads to a biased loss of
  ACD, resulting in impaired stratification"].
- Curation judgment: the receptor does signalling work in these tissues (its kinase
  drives PI3K/AKT-FoxO and proliferation programmes), so organ and gonad development
  terms are real but peripheral (KEEP_AS_NON_CORE). Vague organ-level terms and
  terms that only restate a downstream phenotype (meiosis timing in double-knockout
  gonads, heart morphogenesis from a human leprechaunism case) are over-annotations.

## Nuclear insulin receptor and transcription (alignment with human INSR)

A nuclear pool of the insulin receptor has been described in human cells, where it
associates with RNA polymerase II at promoters [PMID:30955890 "IR associates with
RNA polymerase II in the nucleus, with striking enrichment at promoters genome-wide"].
The final human INSR review treats the nuclear-envelope, nuclear-lumen and
regulation-of-transcription rows as KEEP_AS_NON_CORE on this basis. The mouse rows
are ISO/IEA transfers from human with no mouse-specific evidence; to align with the
human review these are kept as real but minor, non-core (not over-annotations).
Transcriptional regulation downstream of the kinase cascade remains indirect; the
nuclear-receptor finding is what makes a direct, non-core role defensible.

## Alignment with the human INSR and IGF1R reviews

- Protein-binding (GO:0005515) rows follow the same bar as the human INSR/IGF1R
  reviews: MODIFY to SH2 domain binding (GO:0042169) only where the cited paper
  itself states the SH2-domain interaction (APS/SH2B2 PMID:10196204; Grb10
  PMID:8621530, PMID:15664450); all partner-identity / regulatory / trafficking
  rows are REMOVE.
- Rows whose human counterpart rests on a direct human experiment (GPCR signalling
  and respiratory burst from PMID:9092559; symbiont entry from PMID:17001305;
  subunit-stoichiometry structural-molecule from PMID:1898103) are
  MARK_AS_OVER_ANNOTATED, not REMOVE, matching the human review's deference to the
  experimental annotation. GTP binding (PMID:9092559) is UNDECIDED, as in the human
  review, because the abstract cannot separate receptor GTP binding from the
  associated Galphai2. Protein kinase activator activity is REMOVE in both.

## Rat ISO sources (GO_REF:0000096, WITH RGD:2917)

Traced in QuickGO (rat P15127). Several rat source rows that feed mouse ISO rows
are pharmacological or disease-model readouts: alpha-lipoic acid binding
(PMID:17274632, computer modelling of a binding site), yolk (PMID:1448116, which
measured receptor mRNA in yolk-sac tissue, not in yolk), cargo receptor activity /
amyloid-beta clearance (PMID:19406747, Abeta oligomer handling), dendritic spine and
neuron projection maintenance (PMID:19188609). Several mouse ISO rows from
GO_REF:0000096 (negative regulation of protein phosphorylation, protein
phosphorylation, peptidyl-tyrosine phosphorylation, negative regulation of
transporter activity, protein autophosphorylation, dendrite, cell body) have no
matching current rat source annotation in QuickGO (queried 2026-12-07).

## Human ISO sources (GO_REF:0000119, WITH P06213)

Several transferred rows rest on single cell-line or patient papers: GTP binding,
GPCR signalling and respiratory burst (PMID:9092559, Galphai2-coupled NADPH oxidase
in human adipocytes); symbiont entry into host cell (PMID:17001305, KSHV-induced
transformation, not viral entry); structural molecule activity (PMID:1898103,
subunit stoichiometry); heart morphogenesis, glycolysis, embryonic development and
developmental growth (PMID:7693131, a leprechaunism patient).

## Reconciliation with the human INSR review (round 2)

Shared terms were aligned with the final human INSR review, applying the 2026-11-14 TOO_GENERAL ruling: TOO_GENERAL is now used only for membrane and signaling receptor complex. Respectably specific terms (protein phosphorylation, cell surface receptor protein tyrosine kinase signaling pathway, regulation of glucose metabolic process, protein domain specific binding, phosphatidylinositol 3-kinase regulatory subunit binding, cell body, endosome) are ACCEPT or KEEP_AS_NON_CORE. Downstream-branch regulation terms (PI3K/AKT, MAPK, glucose import) are KEEP_AS_NON_CORE, so core function 2 now names the insulin receptor signaling pathway and protein autophosphorylation. Remaining deliberate differences:
- GO:0045840 IMP PMID:23906066 is kept as non-core: the mouse study examined mitotic checkpoint arrest directly in Insr/Igf1r-deleted epidermis, unlike the human source; the transferred rows are over-annotated as in human.
- GO:0004672 rat ISO row is accepted, while the IEA row is MODIFYed to GO:0004713, because only the IEA row's own evidence (IPR008266) resolves tyrosine specificity.

## 2026-12-07: core functions consolidated

The separate kinase core function (GO:0004713) was removed because it is entailed by GO:0005009 insulin receptor activity, which is_a GO:0004714 transmembrane receptor protein tyrosine kinase activity (itself is_a GO:0004713). Its protein autophosphorylation process and its supporting quotes were moved into the receptor-activity core function.

## 2027-01-02: propagation_review source comments made row-specific

`source_entities[].comment` is a machine-readable, upstream-facing provenance field, and
20 rows carried one identical boilerplate sentence ("the donor annotation rests on a
disease-model, cell-line or expression observation"). That was inaccurate on several of
them: `GO:0031405` lipoic acid binding rests on computer modelling of a pharmacological
compound, `GO:0060417` yolk on receptor mRNA abundance in yolk-sac tissue (a `SOURCE_BAD`
mapping error, not a weak observation), and `GO:0042327` positive regulation of
phosphorylation on a sound donor behind an over-general term (`TERM_SCOPING_PROBLEM`,
`GRANULARITY_MISMATCH`).

Each comment now states what that donor row actually rests on, taken from the row's own
`reason` and its quotes. No `action`, `root_cause`, `failure_modes`, term, evidence code,
qualifier or `supporting_text` was changed, and no new claim was introduced — only the
comment slot.
