# CDK4 (human, P11802) — curation notes

## Identity and core biology

CDK4 = cyclin-dependent kinase 4 (EC 2.7.11.22), a 303-aa CMGC-group Ser/Thr protein
kinase, CDC2/CDKX subfamily. It is the catalytic subunit of the cyclin D-CDK4 ("DC")
holoenzyme. Its defining, best-established function is to phosphorylate the
retinoblastoma (RB) family pocket proteins RB1/pRb, RBL1/p107 and RBL2/p130 in early-mid
G1, relieving their repression of E2F and driving the G1/S transition.

- UniProt FUNCTION: "Ser/Thr-kinase component of cyclin D-CDK4 (DC) complexes that
  phosphorylate and inhibit members of the retinoblastoma (RB) protein family including
  RB1 and regulate the cell-cycle during G(1)/S transition." [file:human/CDK4/CDK4-uniprot.txt]
- [source: PMID:19237555 "Cyclin-dependent kinase 4 (CDK4)/cyclin D complexes are expressed early in the G(1) phase of the cell cycle and stimulate the expression of genes required for G(1) progression by phosphorylation of the product of the retinoblastoma gene, pRb."]
- [source: PMID:22094256 "These complexes promote G1-S transition in cancer cells by phosphorylating critical substrates, of which the Retinoblastoma tumor suppressor protein, RB1, as well as the related family members, RBL1 (p107) and RBL2 (p130), remain best characterized."]
- [source: PMID:19237565 "The cyclin D1-cyclin-dependent kinase 4 (CDK4) complex is a key regulator of the transition through the G(1) phase of the cell cycle."]

## Activation and regulation

- Requires BOTH binding of a D-type cyclin (CCND1/2/3) AND activation-loop phosphorylation
  at Thr172 (UniProt ACTIVITY REGULATION; MOD_RES 172 phosphothreonine).
- Cyclin binding is obligatory and is the meaningful MF underlying the many D-cyclin
  "protein binding" rows. [source: PMID:11896535 "immune complexes consisting of cyclin D2 and cdk4 or cyclin D3 and cdk4 were both functional and phosphorylated the RB protein in vitro."]
- CIP/KIP proteins (p21/CDKN1A, p27/CDKN1B, p57/CDKN1C) both promote assembly and, at
  higher stoichiometry, inhibit; they are assembly factors, not only inhibitors.
  [source: PMID:9106657 "the CDK inhibitors p21(CIP), p27(KIP), and p57(KIP2) all promote the association of cdk4 with the D-type cyclins."]
- INK4 proteins (p16/CDKN2A, p15/CDKN2B, p18/CDKN2C, p19/CDKN2D) specifically bind and
  inhibit CDK4/6.
  [source: PMID:8259215 "p16 binds to CDK4 and inhibits the catalytic activity of the CDK4/cyclin D enzymes."]
  [source: PMID:7603984 "p16ink4 specifically binds and inhibits the cyclin-dependent kinases 4 and 6."]
- Hsp90-Cdc37 chaperone stabilizes/matures CDK4 before complex assembly.
  [source: PMID:9150368 "Cdc37 protein specifically interacts with Cdk4 and Cdk6, but not with Cdc2, Cdk2, Cdk3, Cdk5"]
  [source: PMID:27339980 "cryo-electron microscopy structure of the Hsp90-Cdc37-Cdk4 kinase complex."]

## Localization

Cytoplasmic when uncomplexed; cyclin D-CDK4 assembles in the cytoplasm, accumulates at
the nuclear membrane and enters the nucleus at the G1→S transition, colocalizing with RB1.
Also present in nucleoli and heterochromatin lumps.
[source: PMID:18827403 "They accumulated on the cytosolic surfaces of the nuclear pores and then were arrested at the nuclear membrane"]
[source: PMID:18827403 "the complex was released into the nucleus and colocalized with pRb there, which led to pRb phosphorylation and DNA synthesis."]
Core functional location = nucleus/nucleoplasm (site of RB phosphorylation); cytosol =
resting/assembly pool.

## Metazoan-specific G1 CDK

CDK4/CDK6 with cyclin D are the dedicated metazoan G1 CDKs; the repository module
`modules/g1_s_transition.yaml` uses CDK4 (UniProtKB:P11802) as the metazoan exemplar of
the "G1 cyclin-dependent kinase" family node (PANTHER:PTHR24056; PAINT node
PTN000623980). GO-CAM `gocams/61e0e55600000624` models CDK4 with GO:0004693 acting in
GO:0000082 (G1/S transition).

## Curation decisions (summary)

- **Molecular function**: kinase activity terms (GO:0004693, GO:0106310, GO:0004672,
  GO:0016301), ATP binding (GO:0005524) and cyclin binding (GO:0030332) all ACCEPT — core.
- **GO:0016538** cyclin-dependent protein serine/threonine kinase *regulator* activity
  (TAS, Reactome): this MF describes the cyclin/regulatory subunit, not the catalytic
  kinase. CDK4 is the catalyst → MODIFY to GO:0004693.
- **Complexes/locations**: GO:0000307 (CDK holoenzyme), GO:0097128/9/30 (cyclin
  D1/2/3-CDK4 complexes), nucleus (GO:0005634), nucleoplasm (GO:0005654), cytoplasm
  (GO:0005737), cytosol (GO:0005829) ACCEPT. Nuclear membrane (GO:0031965), nucleolus
  (GO:0005730), chromatin (GO:0000785) KEEP_AS_NON_CORE (real but transient/minor pools).
- **Over-propagated ortholog IEA CC** (GO_REF:0000107): transcription regulator complex
  (GO:0005667) and bicellular tight junction (GO:0005923) → MARK_AS_OVER_ANNOTATED
  (CDK4 phosphorylates transcription factors but is not a structural subunit of these
  complexes; tight-junction localization is a spurious ortholog transfer).
- **G1/S** (GO:0000082) ACCEPT — core BP. **G2/M** (GO:0000086, IBA) KEEP_AS_NON_CORE —
  reflects the pan-CDK ancestral node (PTN000623979); CDK4 itself is a G1 kinase.
- **GO:0010971** positive regulation of G2/M (IDA, INSM1 paper): the flow-cytometry
  readout of cells reaching G2/M after cyclin D1-CDK4 released a G1/S block; CDK4's direct
  role is at G1/S → MARK_AS_OVER_ANNOTATED.
- **Generic/indirect BP**: signal transduction (GO:0007165), regulation of gene
  expression (GO:0010468), regulation of cell cycle (GO:0051726), positive regulation of
  cell population proliferation (GO:0008284), positive regulation of fibroblast
  proliferation (GO:0048146) → KEEP_AS_NON_CORE (downstream/general). Regulation of
  transcription initiation by Pol II (GO:0060260, Reactome generic pathway) and response
  to xenobiotic stimulus (GO:0009410, IEP: cdk4 mRNA merely falls after sulindac) →
  MARK_AS_OVER_ANNOTATED.
- **Superseded by the 2027-01-01 assessment.** **GO:0005515 protein binding (167 IPI rows)**: per repository policy, bare protein
  binding is uninformative. D-cyclin partners (CCND1/P24385, CCND2/P30279, CCND3/P30281)
  → MODIFY to cyclin binding (GO:0030332), the evidence-backed informative MF. All other
  partners (INK4/CIP-KIP inhibitors, HSP90AB1, CDC37, RBL1/2, MYC, CEBPA, APOBEC3B,
  FNIP1/2, FBXW7, RNF26, UCHL1, PSMD10, ZNF655, HOOK1, IKZF3, INCA1, OGDHL, CDK7, and the
  Legionella effector lpg1972) → REMOVE (real interactions, but the bare term carries no
  functional information and no specific MF is invented from interaction data alone). The
  underlying interactions are documented in UniProt SUBUNIT/INTERACTION and remain valid.

## Disease
Familial/cutaneous melanoma (CMM3; e.g. R24C variant abrogating p16 binding) and
autosomal-recessive primary microcephaly 31 (MCPH31). CDK4/6 inhibitors (palbociclib,
ribociclib, abemaciclib) are established in HR+/HER2- breast cancer.

## 2027-01-01 ClinGen Mendelian reassessment

### Melanoma and loss of inhibition

The ClinGen inventory lists autosomal dominant cutaneous melanoma susceptibility
as definitive for CDK4. The somatic Arg24Cys study (PMID:7652577, abstract)
found loss of p16 binding while p21 and p27 binding persisted. In a separate
survey of 48 French families (PMID:9425228, abstract), the germline CDK4
variant was Arg24His. The earlier familial report (PMID:8528263) is indexed
here with title information only. The recessive microcephaly entry in UniProt
P11802 is separate from this ClinGen association.

### Cell-cycle specificity

PMID:24876129 reports early G1 RB monophosphorylation with selective E2F
binding in synchronized cells. PMID:36207346 uses live-cell sensors and
inhibitor timing to argue that CDK4/6 initiates RB inactivation before high
CDK2 activity stabilizes commitment. Both support an early G1 contribution.
Neither isolates CDK4 from CDK6 in every assay. The description therefore
does not equate one phosphorylation event with complete release of E2F.

GO-CAM 61e0e55600000624 assigns GO:0004693 to P11802. Reactome R-HSA-3215385
also assigns WDR77 phosphorylation to CDK4 and describes cyclin D1 as the
regulator. This supports correcting the regulator-activity projection.
The two substrate-specific events R-HSA-9008412 and R-HSA-9929482 concern
RUNX2 and SPOP respectively.

The G2/M IBA at PTN000623979 spans duplications between the ancestral
CDK and the human D-cyclin kinase. The resolved yeast seeds cluster at
PTN000624033. Catalytic conservation alone does not establish retention of
mitotic control. PMID:19124461 describes disruption of cyclin D1 binding
and release of a cell-cycle block. Progression to G2/M after rescue is
insufficient to locate the direct action of CDK4 there.

### Localization and source access

QuickGO for mouse P30285 links GO:0005923 to IDA PMID:21411630. Figure 1B
shows Cdk4 at intestinal crypt tight junctions, supporting a context-specific
ortholog projection. GO:0005667 traces to IDA PMID:10082561. The cached
abstract discusses CDK2 in an E2F complex and does not settle Cdk4 membership.
A request for the primary complex data remains open. Cytosol presence makes
the two located_in cytoplasm rows redundant. The is_active_in cytoplasm
inference makes a separate activity claim and is retained outside the core.

### Partner-specific evidence

This supersedes the earlier blanket removal of non-cyclin binding records.
Of 167 generic IPI contexts, 44 support cyclin binding, 96 support non-core
association and 27 remain unresolved. The [IntAct evidence table and method](CDK4-bioinformatics/RESULTS.md)
cover 126 contexts. Missing matches were checked against the available
literature. PMID:17517622 Fig. 2e includes CDK4 as a p16 control. PMID:38890443
Fig. 2m reports RNF26 co-immunoprecipitation. PMID:27339980 resolves CDK4
as a CDC37–HSP90 client by cryo-EM. For PMID:23543736 the abstract establishes
UCH-L1 binding but does not resolve each other partner attributed to the study.

Inherited quotations are preserved. The repeated PMID:11896535 passage concerns
D2 and D3. For D1, PMID:19237565 provides independent structural evidence.
Where the specific survey result is unavailable, evidence from another paper
does not settle the original interaction.

### PR 11688 follow-up

The final binding tally supersedes the initial breakdown above. Eight CDC37
and five HSP90AB1 interactions have specific client-side terms. The two
unverified screen pairs remain undecided. PMID:27339980 describes how CDC37
stabilizes the open kinase and HSP90 clamps an unfolded strand. The final
167 generic contexts comprise 57 refinements, 83 non-core associations and
27 unresolved assays with requests for the original pair data.

The UniProt P11802 subcellular location note names nucleoli and heterochromatin.
Indexed primary text for PMID:18827403, Fig. 4e, describes chromatin localization
after nuclear entry. The abstract by itself establishes neither specific site.
Requests remain open for inspection of the microscopy panels. The HPA and
Reactome cytosol records describe a non-core pool before nuclear import.
The CDK6 snippet from PMID:8114739 is retained as paralog context. CDK4 kinase
activity is supported by the CDK4 complexes in PMID:11896535.

## 2027-01-02 — FNIP evidence update

The full text of [PMID:27353360](https://pmc.ncbi.nlm.nih.gov/articles/PMC4931344/)
identifies CDK4 in immunoprecipitates of endogenous FNIP1 (Q8TF40) and FNIP2
(Q9P278) from HEK293 cells (Fig. 2a). The authors repeated the experiment
with tagged FNIPs (Supplementary Fig. 2a). CDK4 is a client of Hsp90 in
these complexes. The experiments do not distinguish direct FNIP binding
from an association mediated by Hsp90.

This resolves two figure requests and supersedes the earlier tally.
The 167 generic binding contexts now comprise 57 refinements, 85 non-core
associations and 25 unresolved interactions.
