# pgsA (MG114, P47360) notes — Mycoplasma genitalium G37

Part of the M. genitalium whole-cell-model (Karr et al. 2012, PMID:22817898) essentiality
mismatch pilot, batch 2. Reviewed together with cdsA (MG437, Q49433), the step before it.
pgsA is the committed first step from CDP-diacylglycerol toward phosphatidylglycerol (PG) and
cardiolipin (CL).

Model class for this batch: Karr 2012 predicts disruption lethal/near-lethal, yet Glass et al.
2006 (PMID:16407165) isolated transposon disruption mutants (predicted essential but disrupted,
Figure 6A). Per-gene model output (from the authors' repository CovertLab/WholeCell, commit
6cdee6b355aa0f5ff2953b1ab356eea049108e07, data/deletionStrainSimulations.json /
data/allDeletionSimulations.json, as stated in the batch brief): pgsA reactions PgsA1-3;
5/5 simulated strains growth 0, no division.

**Measured phenotype (key).** The same repository (CovertLab/WholeCell commit
6cdee6b355aa0f5ff2953b1ab356eea049108e07, data/singleGeneDeletions.xls) holds the Karr lab's
measured doubling times of disruption strains (3 replicates each; wild type 9.03 h, SD 0.89,
9 replicates). pgsA (MG_114) disruptant: 9.46 h, SD 0.60, normalized 1.05 — i.e. essentially
wild-type growth. So the pgsA transposon mutant is not merely recoverable, it grows at the
wild-type rate. (cdsA, MG_437, is not in this file.)

## Identity and sequence

- 236 aa, PE 3 (inferred from homology). Multi-pass membrane protein: 5 predicted TM helices
  (ECO:0000255). Pfam PF01066 (CDP-OH_P_transf), NCBIfam TIGR00560 (pgsA), PIRSF000847
  (Phos_ph_gly_syn), PROSITE PS00379 (CDP_ALCOHOL_P_TRANSF), InterPro IPR004570
  (phosphatidylglycerophosphate synthase) + IPR000462 (CDP-alcohol phosphatidyltransferase).
- Belongs to the CDP-alcohol phosphatidyltransferase class-I family (UniProt SIMILARITY).
  EC 2.7.8.5.
- Reaction (UniProt CATALYTIC ACTIVITY): a CDP-1,2-diacyl-sn-glycerol + sn-glycerol 3-phosphate
  = a 1,2-diacyl-sn-glycero-3-phospho-(1'-sn-glycero-3'-phosphate) + CMP + H+; Rhea:12593,
  EC 2.7.8.5. UniPathway UPA00084 UER00503 (PG biosynthesis from CDP-DAG, step 1/2). The product
  is phosphatidylglycerophosphate (PGP), dephosphorylated by PgpA to PG; CL is then made from PG.

## IBA / phylogeny (pgsA-phylo.yaml, PANTHER 19.0, PTHR14269)

One IBA row: GO:0046474 glycerophospholipid biosynthetic process, IBD node PTN000370359
(speciation at LUCA, 346 leaves/129 species/15 subfamilies). pgsA (PTN002682261, subfamily
PTHR14269:SF62) is 5 steps below the node, inside the clade the 10 seeds span; 4 seeds share
pgsA's branch below the node (PTN008555077). Nearest seed UniProtKB:P9WPG3 (M. tuberculosis),
joining at Terrabacteria, 28% identity. PTHR14269 is a mixed family of CDP-alcohol
phosphatidyltransferases (it contains both PGP synthases, SF62, and CMP-forming cardiolipin
synthases, SF60), so the LUCA-root IBD supports only the general "glycerophospholipid
biosynthetic process", not the specific PGP-synthase process. The tree supports the IBA; the
specific function comes from the pgsA-specific signatures below.

## Literature search (manual; no deep-research provider available)

Date: 2026-12-06. PubMed MCP queries and outcome:

| Query | Hits | Relevant |
|---|---|---|
| `phosphatidylglycerol synthase Mycoplasma` | 1 | none specific to PgsA |
| `Mycoplasma phospholipid synthesis exogenous serum lipids` | 8 | PMID:22848839, 1594658, 6277632, 7388026 (de novo PG/CL vs serum uptake) |
| `Mycoplasma pneumoniae lipid composition membrane phosphatidylglycerol` | 1 | PMID:3087959 (PC uptake/modification) |
| `essential metabolism minimal cell JCVI-syn3A` | 11 | PMID:30657448 (Breuer 2019; pgpA/clsA pathway essentiality) |
| `Defining a minimal cell ... genome-reduced bacterium` | 1 | PMID:25609650 (Lluch-Senar 2015, M. pneumoniae essentiality) |

No paper assays M. genitalium PgsA (MG114) itself. Function rests on the pgsA-specific
family/signature evidence (TIGR00560, PIRSF, PROSITE) and EC 2.7.8.5.

## Can PG be obtained from the medium? Is there a genomic bypass?

- **Medium supply.** PG and CL are the de novo acidic phospholipids of mycoplasmas, not taken
  from serum [PMID:22848839 "the acidic phospholipids PG and CL are the major phospholipids
  synthesized de novo by Mycoplasma species ... whereas SPM is incorporated unchanged from the
  growth medium and PC is incorporated from the growth medium"; PMID:1594658 "Approximately one
  third of M. orale phospholipids was phosphatidylglycerol, which was synthesized by the
  organism as was demonstrated by 32P-labeling experiment"]. So the PgsA product (PGP->PG) is
  not meaningfully supplied by the medium.
- **Genomic bypass.** UniProt REST search of the proteome (organism 243273, 2026-12-06) for
  Pfam PF01066 / CDP-alcohol phosphatidyltransferase returns P47360 (pgsA) as the only hit; no
  paralogue, and the genome has no annotated phosphatidylserine synthase or other CDP-alcohol
  phosphatidyltransferase that could substitute. PgsA is the sole PGP synthase.

Neither the medium nor a paralogue supplies PgsA activity or product.

## Essentiality mismatch (explanations a-e from the brief)

- (a) **Insertion not inactivating / time-delayed lethality.** The measured near-wild-type
  doubling time (normalized 1.05) of a maintained disruption strain argues against time-delayed
  lethality: a gene essential with delayed lethality would show a growth penalty, not wild-type
  growth. A non-null (leaky/3'-end) insertion that preserves enough PgsA activity remains
  possible and can only be excluded with the Glass insertion-site table (PMC1324956; could not
  be retrieved here) or a clean deletion. But the simplest reading of near-WT growth is genuine
  dispensability under SP-4.
- (b) **Another gene / medium.** No CDP-alcohol phosphatidyltransferase paralogue, and PG/CL are
  made de novo, not taken from serum. So the cell cannot replace PgsA activity or import PG. The
  viable route to tolerance is therefore not a bypass of the reaction but doing without
  substantial de novo PG/CL: building the membrane largely from serum-derived phosphatidylcholine,
  sphingomyelin and cholesterol plus the glucosyl-diacylglycerols made by MG517 (Q9ZB73). The
  near-WT growth of the disruptant makes this plausible for M. genitalium in serum-rich medium.
- (c) **Model function assignment wrong/over-specific.** No. The model reaction PGSA/pgsA (PGP
  synthase) matches the reviewed EC 2.7.8.5 annotation.
- (d) **Function real but model hard-codes a requirement the cell lacks.** This is the
  best-supported explanation. The model imposes a fixed biomass requirement for de novo PG/CL;
  the measured near-WT growth of the pgsA disruptant shows the real cell in SP-4 does not need
  the full de novo flux the model demands, most likely because serum lipids and glycolipids
  substitute for the membrane roles of PG/CL (mechanism b).
- (e) **Later screens disagree.** Breuer 2019 (syn3A, M. mycoides) places the PG/CL pathway as
  essential/quasi-essential. That this holds in syn3A but not in M. genitalium (near-WT growth
  here) points to organism- and medium-specific tolerance rather than a universal essentiality.

**Best-supported reading:** the mismatch is genuine (explanation d, via mechanism b). The pgsA
disruptant grows at essentially the wild-type rate, so M. genitalium tolerates loss of the sole
PGP synthase in SP-4 medium — most plausibly because serum-supplied phospholipids/cholesterol
and MG517 glycolipids cover the membrane need that the model fills with de novo PG/CL. A
non-null insertion cannot be formally excluded without the insertion-site data, but near-WT
growth disfavours the time-delayed-lethality reading. Bears on necessity/essentiality, not on
PgsA's molecular function, which is annotated from family membership.

## Model vs annotation (agreement)

Both the whole-cell model (Karr 2012) and the syn3A model (Breuer 2019) assign PgsA the PGP
synthase reaction (CDP-DAG + glycerol-3-phosphate -> PGP + CMP), identical to the UniProt/GOA
annotation. No disagreement.

## Annotation decisions (summary)

- GO:0008444 CDP-diacylglycerol-glycerol-3-phosphate 3-phosphatidyltransferase activity (IEA
  EC/Rhea): ACCEPT, core MF. pgsA-specific signatures (TIGR00560, PIRSF000847, PROSITE PS00379)
  present; sole PGP synthase in the genome.
- GO:0006655 phosphatidylglycerol biosynthetic process (IEA UniPathway): ACCEPT, core BP (the
  most specific BP term; PgsA does the committed step).
- GO:0046474 glycerophospholipid biosynthetic process (IBA): TOO_GENERAL (specific GO:0006655
  asserted elsewhere; the LUCA-root IBD on a mixed family supports only the general term).
- GO:0008654 phospholipid biosynthetic process (IEA InterPro): TOO_GENERAL (ancestor of
  GO:0006655).
- GO:0016780 phosphotransferase activity, for other substituted phosphate groups (IEA ARBA/
  InterPro): TOO_GENERAL (parent of GO:0008444).
- GO:0005886 plasma membrane (IEA SubCell): ACCEPT (prokaryote; multi-pass membrane protein).
- No NEW rows.
