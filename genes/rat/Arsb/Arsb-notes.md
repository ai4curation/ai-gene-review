# Rat Arsb (P50430) — review notes

## Scope

This review is prompted by geneontology/go-annotation#6467, where Val
questioned the RGD-authored autophagy annotation on rat Arsb sourced from
PMID:8037 (a 1976 Biochem J paper by Sanghavi & Koenig, "Autophagy-related
changes of arylsulphatases A and B in rat liver lysosomes").

The concern raised in the issue: the abstract describes autophagy-related
**changes to arylsulphatases A and B** (they are targets/substrates of
autophagic processing), not a role for the enzymes **in** autophagy.

## Gene identity

- UniProt: [P50430](https://www.uniprot.org/uniprotkb/P50430/entry) (ARSB_RAT)
- Rat Arsb, ~80/85% nt/aa identity to human ARSB (PMID:8575749)
- Rat chromosome 2; MPR rat colony carries a homozygous 507insC frameshift
  that causes an MPS VI phenotype (PMID:8575749)
- EC 3.1.6.12 — N-acetylgalactosamine-4-sulfatase (arylsulfatase B)
- Ortholog of well-characterised human ARSB (P15848); see
  [genes/human/ARSB/ARSB-ai-review.yaml](../../human/ARSB/ARSB-ai-review.yaml)
  for a full annotation review of the human ortholog.

## Function

Rat Arsb is the mammalian ortholog of human ARSB — a lysosomal sulfohydrolase
that removes 4-sulfate groups from N-acetylgalactosamine-4-sulfate residues in
dermatan sulfate and chondroitin-4-sulfate glycosaminoglycan chains. Requires
Ca(2+) cofactor and a post-translationally generated formylglycine (from Cys)
for activity. Loss of function causes lysosomal accumulation of GAGs (MPS VI).

Beyond the classical lysosomal role, rat Arsb has been detected at the plasma
membrane of hepatocytes, sinusoidal endothelial cells, and Kupffer cells,
colocalising with heparan sulfate proteoglycan
[source: PMID:19536613 "we show that mammalian ARSA and ARSB exist on the cell surface of sinusoidal endothelial cells, hepatocytes, and sinusoidal macrophages (Kupffer cells), as well as in the lysosome"].

Rat Arsb (via astrocytes) modulates neurite outgrowth by controlling
chondroitin-4-sulfate and neurocan levels
[source: PMID:24311516 "ARSB modulates sulfated GAG and neurocan levels in astrocytes and astrocyte-mediated neurite outgrowth in cocultured neurons"].

## The PMID:8037 autophagy annotation (issue #6467)

Sanghavi & Koenig (1976) measured total arylsulphatase activity and the
relative activities of the A and B forms in liver of control rats and rats
subjected to treatments that provoke hepatic autophagocytosis (starvation,
sham/subtotal hepatectomy, glucagon + starvation). Key finding
[source: PMID:8037 "the A form is more rapidly converted into the B form during autophagy, owing to the digestive activity of the other lysosomal hydrolases present in autophagic vacuoles"] (abstract).

- The paper describes arylsulphatases A and B as **cargo/substrates** whose
  processing state (A→B conversion) shifts during enhanced autophagocytosis
  in liver lysosomes.
- It does **not** provide evidence that Arsb itself has a functional role in
  the autophagy process (e.g. autophagosome formation, cargo selection,
  membrane dynamics, lysosome fusion, or bulk autophagic flux).
- Val's concern in geneontology/go-annotation#6467 is well-founded from the
  abstract; the observation is autophagy-associated, not autophagy-effector.

Recommended action in the review: `MARK_AS_OVER_ANNOTATED` (rather than
`REMOVE`) because:
1. Only the abstract is available — the full text may contain further data.
2. The GO curator community is actively adjudicating this via issue #6467.
3. `MARK_AS_OVER_ANNOTATED` correctly signals that the propagation to the
   human ortholog (already flagged for `REMOVE` in the human ARSB review) is
   unlikely to be biologically meaningful, without overruling the original
   experimental annotator's full-text access.

## Other IDA annotations (rat-specific rationale)

- **GO:0007584 response to nutrient (PMID:2290353)** — Ferland et al. 1990
  measured Arsb activity in aged rats under dietary restriction. Finding:
  Arsb activity increases with age; dietary restriction elevates Arsb (and
  β-galactosidase, cathepsin D) activity in Kupffer/endothelial cells
  [source: PMID:2290353 "Rats exposed to dietary restriction (R) showed higher activities of beta-galactosidase, arylsulfatase B and cathepsin D"]. This
  is an expression/activity change in response to dietary state, not
  evidence that Arsb is a component of a nutrient-response pathway.
  → `MARK_AS_OVER_ANNOTATED`.

- **GO:0009268 response to pH (PMID:6137211)** — O'Fagain et al. 1983 is a
  biophysical characterisation of rat liver arylsulphatase kinetics vs pH
  [source: PMID:6137211 "The effect of pH on the kinetics of rat liver arylsulphatases A and B is very similar and shows that two groups with pK values of 4.4-4.5 and 5.7-5.8 are important for enzyme activity"]. This
  measures enzyme pH dependence (a property of the catalytic mechanism),
  not a biological "response to pH" process.
  → `REMOVE` (the annotation misinterprets an enzyme kinetics measurement
  as a biological process).

- **GO:0043627 response to estrogen (PMID:15040)** — Zachariah & Moudgal
  1977 show cervical Arsb activity is induced by estradiol in ovariectomised
  rats [source: PMID:15040 "A single subcutaneous injection of 0-02 microng oestradiol-17beta/rat increased the especific activity of arylsulphatase A and B ... Cycloheximide prevented the rise in arylsulphatase B activity occurring after oestrogen injection, suggesting a regulation of cervical arylsulphatase B at the level of protein biosynthesis"]. This is
  cervical-tissue-specific hormonal upregulation of enzyme expression, not
  a broadly applicable core function of Arsb.
  → `KEEP_AS_NON_CORE`.

- **GO:0051597 response to methylmercury (PMID:1682910)** — Vinay & Sood
  1991 report that methylmercury inhibits CNS arylsulfatase activity, and
  that thiol antagonists (NAHT, GSH) fail to restore it [source: PMID:1682910 "a dose and duration dependent inhibition of the enzymes ... none of the antagonists restored the enzymes significantly"]. The annotation captures
  that Arsb is **inhibited by** methylmercury (a chemical toxicology
  observation), not that Arsb is part of a "response to methylmercury"
  biological process.
  → `REMOVE`.

- **GO:0009986 cell surface (PMID:19536613, IDA)** — Solid experimental
  support for cell-surface localisation on liver sinusoidal endothelial
  cells, hepatocytes, and Kupffer cells. → `KEEP_AS_NON_CORE` (non-core
  because lysosome is the primary functional compartment, but this is a
  genuine and reproducible extra-lysosomal localisation).

- **GO:0008484 sulfuric ester hydrolase activity (PMID:2884099, IDA)** —
  Thompson & Daniel 1987 showed rat Arsb hydrolyses ascorbic acid-2-sulfate
  (in addition to the classical aryl sulfate substrates)
  [source: PMID:2884099 "arylsulfatase B hydrolyzed ascorbic acid-2-sulfate at 0.6% the p-nitrocatechol sulfate rate"]. Supports the sulfatase MF.
  → `ACCEPT`.

- **GO:0010976 positive regulation of neuron projection development (IMP,
  PMID:24311516)** — Zhang et al. 2014 showed Arsb silencing in astrocytes
  reduces neurite outgrowth in cocultured neurons, and rArsb supplementation
  rescues ethanol-induced defects [source: PMID:24311516 "ARSB silencing increased the levels of sulfated GAGs, C4S, and neurocan in astrocytes and inhibited neurite outgrowth in cocultured neurons"]. → `KEEP_AS_NON_CORE`
  (a bona fide, mechanistically supported non-core role in the CNS).

- **GO:0004065 arylsulfatase activity (PMID:8575749, TAS)** — Kunieda et
  al. 1995 cloned rat Arsb cDNA and identified the causative MPS VI
  mutation, confirming its arylsulfatase identity [source: PMID:8575749 "MPS type VI, the lysosomal storage disorder caused by the deficiency of arylsulfatase B (ARSB) activity, occurs in humans, cats, and rats"].
  → `ACCEPT`.

## Approach to the ISO/IEA propagated annotations

Many rat annotations are ISO from human/mouse via GO_REF:0000121 (RGD ISO
annotations to rat from other mammalian species). Where the human ortholog
has well-supported experimental evidence for the same term (e.g. dermatan
sulfate proteoglycan catabolic process, chondroitin sulfate proteoglycan
catabolic process, N-acetylgalactosamine-4-sulfatase activity, lysosome,
regulation of epithelial cell migration), the ISO annotation is
`ACCEPT`ed. Where the human annotation is over-annotated or ISO-back-and-
forth to weak evidence, we track the human review's disposition.

## Re-review 2026-10-10

GOA changes: none needing review (no PENDING or retired rows); 33 rows, including 2 reviewer-proposed NEW rows. There is no deep-research file, so the re-audit used this notes file, the refreshed UniProt entry (P50430) and the cached publications.

- GO:0043890 N-acetylgalactosamine-6-sulfatase activity (ISO from mouse Arsb): REMOVE kept, now verified at source. QuickGO traces the mouse donor to an MGI IMP from PMID:24240681. That paper's full text (now cached) concerns only the 4-sulfatase [source: PMID:24240681 "Arylsulfatase B (N-acetylgalactosamine-4-sulfatase; ARSB) removes 4-sulfate groups from chondroitin-4-sulfate (C4S) and dermatan sulfate and is required for their degradation."] and contains no 6-sulfatase assay. The failure mode was changed to SOURCE_MISCITATION, and an unverified Reactome "minor 6-sulfatase activity" claim was dropped.
- NEW GO:0043202 lysosomal lumen: deleted. It is a part_of descendant of lysosome (GO:0005764), which the gene already carries, and is now recorded as a suggested question instead. The core-function location is now lysosome.
- NEW GO:0006027 glycosaminoglycan catabolic process: kept. Its summary wrongly called it the parent of the chondroitin/dermatan sulfate proteoglycan catabolic terms; QuickGO ancestry shows that it is not. The rationale now records the participation test (Arsb catalyzes the GalNAc-4-desulfation step) and the comparator check (GUSB, IDUA, IDS, SGSH carry the term). Support is now catalytic evidence rather than MPS VI necessity.
- Added positive `supported_by` to 14 rows that had none (ISO/ISS/IEA lysosome, cell surface, 4-sulfatase, proteoglycan catabolism, epithelial migration, anterior head development, arylsulfatase activity), using UniProt CC lines and PMID:19536613, PMID:8037 and PMID:24240681. Mouse donor sources traced via QuickGO: arylsulfatase activity IDA PMID:7470017; anterior head development IMP PMID:26234751; dermatan sulfate proteoglycan catabolism IMP PMID:24240681.
- Other actions unchanged. The REMOVE calls on response to pH (PMID:6137211) and response to methylmercury (PMID:1682910) rest on the cited abstracts, which describe enzyme kinetics and inhibition rather than a response process. Status set to COMPLETE.

Open question: should GOA/MGI correct the mouse Arsb GO:0043890 IMP (PMID:24240681) to GO:0003943?

Review follow-up 2026-10-17 (PR #4617 reviewer findings): The GO:0008484 IBA and IEA rows changed from ACCEPT to MODIFY, replaced by GO:0003943. The PMID:2884099 IDA row stays ACCEPT on purpose, because that assay used ascorbic acid-2-sulfate rather than a GalNAc-4-sulfate, so validation's mixed-action warning for GO:0008484 is deliberate. The five supporting_text quotes that cited the UniProt RecName label were replaced with the verbatim FUNCTION sentence [source: file:rat/Arsb/Arsb-uniprot.txt "Removes sulfate groups from chondroitin-4-sulfate (C4S) and regulates its degradation (PubMed:24311516)."]. core_functions was checked for the ancestor/descendant pattern seen in Amacr. GO:0006027 is not an ancestor of GO:0030209 or GO:0030207 in QuickGO (both sit under proteoglycan catabolic process GO:0030167), so all three stay. CC convention for this batch: a location row is ACCEPTed only when that location is part of a core_functions entry (Pnlip extracellular region for luminal digestion, Arsb lysosome for GAG degradation); otherwise location rows are KEEP_AS_NON_CORE. Batch policy for broad parents (applied to all eight genes in PR #4617): an uninformative broad parent of a specific activity or process the gene already carries is MODIFIED to that specific term; experimental rows stay at the curator's breadth unless the cited assay itself identifies the specific substrate.
