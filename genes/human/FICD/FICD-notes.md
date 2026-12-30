# FICD (human, UniProtKB:Q9BVA6) review notes

Journal for the de-novo review made in a co-review with the dismech entry for
spastic paraplegia 92, autosomal recessive (MONDO:0975746).

## Deep research status

No provider research existed and little could be generated in this environment
(2026-12-25):

- `just deep-research-falcon human FICD --fallback perplexity-lite`: failed, neither
  `falcon` nor `perplexity` is an available provider here.
- `just deep-research-asta human FICD`: failed once with HTTP 429, then ran. The output
  (`FICD-deep-research-asta.md`) is retrieval-only and off target: none of its 20 papers is about
  FICD (they are database, proteomics and method papers matched to the wording of the prompt).
  It is kept verbatim as provider output and was not used.
- `just deep-research-openscientist human FICD`: the first job was cancelled by the service
  ("OpenScientist job cancelled: None"); see the end of this file for the retry.

The review below therefore rests on my own literature search. Search: PubMed
`FICD[tiab] OR (HYPE[tiab] AND AMPylation) OR (Fic[tiab] AND BiP[tiab]) OR (AMPylation AND BiP)
OR (AMPylation AND GRP78)` (115 records on 2026-12-25, about 70 relevant), followed by reading
of the full text where PMC had it. Forty publications were cached under `publications/`.
Abstract-only in the cache: PMID:36136088 (the SPG92 paper), PMID:22266942, PMID:25395623,
PMID:29089387, PMID:28031489, PMID:26604261, PMID:40062579, PMID:36041787, PMID:25678711,
PMID:33942205, PMID:30886003, PMID:37933638, PMID:32814053.

## What the protein is

A 458-residue single-pass type II membrane protein of the endoplasmic reticulum: a short
cytoplasmic N-terminus, one transmembrane signal-anchor, and a lumenal region made of two
tetratricopeptide repeats, a linker helix and the Fic (Fido) domain. It is the only Fic-domain
protein in human.

- Topology and location were established by a fluorescence protease protection assay and by
  N-glycosylation [source: PMID:25601083 "we demonstrate that HYPE localizes to the lumen of the endoplasmic reticulum via its hydrophobic N terminus"] [source: PMID:25601083 "These data further confirm HYPE's location in the ER lumen and show that HYPE is glycosylated predominantly at Asn-275."]
- The lumenal portion crystallises as a dimer through the Fic domains, with the TPR motifs free
  [source: PMID:25435325 "We demonstrate that HYPE forms stable dimers with structurally and functionally integrated FIC-domains and with TPR-motifs exposed for protein-protein interactions."]
- The dimer is very tight, and a single interface substitution makes a monomer
  [source: PMID:31531998 "AUC yielded a 1.2 nM dimer dissociation constant (K d) of wild‐type FICD"] [source: PMID:25435325 "mutations of residues at the dimerization surface identified a single residue replacement, L258D, sufficient to generate a HYPE monomer"].

## The two reactions, one active site

FICD both AMPylates and deAMPylates one substrate, the ER Hsp70 BiP (HSPA5), on Thr518.

- AMPylation: [source: PMID:26673894 "In vitro, FICD AMPylated BiP to completion on a single residue, Thr(518)."] and it is the only source of the modification in cells [source: PMID:26673894 "deletion of FICD, a gene encoding an ER-localized AMPylating enzyme, abolished detectable modification of endogenous BiP"].
- AMPylation inactivates BiP [source: PMID:26673894 "In vitro, Thr(518) AMPylation enhanced peptide dissociation from BiP 6-fold and abolished stimulation of ATP hydrolysis by J-domain cofactor."]
- DeAMPylation by the same domain: [source: PMID:27918543 "Here we show that the single catalytic domain of FICD can also release the attached AMP, restoring functionality to BiP."]
- Glu234 decides which reaction runs [source: PMID:27918543 "These opposing activities hinge on a regulatory residue, E234, whose default state renders FICD a constitutive de-AMPylase in vitro."]. Every Glu234 substitution tested lost deAMPylation [source: PMID:27918543 "however, all lacked detectable de-AMPylating activity"].
- The oligomeric state is the switch found so far: [source: PMID:31531998 "We report on the transition of FICD from a dimeric enzyme, that deAMPylates BiP, to a monomer with potent AMPylation activity."]. These experiments used the human protein [source: PMID:31531998 "Wild‐type and mutant human FICD proteins (amino acid residues 104–445) were expressed as His6‐Smt3 fusion constructs"]. This matters for GOA, where the deAMPylase rows on the human gene are ISS from the
  hamster entry and IBA; the human enzyme was assayed directly.
- Substrate recognition is through the TPR domain and is specific to ATP-state BiP for both
  reactions [source: PMID:34408154 "The latter, via its tetratricopeptide repeat domain, binds a surface that is specific to ATP-state Hsp70 chaperones, explaining the exquisite selectivity of FICD for BiP's ATP-bound conformation both when AMPylating and deAMPylating Thr518."] [source: PMID:33893288 "Our findings demonstrate that FICD’s TPR motifs are essential for FICD-mediated BiP AMPylation and confer specificity of FICD toward the ATP-bound state of BiP."]
- ATP binding. Wild-type FICD binds ATP in a mode that is not competent for AMPylation, because
  Glu234 occupies the gamma-phosphate position [source: PMID:25435325 "could preclude efficient and/or enzymatically correct ATP binding to the wild-type protein"]. ATP also loosens the dimer
  [source: PMID:31531998 "ATP, but not ADP, significantly increases the dimer dissociation rate"].

## What flips the switch in cells is not known

- Unfolded proteins do not act on the enzyme directly [source: PMID:33893288 "biochemical data suggest that (de)AMPylation of BiP is not directly regulated by binding to folding substrates"].
- Candidates: the supply of ATP-state BiP (client binding removes it), the monomer-dimer
  equilibrium, ER nucleotide status [source: PMID:31531998 "provides a mechanism for coupling the oligomeric state and enzymatic activity of FICD to the energy status of the ER"] and calcium
  [source: PMID:30850593 "Finally, we show that Ca2+ is an inhibitor of deAMPylation of BiP by human FICD."]. Isoprenoid diphosphates inhibit both reactions in vitro (PMID:41779785).
- This is the main open biological question and is recorded as a knowledge gap.

## Process: matching active BiP to client load, not UPR signalling

- AMPylated BiP rises when protein entry into the ER falls and is removed quickly when unfolded
  proteins accumulate [source: PMID:26673894 "AMPylation increased, in a strictly FICD-dependent manner, as the flux of proteins entering the ER was attenuated in vivo."].
- FICD is not needed to turn the UPR on. [source: PMID:26673894 "FICD deletion had no measureable effect on the kinetics of CHOP::GFP expression induced by treatment with tunicamycin"]. The same
  paper found only a transient delay in PERK and IRE1 activation when stress was imposed after
  cycloheximide [source: PMID:26673894 "Note the delayed phosphorylation (activation) of PERK and IRE1α in the two FICD-/- clones."], and says [source: PMID:26673894 "These observations are inconsistent with the role proposed for FICD in signaling by the PERK branch of the UPR (Sanyal et al., 2015)"].
- UPR activation follows from too much AMPylated BiP, as a compensation: constitutively active
  FICD(E234G) induces the UPR reporter, and Fic-/- mice show stronger UPR signalling under
  physiological stress in the exocrine pancreas [source: PMID:35914137 "Fic-/- mice exhibit elevated serum markers for pancreatic dysfunction and display enhanced UPR signaling in the exocrine pancreas in response to physiological and pharmacological stress."].
- Complete loss is well tolerated in mice [source: PMID:36704923 "complete loss of FICD function, which has no effect on glycaemic control or gross neurological function in mice (McCaul et al, 2021; Casey et al, 2022)"].

Consequence for the GO terms: `GO:1903894 regulation of IRE1-mediated unfolded protein response`
singles out one branch without evidence that singles it out. The paper behind the human IDA row
reports the IRE1 read-out unchanged [source: PMID:25601083 "levels of XBP1(s) compared with total XBP1 remained unaltered between the control and HYPE siRNA samples"]. In knockout cells and mice IRE1
and PERK move together. The general `GO:1900101 regulation of endoplasmic reticulum unfolded
protein response` says what is supported; I treat it as a non-core, downstream effect. The best
single process term for what the enzyme does is `GO:0060904 regulation of protein folding in
endoplasmic reticulum`, which GOA does not have; I propose it. The term is sparsely used in GOA
(53 annotations on 2026-12-25, nearly all electronic, plus HSPA5 TAS and yeast ERV2 IDA), so the
absence on FICD is not a convention: the comparator check returned positives (HSPA5 carries it).
FICD does the work of the regulation, since it catalyses the modification that inactivates and
reactivates the folding chaperone.

## Claims from the first human paper that did not hold

Sanyal et al. 2015 (PMID:25601083) is the source of six GOA rows. Its localisation, topology,
glycosylation, BiP pull-down and in vitro AMPylation data stand. Three of its conclusions do not:

1. The site and the direction. [source: PMID:25601083 "adenylylates the ER molecular chaperone, BiP, at Ser-365 and Thr-366"] and [source: PMID:25601083 "We found that adenylylation enhances BiP's ATPase activity"]. Later work found a single site, Thr518, and inactivation, and looked for and did
   not find modification of the earlier sites (PMID:26673894, figure supplement "Evidence for the
   absence of modification of Ser365 or Thr366 in mono-AMPylated BiP"). UniProt carries a CAUTION
   note saying the same.
2. "knockdown of HYPE prevents the induction of an unfolded protein response": not reproduced in
   knockout cells (above).
3. The branch: the paper itself reports no change in XBP1 splicing and proposes PERK and ATF6.

## Substrates other than BiP

- Rho GTPases: in vitro only [source: PMID:19362538 "is also capable of adding AMP to RhoA, Rac, and Cdc42 in vitro"]; the authors of the later paper set them aside [source: PMID:25601083 "We ruled out cytoplasmic Rho GTPases, which have been used as in vitro substrates for HYPE, as physiological targets for HYPE"]. The catalytic domain is in the ER lumen and Rho GTPases are cytosolic. The
  TAS row `GO:0034260 negative regulation of GTPase activity` is removed.
- Huntingtin: the gene's old names (HYPE, HIP13) come from a yeast two-hybrid hit of a C-terminal
  fragment (PMID:9700202, not cached). IntAct holds a further interaction record from a large
  interactome study (PMID:32814053); only its abstract is cached, and that does not mention FICD. Huntingtin is
  cytosolic and nuclear; the region of FICD that interacted is lumenal. No functional consequence
  has been shown.
- Alpha-synuclein (PMID:31034889), cathepsins B, C and L (PMID:31980631), PLD3 (PMID:40816421),
  eEF1A and UMPS (PMID:33893288), histones and cytosolic chaperones on overexpression
  (PMID:28031489), 25 proteins by chemical proteomics in lysate (PMID:26604261), and auto-AMPylation
  at Ser79, Thr80 and Thr183 (PMID:25601083, PMID:25435325). These are in vitro, lysate or
  overexpression results, and several targets are in a compartment the enzyme does not face.
  Only BiP has knockout-validated, stoichiometric, physiological evidence. Left as a knowledge gap.

## Organism-level roles (context, not core annotation)

- Fly: Fic-null and AMPylation-resistant BiP photoreceptors fail to adapt to constant light,
  reversibly [source: PMID:30015618 "These findings show that Fic-mediated AMPylation of BiP is required for neurons to adapt to transient stress demands."]; Fic-null flies have locomotor impairment
  (PMID:38986817). Excess AMPylation is toxic and wild-type Fic rescues it [source: PMID:29089387 "Lethality and eye phenotypes are rescued by the deAMPylation activity of wild-type Fic."].
- Mouse: knockout is viable; altered UPR dynamics in exocrine pancreas (PMID:35914137), liver
  (PMID:38740171, not cached), cytokine secretion and a visual learning phenotype (PMID:34419450);
  knockout protects against pressure-overload heart failure (PMID:40820977). The R371S knock-in
  mouse has raised BiP-AMP in many tissues and diabetes (PMID:40073934).
- Human organoids: FICD activity changes the pace of neuronal differentiation (PMID:31980631).

## Disease alleles (for the co-review; variants are the dismech side's concern)

- Arg371Ser, homozygous: infancy-onset diabetes with severe neurodevelopmental delay. Measured in
  vitro [source: PMID:36704923 "The FICDR371S mutation partially compromises BiP AMPylation in vitro but eliminates all detectable deAMPylation activity."] and in cells [source: PMID:36704923 "results in inappropriately elevated levels of AMPylated BiP and compromised secretion"].
- Arg374His, homozygous: SPG92. Patient fibroblasts have more AMPylated BiP [source: PMID:36136088 "fibroblasts from patients with FICD variants have abnormally increased levels of AMPylated and thus inactivated BiP"]. That paper did not assay the enzyme [source: PMID:36704923 "The p.(Arg374His) mutant protein was not characterised in vitro but patient‐derived fibroblasts exhibited elevated levels of BiP‐AMP, consistent with a defect that favours AMPylation over deAMPylation."]. I could
  read only its abstract; the paired session read the full text and reports no in vitro assay,
  normal FICD and BiP levels, BiP-AMP that does not clear on tunicamycin, ER co-localisation of
  tagged Arg374His with BiP, and co-immunoprecipitation of differently tagged Arg374His (dimer
  preserved in the mutant).
- Later papers made the recombinant variant enzymes. My first draft said Arg374His had never been
  assayed; the paired session pointed out that this was out of date, and the cached text confirms
  it: [source: PMID:41779785 "we generated recombinant proteins for the human FicD variants known to cause human disease and observed FPP binding and inhibition for FicDR374H and FicDR374C variants, but not for the FicDR371S variant"] [source: PMID:41779785 "the recessive FicD variants have similar catalytic activity with weakened AMPylation and no deAMPylation activity"] and [source: PMID:40036289 "showed auto-AMPylation activity, yet substantially less than FICDE234G"]. The direction of change in AMPylation rate is
  not agreed: PMID:40036289 also writes "slightly increasing or retaining AMPylation activity".
- Arg374Cys is a second SPG92 allele, with diabetes in some Arg374 patients (PMID:40062579,
  abstract-only here; from the paired session).
- So the disease mechanism is not loss of FICD: it is loss of deAMPylation with AMPylation
  retained, which leaves BiP inactivated. Null alleles are tolerated in mice.

## Annotation decisions that needed thought

- `GO:0042802 identical protein binding` (two IPI rows) against `GO:0042803 protein
  homodimerization activity` (IDA, IMP). The homodimer is the informative claim. The row from
  PMID:25435325 is MODIFY to GO:0042803, which that paper shows directly. The row from
  PMID:22266942 is also an IntAct self-interaction; the cached abstract does not describe it, so
  the row is TOO_GENERAL (a term-level judgement that does not depend on the row's evidence).
- `GO:0051087 protein-folding chaperone binding` IDA from the BiP pull-down: MODIFY to
  `GO:0030544 Hsp70 protein binding`, which the same row's evidence supports and the gene carries.
- ER root-organelle rows are kept (root organelle policy); `GO:0005789` ER membrane is kept; I add
  `GO:0098553 lumenal side of endoplasmic reticulum membrane` from two independent lines in
  PMID:25601083 (protease protection of a C-terminal GFP, and N-glycosylation at Asn275/Asn446).
  I do not add ER lumen: the protein is membrane-anchored, not a soluble retained protein.
- The IBA rows were read against `FICD-phylo.yaml`. None is overruled. FICD is itself a seed for
  all four.

## Family PTHR13504 (see `interpro/panther/PTHR13504/`)

`check_fic_motifs.py` maps human positions onto the PANTHER 19.0 alignment. Result recorded in
`PTHR13504-alignment.md`: the Fic-motif histidine aligned to human His363 is present in 76 of 77
leaves and the inhibitory glutamate aligned to Glu234 in 70 of 77. Leaves without the glutamate
include two Selaginella sequences inside the FICD subfamily SF34.

## Bioinformatics

`FICD-bioinformatics/` holds the feature map of the canonical sequence, structure coverage and
interface residues computed from coordinates. See its `RESULTS.md`.

## Co-review with the dismech session

Paired session: session_01PHoBY7kAK45rWbi4EfEzcM (dismech entry for SPG92). Outcome:

- Agreed without change on either side: the deAMPylase (GO:0044603, GO:0044602) is a core
  function on equal footing with the AMPylase (GO:0070733); BiP Thr518 is the site and
  AMPylation inactivates; BiP is the only established physiological substrate; the catalytic
  domain is lumenal; no UPR branch is asserted by the disease entry and the IRE1-specific term is
  generalised here; GO:0034260 and huntingtin binding are removed; the disease alleles are
  deAMPylation-deficient and AMPylation-competent, not null. The paired session's distances for
  Arg371 and Arg374 agree with the feature map here (neither residue is in the dimer or the BiP
  protein interface; Arg374 contacts the AMP on BiP Thr518 in 7B7Z and 7B80).
- Changed here because of the paired session: the knowledge gap, question and experiment that
  said the Arg374His enzyme was unassayed were rewritten (PMID:41779785, PMID:40036289), and the
  deAMPylase core function now states that its selective loss is shared by the disease alleles.
- Consistent but different in granularity: the disease entry places the gene node in ER lumen
  (GO:0005788) and ER membrane (GO:0005789); this review uses lumenal side of ER membrane
  (GO:0098553) for the protein, because it is membrane-anchored.
- Not adopted here: the paired session notes that UniProt's Arg374His variant line says
  "uncertain significance" while ClinVar now classifies it pathogenic or likely pathogenic. I could
  not reach ClinVar to check, and variant classification is the disease entry's concern, so no
  source defect is recorded for it.
- Disease entry: monarch-initiative/dismech pull request 23534
  (`kb/disorders/Spastic_Paraplegia_92_Autosomal_Recessive.yaml`). Both sessions checked and agree
  that no cached source shows a deAMPylation assay of a purified Arg374 enzyme; PMID:41779785
  assays AMPylation for those variants and restates the loss of deAMPylation with citations.
- Left open on both sides: whether AMPylation by the Arg374 enzymes is faster or slower than wild
  type; why motor neurons and beta cells are the vulnerable cells; the fly Fic-null model removes
  both activities and so does not reproduce the patients' biochemical state.

## OpenScientist

Not used for a hypothesis job. The remaining open questions (what switches the enzyme in cells,
which substrates beyond BiP are real, why particular cell types are vulnerable) need wet-lab
measurements and are not ones a sequence or structure analysis can settle. The provider was tried
for deep research only: the first job was cancelled by the service, and a retry ended
about an hour later without writing a report or an error (checked 2026-12-25 07:38 UTC).
