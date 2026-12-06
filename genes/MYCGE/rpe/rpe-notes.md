# rpe (MG112, P47358) notes — Mycoplasma genitalium G37

Part of the M. genitalium whole-cell-model (Karr et al. 2012, PMID:22817898) mismatch
pilot, batch 2: model predicts disruption lethal, Glass et al. 2006 (PMID:16407165)
isolated transposon mutants. Reviewed with tkt (MG066); the pathway, bypass and
essentiality analysis is shared and detailed in `genes/MYCGE/tkt/tkt-notes.md`. Only the
rpe-specific points are repeated here.

## Literature search (manual; no deep-research provider available)

Same queries and date (2026-12-06) as the tkt notes. The one rpe-specific query,
`ribulose-phosphate 3-epimerase Mycoplasma`, returned only an irrelevant M. mycoides capri
immunoproteomics paper. No paper assays M. genitalium Rpe (MG112) itself. Function is
inferred from sequence and family (HAMAP MF_02227 RPE, PROSITE PS01085/PS01086,
InterPro IPR026019, PANTHER PTHR11749:SF3) plus the essentiality/growth data below.

## Identity and sequence

- 209 aa, PE 3 (homology). Ribulose-phosphate 3-epimerase family (TIM barrel).
- Catalytic and metal residues of the family (HAMAP MF_02227) are present on the UniProt
  sequence (checked 2026-12-06): Asp35 and Asp170 (the two proton-shuttle active-site
  aspartates), His33 and His64 and Asp170 (divalent metal), Ser8, Gly171/Gly172,
  Gly191/Ser192 (substrate). So a canonical active epimerase, not a degenerate paralog.
  It is the only ribulose-phosphate 3-epimerase in the M. genitalium reviewed proteome.

## Pathway context, bypass, essentiality

See the tkt notes. In brief: M. genitalium has only the non-oxidative PPP branch
(tkt MG066, rpe MG112, rpiB MG396) feeding prs MG058 -> PRPP; no oxidative branch, no
transaldolase. Rpe interconverts ribulose 5-phosphate and xylulose 5-phosphate, feeding
the transketolase steps. A de novo R5P route exists only through this branch.

Bypass to R5P/PRPP not using Rpe: nucleoside phosphorylases (deoD MG049, deoA MG051)
release (deoxy)ribose 1-phosphate from medium nucleosides; the candidate phosphopentomutase
manB/cpsG MG053 (PMM/PGM family, analogous to syn3A deoB/0733 [PMID:30657448 "A strong
candidate for phosphopentomutase activity is the putative phosphoglucomutase (PGMT) gene
deoB/0733."]) could make R5P; prs then makes PRPP. The syn3A model shows all PPP genes are
only quasi-essential in vivo, Rpe included [PMID:30657448 "While all genes from the pentose
phosphate pathway are essential in silico, they are only quasi-essential in vivo—except for
the final gene, prs/0831 (PRPPS)"], and an in silico test makes Tkt, Rpi and Rpe
non-essential once base export is allowed [PMID:30657448 "Setting the base symport reactions
in the model to reversible for testing purposes indeed renders Tkt, Rpi and Rpe
non-essential in silico—but not Prs."].

Essentiality / growth:
- CovertLab/WholeCell repo commit 6cdee6b, `data/singleGeneDeletions.xls`: MG_112 rpe is
  listed with 0 replicates and no measured doubling time — i.e. a disruption strain was
  catalogued (nonessential in Glass 2006) but its growth rate was not measured in the
  Karr panel. So for rpe there is no measured growth defect, only the isolated-mutant fact.
- `data/deletionStrainSimulations.json`: MG_112, 5/5 simulated strains growth ~0,
  "Terminated without division" (lethal in silico).
- M. pneumoniae (Lluch-Senar 2015, PMID:25609650, supplementary Table S2, read 2026-12-06):
  MPN251 (cfxE, probable ribulose-phosphate 3-epimerase) has 140 insertions (threshold 7)
  in the trimmed ORF and is "F" (fitness gene) at both thresholds; Table S11B lists
  MPN251/MG_112 as F in MPN, NE in MG.
- Suthers 2009 iPS189 FBA model (PMID:19214212): MG112 "had to be suppressed in conjunction
  with two single gene deletions (i.e., conditional suppressions) to restore consistency
  with the in vivo data, suggesting possible regulation events" — i.e. the earlier M.
  genitalium FBA model also could not reconcile rpe essentiality with the observed viability.

## Whole-cell model (Karr 2012) — assignment and mismatch

- Model assignment: MG112 catalyses reaction Rpe (ribulose-phosphate 3-epimerase). Agrees
  with the reviewed annotation.
- Mismatch explanation, same reasoning as tkt: (a) cannot check the insertion site; argues
  against outright inactivation given M. pneumoniae has 140 body insertions. (b) a nucleoside
  salvage + phosphopentomutase bypass to R5P can supply PRPP without Rpe (syn3A precedent).
  (c) no — model assignment is correct. (d) real function, not strictly essential: best
  supported; M. pneumoniae and syn3A both treat the gene as fitness/quasi-essential, and the
  model forces lethality by making de novo R5P obligatory. (e) later screens agree it is
  dispensable. Conclusion: (d) with (b) as the likely mechanism, as for tkt.

## Annotation decisions

- GO:0004750 D-ribulose-phosphate 3-epimerase activity (IBA, IEA): ACCEPT. Conserved
  active-site aspartates and metal residues; EC 5.1.3.1 / Rhea 13677 consistent; sole family
  member. Core activity.
- GO:0009052 pentose-phosphate shunt, non-oxidative branch (IBA): ACCEPT. Rpe performs the
  Ru5P<->Xu5P step of exactly this branch; involved_in correct.
- GO:0006098 pentose-phosphate shunt (IEA InterPro): ACCEPT. Parent of GO:0009052; same
  claim as the IBA non-oxidative-branch row, consistent (a positive term entails its
  ancestors).
- GO:0046872 metal ion binding (IBA, IEA): ACCEPT. The family binds a divalent metal cation
  at the active site (His33/His64/Asp170); real cofactor-binding function of this enzyme,
  not uninformative protein binding.
- GO:0016857 racemase and epimerase activity, acting on carbohydrates and derivatives (IEA
  InterPro IPR000056): TOO_GENERAL. True (it is a carbohydrate epimerase) but imprecise on
  its own once GO:0004750 is asserted; this InterPro-family signature does not by itself
  reach the specific reaction, so not MODIFY.
- GO:0005975 carbohydrate metabolic process (IBA, IEA): TOO_GENERAL. The specific
  GO:0009052 non-oxidative-branch term is asserted and accepted; carbohydrate metabolic
  process is an uninformative ancestor on its own. (It is not a cytoplasm-style
  "which compartment" case; it is a general process entailed by the specific one.)
- GO:0019323 pentose catabolic process (IEA UniRule): the epimerase runs in both directions.
  In M. genitalium the biologically relevant direction is biosynthetic (ribulose-5-P towards
  R5P/PRPP for nucleotide synthesis), not catabolism of a pentose for energy — the cell has
  no oxidative branch and imports sugars via PTS for glycolysis. The term is a direction GO
  attaches to rpe orthologs in organisms that catabolise arabinose/xylose via Ru5P. Marking
  it KEEP_AS_NON_CORE: epimerase activity is reversible so the catabolic role is possible if
  the cell ever runs the branch backward on salvaged pentoses, but it is not the core role
  and is not supported by evidence in this organism. (Not REMOVE: the reaction genuinely is
  part of pentose interconversion; not TOO_GENERAL vs the shunt term because pentose
  catabolism is a different process, not an ancestor of GO:0009052 — checked, GO:0009052's
  ancestors are generation of precursor metabolites / carbohydrate-derivative metabolism,
  not GO:0019323.)
- GO:0005829 cytosol (IBA): ACCEPT (prokaryote; soluble TIM-barrel enzyme, no TM/signal).
- No NEW rows; nothing experimental on this gene beyond the isolated disruption mutant.
