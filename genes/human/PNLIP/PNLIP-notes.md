# PNLIP (human, P16233) review notes

## 2026-11-26 session

### Sources

- `just fetch-gene human PNLIP` (31 GOA rows, UniProt entry version 231).
- Deep research: falcon (the default provider) is not available in this environment (`Provider 'falcon' not
  available. Available: asta, openscientist, claude_code`); the wrapper fell back to asta. The asta output
  (`PNLIP-deep-research-asta.md`) is a corpus retrieval that returned papers about UniProt, nomenclature and
  network pharmacology and nothing on pancreatic lipase, so it was not used for any decision.
- Own literature search (PubMed queries: `PNLIP (variant OR mutation OR deficiency) pancreatic lipase`;
  `congenital pancreatic lipase deficiency[Title]`; `pancreatic triglyceride lipase deficient mice (cholesterol
  absorption OR retinyl ester OR fat absorption)`; `pancreatic lipase colipase (lid OR C-terminal domain OR
  Ser-152) mutagenesis Lowe ME[Author]`; `Pnlip T221M mouse chronic pancreatitis misfolded`). About 50 papers
  cached under `publications/`; most pre-2005 biochemistry papers are abstract-only.
- Structural and variant analysis: `PNLIP-bioinformatics/RESULTS.md`.
- OpenScientist hypothesis job launched for the unexplained C198Y result
  (`PNLIP-hypotheses/c198y-secreted-low-activity/`); see the end of this file for its status.

### Normal function

- Secreted digestive lipase of the acinar pancreas [source: PMID:1783385 "Human pancreatic lipase (EC 3.1.1.3) is a 56-kDa protein secreted by the acinar pancreas and is essential for the hydrolysis and absorption of long-chain triglyceride fatty acids in the intestine"].
- Hydrolyses triglyceride to diglyceride and then monoglyceride [source: PMID:2106079 "fulfills a key function in dietary fat absorption by hydrolysing triglycerides into diglycerides and subsequently into monoglycerides and free fatty acids"].
- Recombinant human enzyme equals the tissue enzyme and is colipase dependent [source: PMID:9631512 "it was inhibited by bile salts, required colipase for activity, and demonstrated interfacial activation"].
- Neutral lipids only [source: PMID:26494624 "PNLIP only cleaves neutral fats. PNLIPRP2 cleaves neutral and polar fats."]. This is the direct evidence against the inherited phospholipase A1 term.
- Retinyl esters are a second substrate [source: PMID:10769148 "purified human PTL exhibited similar enzymatic characteristics for triglyceride hydrolysis as well as for retinyl ester hydrolysis, indicating that RE is a substrate for PTL in vivo"], with in vivo support in mouse [source: PMID:17604277 "Retinyl palmitate absorption was reduced by 45 and 60% in PTL(-/-) mice (p < 0.05) and PTL(-/-), CEL(-/-) mice (p < 0.01), respectively"].

### Structure and mechanism

- Catalytic Ser152 (classical numbering; precursor Ser169) in an Asp-His-Ser triad under a surface loop
  [source: PMID:2106079 "Our structural results are evidence that Ser 152 is the nucleophilic residue essential for catalysis"].
- Colipase binds the C-terminal domain [source: PMID:1522902 "Procolipase binds exclusively to the C-terminal domain of lipase"]; with micelles the lid opens and also contacts colipase [source: PMID:8479519 "The open lid is an essential component of the active site and interacts with procolipase"].
- The lid mediates interfacial activation [source: PMID:7929247 "These results suggest that the lid domain in hPL mediates interfacial activation and influences interfacial binding"]; the C-terminal domain is needed for
  interfacial binding [source: PMID:12427035 "support an absolute requirement of C-HPL for interfacial binding of HPL"].
- Numbering trap: the classical numbering is not precursor minus 16 throughout. Aligning the PDB chains to
  P16233 gives offset 16 for the first 74 residues and 17 afterwards. Precursor numbers are used in the review;
  classical names were looked up from PDB 1N8S (Ser169 = Ser152, Asp193 = Asp176, His280 = His263, lid
  disulfide Cys254-Cys278 = Cys237-Cys261).

### Mouse models

- Pnlip knockout: normal growth and overall fat absorption efficiency on chow, delayed fat absorption,
  reduced cholesterol absorption, unchanged plasma lipids [source: PMID:12915407 "comparison of fecal fat content revealed similar overall fat absorption efficiency between PTL+/+ and PTL-/- mice"] [source: PMID:12915407 "Plasma lipid levels between animals of various PTL genotypes were similar"]. On a high-fat diet triglyceride absorption falls
  [source: PMID:17604277 "PTL(-)(/)(-) mice displayed significantly reduced TAG absorption compared with wild type mice under high fat/high cholesterol dietary conditions"].
- Pnlip T221M knock-in: chronic pancreatitis from misfolded lipase [source: PMID:36631248 "Expression of PNLIP p.T221M in a preclinical mouse model results in CP caused by ER stress and proteotoxicity of misfolded mutant PNLIP"]. So the mouse separates two consequences: absence of the enzyme (mild digestive phenotype) and
  presence of a misfolded enzyme (acinar injury).

### Human deficiency (MIM 614338; MONDO:0013700)

- T221M homozygous, two brothers [PMID:24262094]; not secreted, insoluble, ER stress [source: PMID:25862608 "mutant p.T221M was not secreted into the medium, but it was present in cell lysates where it accumulated in the insoluble fraction"].
- W102* with R188C in trans (twin brothers) and W419* homozygous (one girl, PMID:35284057); all three not
  secreted [source: PMID:37926600 "All three novel PNLIP variants cause a loss-of-function through impaired secretion"].
- S290N homozygous in six Amish children [source: PMID:40840699 "the PNLIP p.S290N variant causes CPLD through a loss-of-function mechanism, characterized by loss of enzymatic activity and defective secretion due to protein misfolding"].
- Mechanism class: recessive loss of function. No dominant-negative or gain-of-function evidence: obligate
  carriers are healthy with roughly half-normal serum lipase, gnomAD shows the gene tolerates heterozygous loss
  (pLI 0.00, LOEUF 1.09), and the enzyme is a monomer. The misfolding alleles add a possible toxic
  gain-of-function component in the acinar cell (mouse only so far); this is recorded as a knowledge gap, not
  as an established part of the human disease.
- Heterozygous variants in chronic pancreatitis cohorts (protease-sensitive F300L and others, PMID:30789418;
  secretion-defective A174P, G233E, C254R, V454F, PMID:34373204) are a different, disputed association
  [source: PMID:38485544 "The variant carrier frequency did not differ between the groups"] and are not part of the
  recessive deficiency.

### Annotation decisions worth recording

- Four IBA rows inherited from PTN000906454 are removed (lipoprotein lipase activity, phospholipase A1
  activity, HDL particle remodeling, fatty acid biosynthetic process) and one is marked as over-annotation
  (cholesterol homeostasis). They are seeded by LPL, LIPC and LIPG. The family review
  (`interpro/panther/PTHR11610/PTHR11610-review.yaml`) already scoped the first four away from the pancreatic
  subfamily; this session adds the cholesterol homeostasis node assessment there. The rat Pnlip review used
  MARK_AS_OVER_ANNOTATED for the phospholipase A1 and HDL rows and KEEP_AS_NON_CORE for cholesterol
  homeostasis; the human review is firmer because the human enzyme's neutral-lipid specificity is stated
  directly (PMID:26494624) and because the knockout paper reports unchanged plasma lipids.
- `positive regulation of triglyceride lipase activity` (IDA, CACAO, PMID:9631512): the abstract describes
  PNLIP as the enzyme that needs colipase, not as a regulator. Marked as over-annotation with a PROBABLE
  wrong-term source defect and a CHECK request, because the full text was not read.
- Generic rows (`lipase activity`, `carboxylic ester hydrolase activity`, `lipid metabolic process`) are
  refined to the specific descendants the gene already carries.
- No NEW rows. Considered and not added: calcium ion binding (structural calcium site, role not established),
  intestinal cholesterol absorption (mouse phenotype is an indirect effect of fat digestion; PNLIP does not
  act on cholesterol), a lipase-colipase complex term (none exists in GO; colipase binding is described in
  the core function text instead).

### GO-CAMs and module

- `gocams/index.tsv` lists mouse Pnlip in two retinoid models (66f5faaa00001204, 67086be200002592); human
  PNLIP is in no production model. Both models are reviewed in this session (activity-level review of the
  Pnlip retinyl-palmitate esterase annoton).
- New module `modules/pancreatic_lipase_colipase_triglyceride_digestion.yaml` for the lipase-colipase
  mechanism; PNLIP was already a part of `modules/intestinal_retinoid_absorption.yaml`.

### Open questions passed on

- C198Y (secreted, about 10% activity, yet Tyr is native in rodents): OpenScientist job, see below.
- Pancreatic outcome in patients with misfolding alleles.
- Which lipases compensate in the knockout mouse but not in patients.

## 2026-11-29 OpenScientist result (C198Y)

- Job completed: `PNLIP-hypotheses/c198y-secreted-low-activity/openscientist.md` (verdict: mechanism refuted,
  observation partially supported). The first launch on 2026-11-26 was lost when the session stopped; this is
  the relaunch.
- Premise correction, verified in the full text [source: PMID:30789418 "readily hydrolyzed tributyrin and trioctanoin but showed diminished activity against triolein"]: the low activity of C198Y and D264Y is specific to
  triolein.
- Cohort context [source: PMID:30789418 "Considering the three variants with low activity, all three were found once in French controls, indicating that loss of PNLIP activity does not alter pancreatitis risk."].
- The report was not given the local bioinformatics results. Its distance for position 198 to the bound
  inhibitor (7.81 A) matches the local table. It also independently questions the five IBA rows from
  PTN000906454; that is a second reading of the same public data, not additional evidence.
- No annotation depends on this variant. The suggested question and experiment in the review were reworded
  to the substrate-specific form.
