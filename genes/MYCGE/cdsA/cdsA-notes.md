# cdsA (MG437, Q49433) notes — Mycoplasma genitalium G37

Part of the M. genitalium whole-cell-model (Karr et al. 2012, PMID:22817898) essentiality
mismatch pilot, batch 2. Reviewed together with pgsA (MG114, P47360), the next step in the
pathway. cdsA and pgsA are the first two committed steps from phosphatidate toward
phosphatidylglycerol (PG) and cardiolipin (CL), the acidic phospholipids mycoplasmas make
de novo.

Model class for this batch: Karr 2012 predicts disruption lethal/near-lethal, yet Glass et al.
2006 (PMID:16407165) isolated transposon disruption mutants (UniProt DISRUPTION PHENOTYPE:
"Not essential, it can be deleted"). Per-gene model output (from the authors' repository
CovertLab/WholeCell, commit 6cdee6b355aa0f5ff2953b1ab356eea049108e07,
data/deletionStrainSimulations.json / data/allDeletionSimulations.json, as stated in the batch
brief): cdsA reactions CdsA1-7; all 6 simulated strains growth 0, no division.

## Identity and sequence

- 397 aa, PE 3 (inferred from homology). Multi-pass membrane protein: UniProt lists 10
  predicted TM helices (ECO:0000255). Pfam PF01148 (CTP_transf_1), PROSITE PS01315 (CDS),
  InterPro IPR000374 (phosphatidate cytidylyltransferase) + IPR016720 (eukaryotic-type PC
  transferase). PANTHER PTHR13773.
- Belongs to the CDS family (UniProt SIMILARITY). EC 2.7.7.41, assigned by similarity to
  E. coli CdsA (P0ABG1).
- Reaction (UniProt CATALYTIC ACTIVITY): a 1,2-diacyl-sn-glycero-3-phosphate (phosphatidate)
  + CTP + H+ = a CDP-1,2-diacyl-sn-glycerol (CDP-DAG) + diphosphate; Rhea:16229, EC 2.7.7.41.
  UniPathway UPA00557 UER00614 (CDP-diacylglycerol biosynthesis, step 3/3).

## Literature search (manual; no deep-research provider available)

Date: 2026-12-06. PubMed MCP queries and outcome:

| Query | Hits | Relevant |
|---|---|---|
| `CDP-diacylglycerol synthase Mycoplasma` | 3 | none on CdsA itself (two on M. fermentans cholinephosphotransferase mf1, one Giardia) |
| `Mycoplasma phospholipid synthesis exogenous serum lipids` | 8 | PMID:2981796, 1594658, 22848839, 7388026, 6277632, 6289408 (all on mycoplasma membrane lipid uptake/de novo synthesis) |
| `Mycoplasma genitalium lipid` | 44 | PMID:21835921 (MG517 glycolipid synthase), 32492511 (MG517), 40184362 (FtsZ cholesterol), 9439886 (comparative metabolism) |
| `essential metabolism minimal cell JCVI-syn3A` | 11 | PMID:30657448 (Breuer 2019, syn3A metabolic model — lipid pathway) |
| `Mycoplasma pneumoniae essential genes transposon Lluch-Senar` | 3 | PMID:25609650 (Lluch-Senar 2015 M. pneumoniae essentiality) |

No paper assays M. genitalium CdsA (MG437) itself (enzyme assay, structure, localisation).
The only experiment on this gene is the transposon disruption (Glass 2006, abstract only in
cache). Function rests on the CDS-family signature and similarity to E. coli CdsA.

## Can M. genitalium obtain CDP-DAG, PG or CL from the medium? Is there a genomic bypass?

Two biological questions from the batch brief.

1. **Medium supply.** Mycoplasmas cannot synthesise fatty acids and import them, and they
   take up intact exogenous phospholipids (phosphatidylcholine, sphingomyelin) and cholesterol
   from serum [PMID:7388026 "Growing cells of five Mycoplasma species took up significant
   quantities of phosphatidylcholine and sphingomyelin as well as free and esterified
   cholesterol"; PMID:22848839]. BUT the acidic phospholipids phosphatidylglycerol (PG) and
   cardiolipin (CL) are the end-products mycoplasmas synthesise de novo, not taken from serum
   [PMID:22848839 "the acidic phospholipids PG and CL are the major phospholipids synthesized
   de novo by Mycoplasma species ... whereas SPM is incorporated unchanged from the growth
   medium and PC is incorporated from the growth medium"; PMID:1594658 "Approximately one third
   of M. orale phospholipids was phosphatidylglycerol, which was synthesized by the organism as
   was demonstrated by 32P-labeling experiment"]. Serum provides little PG/CL. So the
   downstream products of the CdsA->PgsA->PgpA->ClsA route are not meaningfully supplied by the
   medium; CDP-DAG, the CdsA product, is a transient intracellular intermediate not present in
   serum at all. Medium supply does not bypass CdsA.
2. **Genomic bypass.** UniProt REST search of the M. genitalium proteome (organism 243273,
   2026-12-06) for Pfam PF01148 / cytidylyltransferase returns Q49433 (cdsA) as the sole hit;
   no paralogue. The only other lipid-headgroup enzymes are pgsA (P47360, PGP synthase),
   plsX/plsY/plsC (acyl transfer to glycerol-3-phosphate, upstream of phosphatidate), and the
   glycolipid synthase MG517 (Q9ZB73), which glycosylates diacylglycerol — a different branch
   that does not make or use CDP-DAG. There is no second CDP-DAG synthase. CdsA is the only
   gateway from phosphatidate to the activated CDP-DAG that every phospholipid headgroup
   (PG, CL) is built on.

So neither the medium nor a paralogue supplies CdsA's product. Biochemically the model's
prediction that loss of CdsA blocks PG/CL synthesis is reasonable.

## Essentiality mismatch (explanations a-e from the brief)

cdsA itself has no measured disruption-strain doubling time (MG_437 is absent from the Karr lab
singleGeneDeletions.xls). But the key observation comes from its downstream partner: the pgsA
(MG_114) disruptant grows at essentially the wild-type rate (9.46 h vs 9.03 h, normalized 1.05;
CovertLab/WholeCell commit 6cdee6b355aa0f5ff2953b1ab356eea049108e07, data/singleGeneDeletions.xls).
CDP-DAG, the CdsA product, has only one fate in M. genitalium — the PgsA->PgpA->ClsA route to
PG/CL (the glycolipid synthase MG517 uses diacylglycerol, not CDP-DAG). If losing PgsA is
tolerated with near-WT growth, then losing CdsA, which feeds the same branch, should be equally
tolerable. So the explanations are read through pgsA:

- (a) **Insertion not inactivating / time-delayed lethality.** The near-WT growth measured for
  the downstream pgsA disruptant argues against time-delayed lethality for this branch. A
  non-null cdsA insertion cannot be excluded without the Glass insertion-site table (PMC1324956;
  could not be retrieved here), but the pathway-level evidence favours genuine dispensability.
- (b) **Another gene / medium.** No CdsA paralogue and CDP-DAG is not in serum, so the tolerance
  is not a bypass of the reaction but doing without de novo PG/CL — building the membrane from
  serum-derived PC/SPM/cholesterol plus MG517 glycolipids. The pgsA near-WT growth supports this
  for M. genitalium in SP-4.
- (c) **Model function assignment wrong/over-specific.** No. The model reaction DASYN/CdsA
  ("produces the lipid intermediate CDP-diacylglycerol", PMID:30657448 for the syn3A ortholog)
  matches the reviewed EC 2.7.7.41 annotation exactly.
- (d) **Function real but model hard-codes a requirement the cell lacks.** Best-supported, by
  extension from pgsA: the model imposes a fixed de novo PG/CL biomass requirement the real cell
  in serum-rich medium does not need.
- (e) **Later screens disagree.** Breuer 2019 (syn3A, M. mycoides) finds the PG/CL pathway
  essential/quasi-essential, the opposite of the pgsA near-WT growth in M. genitalium — pointing
  to organism/medium-specific tolerance rather than universal essentiality.

**Best-supported reading:** by extension from the measured near-WT growth of the downstream pgsA
disruptant, the cdsA mismatch is probably genuine (explanation d via mechanism b) rather than a
Glass false negative — the de novo anionic-phospholipid branch is dispensable in M. genitalium
in serum-rich medium. cdsA was not measured directly, and a non-null insertion cannot be formally
excluded, so this is an inference from the pathway, weaker than the direct pgsA datum. Bears only
on necessity/essentiality, not on CdsA's molecular function, which is annotated from family
membership.

## Model vs annotation (agreement)

The whole-cell model (Karr 2012) and the syn3A model (Breuer 2019) both assign CdsA the
CDP-DAG-synthase reaction (phosphatidate + CTP -> CDP-DAG), identical to the UniProt/GOA
annotation. No substrate or naming disagreement.

## Annotation decisions (summary)

- GO:0004605 phosphatidate cytidylyltransferase activity (IEA GO_REF:0000120; ISS from E. coli
  CdsA P0ABG1): ACCEPT, core MF. CDS-family signature (Pfam PF01148, PROSITE PS01315) present.
- GO:0016024 CDP-diacylglycerol biosynthetic process (IEA UniPathway): ACCEPT, core BP.
- GO:0005886 plasma membrane (IEA SubCell): ACCEPT. Multi-pass membrane protein; in a mycoplasma
  the plasma membrane is the only membrane and the informative localisation.
- GO:0016020 membrane (IEA InterPro): TOO_GENERAL (plasma membrane asserted elsewhere).
- GO:0016772 transferase activity, transferring phosphorus-containing groups (IEA InterPro):
  TOO_GENERAL (specific GO:0004605 asserted elsewhere).
- No NEW rows: nothing experimental on this gene beyond the disruption phenotype; the model
  output is a computational hypothesis and cannot ground a GO annotation.
