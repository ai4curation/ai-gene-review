# CYP83A1 (REF2) - Arabidopsis thaliana - review notes

UniProt: P48421 · At4g13770 · EC 1.14.14.43 · Taxon 3702
Context: second step of aliphatic GSL core structure (module annoton cyp83a1_activity).
No falcon deep-research file was present at review time.

## Core function
- Oxidizes aliphatic methylthioalkanaldoximes; product conjugated to glutathione
  (S-alkylthiohydroximate-GSH), EC 1.14.14.43 / RHEA:51992.
  [source: PMID:12970475 "we show that aliphatic oximes derived from chain-elongated homologs of methionine are efficiently metabolized by CYP83A1, whereas CYP83B1 metabolizes these substrates with very low efficiency."]
  [source: PMID:12970475 "The product is most likely the S -alkylthiohydroximate designated S -(4-methylthiobutylhydroximoyl)-glutathione"]
  Km for aliphatic oximes 20-150 uM [PMID:12970475].
- Also metabolizes aromatic oximes with lower affinity; indole-3-acetaldoxime is the
  physiological substrate of CYP83B1, not CYP83A1.
  [source: PMID:11553739 "Instead, CYP83A1 catalyzes the initial conversion of aldoximes to thiohydroximates in the synthesis of glucosinolates not derived from tryptophan."]
- Genetics: ref2 reduces all aliphatic GSLs, increases indole GSLs.
  [source: PMID:12509530 "These results show that CYP83A1 is involved in the biosynthesis of both short-chain and long-chain aliphatic glucosinolates"]

## Pleiotropic phenotype (not core)
- ref2 phenylpropanoid defects (sinapoylmalate, sinapoylcholine, syringyl lignin) are
  attributed to aldoxime inhibition of O-methyltransferases (COMT).
  [source: PMID:12509530 "the phenylpropanoid phenotypes of the mutant may be attributable to the inhibition of O -methyltransferase activities by one or more aldoximes accumulated in the mutant"]
  No phenylpropanoid GO terms proposed.

## GO term gap
- No GO MF for EC 1.14.14.43 (checked go.db: only obsolete aldoxime process terms). Proposed NTR
  "(methylsulfanyl)alkanaldoxime N-monooxygenase activity" under GO:0016712 (same branch as the
  CYP79F term GO:0120526). core_functions uses proposed_molecular_function.

## Decisions
- GO:0016709 IDA (PMID:12970475) -> MODIFY to NTR + GO:0016712
- GO:0019761 IDA (PMID:11553739) -> ACCEPT (core BP)
- GO:0005789 ER membrane IEA -> ACCEPT (activity assayed in microsomes with ATR1)
- GO:0016491 IBA, monooxygenase, 0016705, heme, iron IEA -> KEEP_AS_NON_CORE
- cytosol HDA (PMID:28887381) -> MARK_AS_OVER_ANNOTATED; response to insect IEP -> KEEP_AS_NON_CORE


## Module-member evidence audit — 2026-10-25

Reviewed every original row (10) and core function using review/annotation-reviewer instructions, current cached primary publications and the existing research. Preserved all source annotation fields and all pre-existing proposed rows. Reused the existing genuine Falcon provider report and its artifacts. These plant targets do not require bacterial FEBA retrieval.

PMID12970475 directly compares recombinant CYP83A1 and B1: aliphatic oximes favor A1; aromatic oximes are also accepted less efficiently. Reactive oxime activation precedes thiol capture, not production of the free downstream thiohydroximate in a single isolated step. The authored core uses the specifically defined proposed MF; general oxidation rows now share that replacement. Cytosolic-fraction HDA does not prove contamination and remains unresolved.

Broad and substrate-specific terms were assessed consistently across evidence codes. No NEW rows were added. Previously proposed rows were evaluated for direct participation rather than filled from pathway adjacency. Experimental cohort calls whose protein-level data were not verified were left UNDECIDED; full-text availability alone was not treated as proof of a target-specific assay. Original sources and provider reports were not hand-edited.


## 2026-10-26 — PR #5550 source-level correction

Revisited review findings 1–3 against the actual publication cache and the primary sources. Removed generic source-unresolved boilerplate where the assay design is adjudicable. Restored relevant verbatim biochemical and localization evidence; did not restore label-only CHAIN features, unrelated introductory statements, or quotations that no longer support the revised claim. Existing source annotation fields were preserved.

Read PMID:28887381 full text, especially "Identification of True Membrane-associated Proteins" and Fig. 7: washed microsomes and sucrose gradients distinguish membrane association but do not separate organelles; named compartments are imported from SUBAcon/GFP knowledge. The paper states "no organelle fell in a single cluster". Mark the specific compartment claim as over-annotated while preserving proteomic detection. This applies projects/ORGANELLES.md at the actual resolution of the assay.
