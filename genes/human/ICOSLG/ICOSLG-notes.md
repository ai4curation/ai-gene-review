# ICOSLG (human, UniProtKB:O75144) review notes

Journal for the de-novo review, written as part of a paired gene/disease co-review with the
dismech entry for late-onset combined immunodeficiency due to ICOSL deficiency
(MONDO:0979290, IMD119).

## 2026-12-25 Sources and searches

Deep research. `just deep-research-falcon human ICOSLG --fallback perplexity-lite asta`:
Falcon and Perplexity are not configured in this environment ("Provider 'falcon' not
available. Available: asta, openscientist, claude_code"), so the wrapper fell through to
Asta and wrote `ICOSLG-deep-research-asta.md`. That file is not usable: Asta retrieved on
the text of the prompt template and returned twenty unrelated database and methods papers
(Avian Immunome DB, CRONOS, PhosphoSitePlus, CellPhoneDB and so on), none on ICOSLG. It is
kept verbatim as provider output and nothing in this review rests on it.

I then ran `just deep-research-claude-code human ICOSLG`, which produced a usable report
(`ICOSLG-deep-research-claude-code.md`). It was generated after my own search and reading,
and I used it as a recall check. It agrees on the core function and on the two rows I
remove. Points it added that I had not noted: Yao et al. (PMID:21530327) report that the
L116A and F122A mutants of B7-H2 largely keep ICOS binding although both residues are in
the crystallographic ICOS interface; the RGD motif is in the IgV domain in human but in
the IgC domain in mouse (from the 2025 review, PMID:41299676), which argues for caution
in carrying the integrin result across species; and the anti-ICOSL antibody prezalumab
lowered the IgG response to a new antigen in a phase I trial. I did not verify the trial
result against a primary report and do not use it.

My own literature search (PubMed, 2026-12-25):

- `ICOSLG OR "ICOS ligand" OR "B7-H2" OR "B7RP-1" OR ICOSL[Title]`, 2018 onwards: 232 hits,
  first 60 read by title.
- `(ICOSLG OR ICOSL) AND (deficiency OR immunodeficiency) AND (patient OR mutation OR variant)`:
  34 hits.
- Targeted author/title searches for the cloning papers, the mouse knockout, ADAM10
  shedding, reverse signalling, CD28/CTLA-4 binding, osteopontin and integrin binding.
- Europe PMC full-text search `"ICOS" AND ("hyperosmotic" OR "osmotic stress") AND (ICOSL OR
  "ICOS ligand" OR B7RP-1)`: 51 hits, none on an osmotic role of ICOSL (checked by title);
  this was to test the GO:0006972 row.

Thirty-six papers are cached under `publications/`; full text was available for
PMID:30498080, 33033255, 21530327, 24837102, 28814605, 33106594, 11956294, 25769613,
37856217, 40854131, 41299676, 32822567, 35922511, 23533145 and 27135603; the rest are
abstract-only.

## What ICOSLG is

A single-pass type I membrane glycoprotein of the B7 family: signal peptide, a
membrane-distal IgV domain, a membrane-proximal IgC2 domain, a short stalk, one
transmembrane helix and a 25-residue cytoplasmic tail (UniProt features; feature map in
`ICOSLG-bioinformatics/RESULTS.md`).

It is the ligand of ICOS, the CD28-family costimulatory receptor induced on activated T
cells.

- Cloned in mouse as B7h, a TNF-induced B7 homolog that costimulates T cells through a
  receptor other than CD28 or CTLA-4 [source: PMID:10549624 "B7h can costimulate proliferation of purified T cells through a receptor on T cells distinct from CD28 or CTLA-4."], and as
  B7RP-1, the ligand of ICOS [source: PMID:10617205 "ICOS and B7RP-1 define a new and distinct receptor-ligand pair that is structurally related to CD28-B7 and is involved in the adaptive immune response."]. Human clones: GL50 [source: PMID:10657606 "These results indicate that GL50 is a specific ligand for the ICOS receptor and suggest that the GL50-ICOS interaction functions in lymphocyte costimulation."], B7-H2 [source: PMID:11023515 "The results indicate that B7-H2 is a putative ligand for the ICOS T-cell molecule."] and B7RP-1
  [source: PMID:11007762 "Here, we report the co-stimulation of human T cells through the human B7RP-1 and ICOS interaction."].
- The human protein is a functional costimulator, as a soluble Fc fusion and on cells
  [source: PMID:11007762 "The human B7RP-1-Fc protein or cells that express membrane-bound B7RP-1 co-stimulate T cell proliferation in vitro."], and induces cytokines in the T cell
  [source: PMID:11007762 "Specific cytokines, such as IFN-gamma and IL-10, are induced by B7RP-1 co-stimulation."] [source: PMID:11023515 "costimulation of T-cell proliferation by B7-H2Ig is dose-dependent and correlates with secretion of interleukin (IL)-2, whereas optimal CD3 ligation preferentially stimulates IL-10 production"].
- Binding site: IgV domain only; the IgC domain is structural [source: PMID:16951355 "receptor binding is mediated solely by the IgV domain but requires the IgC domain for maintaining the structural integrity of the protein"]. The 6X4G crystal structure puts the ICOS FG
  loop onto strands C, C' and the CC', C'D loops of ICOS-L [source: PMID:33033255 "The main binding interface is formed by the FDPPPFK motif (amino acids 114–120) located in the ICOS FG loop, which interacts with residues from strands C and C’ and loops CC’ and C’D of ICOS-L."]. The interaction is weak as a monomer and strong by avidity [source: PMID:33033255 "Binding of the ICOS-L ectodomain monomer to the ICOS ectodomain immobilized as an array on the biosensors showed a relatively low binding affinity (KD = 722 nM)"].
- ICOSL oligomerises on the cell surface [source: PMID:16951355 "ICOSL displays a marked oligomerization potential, resembling more like B7-1 than B7-2"].

## Where it acts

Cell surface. Constitutive on B cells, monocytes and dendritic cells, inducible elsewhere
[source: PMID:11007762 "TNF-alpha enhances B7RP-1 expression on B cells and monocytes, while it inhibits it on DC."] [source: PMID:11023515 "Cell surface expression of B7-H2 protein is detected in monocyte-derived immature dendritic cells."]. On human endothelium in vivo, raised by TNF
and IL-1 beta [source: PMID:11983910 "human inducible costimulator-ligand (ICOS-L), a molecule related to CD80/CD86, is constitutively expressed on human EC in vivo"], where it
costimulates memory CD4 T cells [source: PMID:11983910 "indicating that ICOS-L is a major costimulator in EC-mediated T cell activation"]. On plasmacytoid DCs it drives IL-10
producing T cells [source: PMID:17200410 "High ICOS-L expression endows maturing pDCs with the ability to induce the differentiation of naive CD4 T cells to produce interleukin-10 (IL-10)"]. On salivary gland epithelial cells it contributes to Tfh differentiation
[source: PMID:24411167 "IL-6 and ICOSL expression by SGECs contributes to naïve CD4(+) T differentiation into Tfh cells"].

The B-cell gene is a target of non-canonical NF-kappaB downstream of BAFF-R [source: PMID:21768353 "NIK and its upstream BAFF receptor regulate B-cell expression of inducible costimulator ligand (ICOSL), a molecule required for Tfh cell generation."].

## What the ligand is for (mouse genetics; ortholog evidence, not annotated to the human gene)

- Icosl-deficient mice copy Icos-deficient mice [source: PMID:12833154 "Icosl(-/-) and Icos(-/-) mice had similar phenotypes and that ICOS-ICOSL costimulation modulated the early but not late phases of IgG1 affinity maturation."].
- ICOSL on bystander B cells drives T cell entry into the follicle (PMID:23619696, see the
  reconciliation section), and ICOSL on germinal centre B cells shapes Tfh-B cell contacts
  and selection [source: PMID:25317561 "ICOSL promotes an 'entangled' mode of TFH-B-cell interactions, characterized by brief but extensive surface engagement, productive T-cell calcium spikes, and B-cell acquisition of CD40 signals."].
- ICOS engagement triggers ADAM10 shedding of ICOSL from the B cell [source: PMID:28814605 "We demonstrate that a disintegrin and metalloproteinase (ADAM)10 is the primary physiological sheddase of ICOSL in mice and humans."]. ICOSL is the substrate; this is
  regulation of ICOSL, not a function of it.

Germinal centre formation, class switching and antibody production fail without ICOSL, but
the work of each is done by the T cell that receives the signal and the B cell it then
helps. I do not annotate them to ICOSLG (participation test in CLAUDE.md).

## Human deficiency (IMD119) [PMID:30498080, full text read]

One patient, homozygous p.N219K, in the IgC2 domain.

- mRNA normal, protein reduced, surface protein absent [source: PMID:30498080 "Flow cytometric analysis, using two different antibodies recognizing distinct epitopes of ICOSL, showed that its cell-surface expression was absent in P1"].
- The mutant protein is made and held inside the cell [source: PMID:30498080 "Collectively, these data indicate that the mutant ICOSL is produced but fails to be properly expressed at the cell surface due to intracellular retention."]. The compartment shown is the Golgi
  [source: PMID:30498080 "with accumulation of ICOSL in the juxtanuclear position of P1’s LCL, predominantly in the Golgi complex by organelle staining"]. UniProt's variant line says
  "retained within the endoplasmic reticulum/Golgi apparatus"; the paper's own marker is
  RCAS1 (Golgi), and I found no ER marker in the text.
- Functional consequence: the patient's B cells cannot costimulate [source: PMID:30498080 "Hence, expression of ICOSLN219K in B cells results in compromised ability to provide T cell costimulation."], measured as IL2, IL4 and IL21 induction in ICOS-expressing T cells, and
  rescued by wild-type ICOSLG.
- Endothelial arm: HMEC-1 cells with endogenous ICOSLG silenced and N219K re-expressed
  support less T-cell and neutrophil transmigration; wild-type ICOSL raises surface
  E-selectin and ICAM-1 without changing their mRNA [source: PMID:30498080 "These results implicate ICOSL on endothelial cells in the transmigration of neutrophils."]. Neutrophils do not
  express ICOS, so this is not the ICOS axis. One study, one cell line, overexpression; I
  treat it as a hypothesis.

A second report exists "Late-Onset Combined Immunodeficiency with Refractory CMV Disease due to ICOSL Deficiency" (PMID:34694545); it has no abstract and I could not read
the text, so I record only that it exists. The clinical side is the dismech entry's.

Structure-based reading of N219 (my inference, from `ICOSLG-bioinformatics/RESULTS.md`):
in both crystal structures and in the AlphaFold model the Asn219 side chain is buried and
makes four hydrogen bonds to main-chain atoms (Ala136 O, Tyr164 O, Leu221 N, Leu222 N). It
is not a glycosylation site and not at the ICOS interface. A lysine cannot make those
bonds, which fits a folding defect caught by quality control. The paper itself only ran
secondary-structure prediction on a CD276-based homology model.

## Other reported partners and activities (not core; not annotated)

- CD28 and CTLA-4, human only [source: PMID:21530327 "B7-H2, best known as the ligand of inducible costimulator, was a ligand for CD28 and CTLA-4 in human, whereas these interactions were not conserved in mouse."]; UniProt records the CTLA-4 interaction as in vitro
  (PMID:28484017). One group's functional claim; later structural work treats ICOS as the
  specific partner. Status: open.
- Reverse signalling through the tail in monocyte-derived DCs [source: PMID:24837102 "This amplification required arginine residues in the ICOSL cytoplasmic tail that recruited the adaptor protein RACK1 and the kinases PKC and JNK leading to PKC, MAPK, and NF-κB activation."], with the tail arginines at 278 and 280 [source: PMID:24837102 "two highly conserved arginine residues (R278 and R280)"]. Mouse DC: p38 and IL-6 (PMID:19603141). ICOS-Fc
  "triggering" of ICOSL on endothelial cells, DCs and osteoclasts (PMID:20817864,
  23275603, 27798154) comes from one group. Cell-type specific and not independently
  replicated per cell type.
- Osteopontin [source: PMID:33106594 "Here, we show that OPN binds ICOSL at a different domain than the one used by ICOS."].
- Integrin alpha-v/beta-3 on podocytes through the RGD at 93-95 [source: PMID:30747722 "ICOSL contains the arginine-glycine-aspartate (RGD) motif, which allowed for a high-affinity and selective binding to αvβ3 and modulation of podocyte adhesion."]. Abstract only.

These are candidates for `suggested_questions`, not for `NEW` rows: each rests on one
group, two of them on abstracts I could not read past.

## Annotation review decisions

- Core: GO:0048018 receptor ligand activity (IDA), GO:0005102 signaling receptor binding
  (IBA, TAS), GO:0005886 / GO:0009897 surface location, GO:0061470 Tfh differentiation,
  GO:0042104, GO:0001817.
- GO:0031295 T cell costimulation is missing from GOA. Comparator check by term id
  (QuickGO, 2026-12-25, `goId=GO:0031295&goUsage=descendants` over CD80, CD86, CD274,
  TNFSF4, CD40LG, CD28, ICOS and mouse Cd80/Cd86/Icosl): 13 hits, including mouse Cd80 IDA
  (PMID:1385153, 15568026), human CD274 IDA (PMID:10581077) and CD40LG TAS, so the query
  returns positives and ligands in the same role carry the term. ICOSL passes the
  participation test: the definition is "providing, via surface-bound receptor-ligand
  pairs, a second, antigen-independent, signal", and ICOSL is the ligand half of the pair.
  Proposed as the replacement for three vague NAS rows (defense response, T cell
  activation, signal transduction).
- GO:0006972 hyperosmotic response (NAS, PMID:12145647): the paper is about airway
  hyperreactivity in a mouse allergen-tolerance model. No osmotic experiment is in the
  abstract and no literature links ICOSL to osmotic stress. I first set REMOVE, then
  changed it to UNDECIDED: the row is an author statement, the full text is not open
  access (PubMed, Europe PMC and a web search for a free copy all came up empty), and the
  repository rule is that a claim the unread text could overturn is a query, not a removal.
  A source defect (WRONG_TERM, PROBABLE, CHECK) and a full-text request are recorded.
- GO:0050852 T cell receptor signaling pathway (IBA): one seed, BTN3A1, a paralog 14 steps
  below a near-root duplication node covering 436 leaves. BTN3A1's own IDA is about
  CD277 (BTN3) on the T cell itself [source: PMID:21918970 "CD277 triggering considerably enhances TCR-induced cytokine production and cell proliferation"]; I first assumed it
  was the gamma-delta phosphoantigen work and corrected that after reading the abstract.
  ICOSL acts in trans from the antigen-presenting cell and gives the second signal, which
  GO separates from the TCR pathway. REMOVE; recorded in the PTHR24100 family review
  as TOO_DEEP.
- GO:0005515 x4, all with ICOS: MODIFY to GO:0005102.
- GO:0016020 membrane (NAS): TOO_GENERAL beside the plasma membrane rows.

## UniProt record observations (not GO)

- N102 (sequon NVT) carries a modelled N-glycan in 6X4G and 6X4T but has no CARBOHYD
  feature in O75144 (feature map, "N-glycan built at").
- Variant line for N219K says ER/Golgi retention; the paper shows Golgi co-localisation.

## 2026-12-25 Reconciliation with the paired disease session

The dismech session for ICOSL deficiency sent its pathograph (seven nodes) and I checked
each against this review.

Agreed without change: gene node as loss of receptor ligand activity (GO:0048018) because
the protein is missing from the surface, not because the binding site is altered;
intracellular retention with Golgi as the compartment; failed T cell costimulation
(GO:0031295); endothelial transmigration as an emerging, single-study hypothesis; CD28,
CTLA-4 and integrin binding left out on both sides; germinal centre formation and memory B
cell differentiation carried by the downstream T/B-cell node and not as ICOSLG functions.
Its independent structure computation on 6X4G/6X4T agrees with the feature map here
(Asn219 buried, hydrogen-bonded to Ala136 O, Tyr164 O and the 220-222 backbone; ICOS
interface all IgV, see the review-round note below for how I briefly got this wrong).

What the exchange changed in this review:

- I had not read far enough into the methods of PMID:30498080. Rescue attempts are
  reported as unsuccessful, data not shown [source: PMID:30498080 "stimulating cells with various cytokines (e.g., GM-CSF; TNFα), or treating cells with inhibitors of protein degradation"]
  (temperature shifts and proteasome, lysosome and aggresome inhibitors), so my suggested experiment, which proposed low temperature and chaperones as
  if untested, was rewritten, and the question now says the data do not look like classical
  ER retention.
- Patient Tfh: [source: PMID:30498080 "Circulating total T follicular helper (Tfh) precursor cells (CD4+ CXCR5+) were similar to healthy controls (HCs); however, the Tfh subtypes were vastly different"]. The GO:0061470 row now says that human deficiency shows altered Tfh
  help, not absence of Tfh cells. The disease side models the process as abnormal, not
  decreased; I agree.
- Missing paper: Xu et al. 2013 [source: PMID:23619696 "it requires ICOSL expression by follicular bystander B cells, which do not present cognate antigen to T-helper cells but collectively form an ICOS-engaging field"]. ICOSL on bystander B cells drives ICOS-
  dependent T cell motility into the follicle, a role the authors separate from
  costimulation. Added as a reference and as support for the Tfh row. It is mouse, so it
  adds no human annotation.

Where I did not follow the disease side:

- It suggested proposing germinal centre formation or T-dependent humoral response as a
  missing ICOSLG process. I keep these off the gene: the evidence is necessity (knockout,
  patient), and the work is done by the T and B cells.
- It carries GO:0032745 (IL-21) and GO:0032753 (IL-4) production on its Tfh node. This
  review has the parent GO:0001817 on an IBA row, with the specific cytokines in the
  reason. I did not add the children as NEW rows: they are readouts of the costimulatory
  signal in a co-culture, measured as mRNA, and I count them under costimulation.

The disease side also reports unpublished ClinVar alleles (two splice-site, P167S, T157P)
and that Pro167 packs in the same cluster as Asn219. Variants are its concern; the
per-residue table here lets them be placed.

## 2026-12-25 Review round 1

The automated reviewer found a statement contradicted by its own quote: I had written that
the ICOS-contacting residues are in the IgV domain, over a contact list of 17 residues that
ended with T188, F190 and V200, which are in the IgC2 domain (141-227). I first corrected
the statement to "14 of 17 IgV, three IgC2 at the edge of the interface".

That correction was itself wrong, and the disease session caught it: its own 4 A list for
the ICOS chain had only the 14 IgV residues. The cause was in my script. The neighbour
search includes symmetry-related copies of the crystal, and I had not separated them, so
contacts between ICOS-L and an ICOS molecule of a neighbouring complex in the lattice were
counted as interface. Checked directly: T188, F190 and V200 touch ICOS Tyr106 and Phe108
of a symmetry mate only (image index 1), and no ICOS atom of the complex in the asymmetric
unit. `feature_map.py` now reports asymmetric-unit contacts and crystal-packing contacts
separately. Result: all 14 ICOS contacts are IgV, which is what the paper describes and
what the mutagenesis paper says ("solely by the IgV domain"). The same fix removed
packing contacts from the prezalumab and VNAR lists and confined the variant-site
environments to the asymmetric unit (the Asn219 hydrogen bonds are unchanged).

The disease session suggested the three residues were nanobody contacts. T188 and F190
are also within 4 A of the VNAR; V200 is not. The ICOS contacts I had listed for them
were the symmetry mate, as above.

The reviewer also thought GO:0031295 might be part_of GO:0042110 T cell activation. It is
not: QuickGO (2026-12-25, is_a and part_of ancestors of GO:0031295) lists GO:0050870
positive regulation of T cell activation and does not list GO:0042110. The MODIFY reason
now records the check, and the T cell activation and Tfh differentiation reasons say why
one moves to a regulation term and the other cannot.

## 2026-12-25 OpenScientist

One hypothesis job was submitted through `just gene-hypothesis-research openscientist human
ICOSLG` on the one contested function a computation could bear on: integrin binding
(GO:0005178) through the RGD at 93-95, scoped to conservation of the motif across
orthologs and its exposure in 6X4G/6X4T. It never ran. The server queue held six or
seven queued jobs and none running for the whole two hours; the local wrapper was stopped
at its time limit and I cancelled the still-queued server job. No report exists and
nothing in the review uses one. The question stays in `suggested_questions`.

## Curation follow-ups (not knowledge gaps)

- Read PMID:34694545 and PMID:30747722 in full when available.
- BTN3A1 and the other PTHR24100 members are not reviewed here; the family review covers
  only the four PAINT rows at PTN008605761.
