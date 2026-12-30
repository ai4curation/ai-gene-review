# ITGA7 (human, Q13683) review notes

## 2026-12-25: de-novo review, paired with the dismech entry for MONDO:0013177

### Provenance of the research

- `just fetch-gene human ITGA7` seeded 22 GOA rows. No cached GO-CAM contains ITGA7 (`gocams/index.tsv`).
- Deep research: `just deep-research-falcon human ITGA7 --fallback perplexity-lite` failed because neither
  provider is configured in this environment ("Provider 'falcon' not available. Available: asta,
  openscientist, claude_code"). `just deep-research-asta human ITGA7` ran and wrote
  `ITGA7-deep-research-asta.md`; it is a retrieval-only list of 20 papers of which most are off-target
  (the first hit is an avian immunome database), so it was not used as evidence for any verdict.
- Own literature search (PubMed, 2026-12-25). Queries: `(integrin alpha7[Title] OR alpha7beta1[Title] OR
  ITGA7[Title] OR "alpha 7 beta 1"[Title]) AND (laminin OR muscle)` (82 hits);
  `ITGA7 AND (congenital muscular dystrophy OR cardiomyopathy OR myopathy) AND (mutation OR variant)`
  (27 hits); `integrin (alpha6beta1 OR alpha7beta1 OR alpha3beta1) laminin (cryo-EM OR crystal structure)
  recognition` (1 hit). About 100 records were cached under `publications/`; abstracts of the primary
  functional papers were read, full text where PMC has it.
- Most pre-2005 papers are cached as abstract only. Verdicts that depend on details not in an abstract are
  marked as such below.

### What the protein is

Integrin alpha-7 is a type I membrane glycoprotein of the integrin alpha chain family without an inserted
(alpha-I) domain. It is made as a 1181-residue precursor (displayed isoform), cleaved into disulfide-linked
heavy and light chains, and pairs with integrin beta-1.

- [source: PMID:1839357 "A novel integrin, alpha 7 beta 1, that specifically binds with high affinity to laminin has been identified on melanoma cells."] The complex was purified from human and mouse cells:
  [source: PMID:1839357 "This complex was purified from both human and murine melanoma cells by laminin-affinity chromatography"], and it binds the long-arm fragment: [source: PMID:1839357 "the alpha 7 beta 1 complex binds selectively to the E8 region"].
- [source: PMID:8360188 "One of these groups comprises the heterodimers alpha 3 beta 1, alpha 6 beta 1, and alpha 7 beta 1, all of which bind the E8 fragment of laminin, and whose alpha subunits show significant homology at the amino acid sequence level."]
- In muscle the partner is the beta1D splice form: [source: PMID:9590299 "An important laminin receptor in muscle is integrin alpha7beta1D."]

### Ligand specificity and the X1/X2 switch

- Recombinant soluble ectodomain heterodimers bind laminins directly, with isoform preference set by the
  mutually exclusive X1/X2 exons in the alpha-7 beta-propeller: [source: PMID:16413178 "alpha7X1beta1 bound to all laminins, except laminin-332, with a preference for laminin-211 (alpha2beta1gamma1)/221 (alpha2beta2gamma1) and laminin-511/521, while alpha7X2beta1 bound preferentially to laminin-111 and laminin-211/221."]
- [source: PMID:11744715 "Laminin-2, the major laminin isoform in skeletal muscle, was recognized by both variants, whereas none of the two variants were able to interact with laminin-5."]
- [source: PMID:9307969 "Transfectants expressing the alpha 7-X2 variant adhered rapidly to laminin 1, whereas those expressing alpha 7-X1 failed to attach."] X1 could be activated by a beta-1 antibody or by cell context,
  so the cell-based difference is an activation-state effect as well as an affinity effect.
- On myoblasts: [source: PMID:9281377 "This antibody completely and selectively blocks adhesion and migration of rat L8E63 myoblasts on laminin-1, but not on fibronectin."]
- On Schwann cells: [source: PMID:17598176 "among several Schwann cell integrins that can potentially interact with laminin-2, only alpha7beta1 bound to laminin-2-Sepharose"].
- No experimental structure of alpha-7 exists (PDBe SIFTS returns nothing for Q13683; see
  `ITGA7-bioinformatics/RESULTS.md`). The binding mode is inferred from alpha6beta1:
  [source: PMID:28879238 "integrin binds to the bottom face of LG1-3 with the γ1-tail apposed to the metal ion-dependent adhesion site (MIDAS) of integrin β1"].

### Where it acts

- [source: PMID:9354797 "In adult muscle, the alpha 7A and alpha 7B subunits are concentrated in myotendinous junctions but can also be detected in neuromuscular junctions and along the sarcolemmal membrane."]
- [source: PMID:8282763 "On sections of adult skeletal muscle the alpha 7 integrin was enriched in the myotendinous junction (MTJ)."] (chicken)
- [source: PMID:8626012 "alpha7 was present on both synaptic and extrasynaptic portions of the muscle fiber surface"] (mouse)
- [source: PMID:15117962 "in cardiac and skeletal muscles, FHL2 and FHL3, respectively, are colocalized with alpha(7)beta(1) integrin receptor at the periphery of Z-discs"]

### What loss of function shows

- [source: PMID:9354797 "mice homozygous for the mutation are viable and fertile, indicating that the alpha 7 beta 1 integrin is not essential for myogenesis"]
- [source: PMID:9354797 "The observed histopathological changes strongly indicate an impairment of function of the myotendinous junctions."]
- [source: PMID:9354797 "These findings demonstrate that alpha 7 beta 1 integrin represents an indispensable linkage between the muscle fibre and the extracellular matrix that is independent of the dystrophin-dystroglycan complex-mediated interaction of the cytoskeleton with the muscle basement membrane."]
- Ultrastructure: [source: PMID:10616209 "myotendinous junctions of alpha7-deficient myofibers lose their interdigitations and the myofilaments retract from the sarcolemmal membrane, whereas the lateral side of the myofibers remains morphologically normal"]. The mdx pattern is the reverse:
  [source: PMID:10616209 "mdx mice have normal myotendinous junctions"].
- Human: [source: PMID:9590299 "We found three unrelated patients with integrin alpha7 deficiency and normal laminin alpha2 chain expression."]
- Two linkage systems that partly compensate for each other: [source: PMID:11257121 "Muscle fibers attach to laminin in the basal lamina using two distinct mechanisms: the dystrophin glycoprotein complex and the alpha 7 beta 1 integrin."]; [source: PMID:15252120 "upregulation of integrin alpha7beta1 compensates as a transmembrane muscle cell attachment for sarcoglycan"].
- Laminin-211 lies upstream in the same pathway: [source: PMID:26355035 "lack of both molecules did not exacerbate the severe phenotype of laminin α2-chain deficient animals"].
- Cytoplasmic effector: [source: PMID:18055553 "These findings resemble those seen in humans and mice lacking the alpha 7-integrin subunit and suggest that Ilk may act as a cytoplasmic effector of alpha 7 beta1-integrin in the pathogenesis of these deficiencies."]
- Outside skeletal muscle: [source: PMID:16003770 "The loss of the alpha7 integrin gene resulted in partial embryonic lethality."]; [source: PMID:36444867 "Our data suggest that loss of integrin α7 causes a novel form of adult-onset cardiac dysfunction"]; [source: PMID:12812754 "alpha7beta1 is not necessary for basal lamina formation and myelination"].

### Signalling: supported, direction unresolved

- Laminin engagement, unlike ADAM12 engagement, gives FAK phosphorylation: [source: PMID:15242759 "integrin alpha7beta1-mediated cell adhesion to laminin, but not to DC, resulted in efficient cell spreading and phosphorylation of focal adhesion kinase (FAK) at Tyr397"].
- [source: PMID:17598176 "The alpha7beta1 integrin also coprecipitates with focal adhesion kinase in differentiating cocultures."]
- In vivo the transgenic overexpression result is a dampening of exercise-induced signalling:
  [source: PMID:16421207 "These experiments provide the first evidence that alpha7beta1-integrin is a negative regulator of mechanotransduction in vivo and provides resistance to exercise-induced muscle damage."]
  In the dystrophic rescue the same transgene raises AKT and p70S6K phosphorylation (PMID:21216283). The two
  results are not contradictory (damage signalling falls because the fibre is protected) but they do not
  establish a fixed downstream pathway for alpha-7.

### Regulation of the receptor

- uPA-type cleavage: [source: PMID:18940796 "Compared with the non-cleavable alpha7 chain, the cleaved form enhances cell adhesion and spreading on laminin."] The site is absent in mouse.
- Ecto-ADP-ribosylation in myotubes changes laminin binding (PMID:15361073).
- A redox-sensitive cysteine pair and a Ca2+ site in the genu (hinge) gate extension and ligand binding
  (PMID:22659335, PMID:35605898).

### Claims kept out of the core

- Myoblast migration, differentiation and fusion: in vitro only (PMID:9281377, PMID:10694445,
  PMID:30892939) and not essential in the null mouse.
- AChR clustering: [source: PMID:9817762 "only those isoforms containing the alpha7X2 extracellular domain were active"]. C2C12 myotubes; modulatory.
- Tumour suppression (PMID:17551147, PMID:23830872): one group, no independent replication found in this
  search.
- COMP (PMID:20019333) and ADAM12 (PMID:15242759) as ligands: single reports.
- Leukocyte and stem-cell expression (PMID:34746117, PMID:32033262): expression and adhesion to laminin, no
  demonstrated role in leukocyte migration.

### A UniProt statement to check

UniProt's SUBUNIT comment says alpha-7 interacts with CIB1 and cites PubMed:22779914. That paper's abstract
reports CIB2: [source: PMID:22779914 "we show that CIB2 can interact with the integrin αIIb cytoplasmic domain and the integrin α7b membrane-proximal fragment"]. The GOA IPI row from the same paper names O75838, which is
CIB2. An independent paper agrees: [source: PMID:18611855 "we demonstrate that Cib2 is a calcium-binding protein that interacts with integrin alpha7Bbeta1D"]. Only the abstract of PMID:22779914 was read, so this is filed
as a query (`requested_change: CHECK`), not a confirmed error.

### Numbering, for anyone placing variants

The displayed UniProt isoform Q13683-1 (Alpha-7X1X2B) carries both X1 (224-267) and X2 (268-307). The
RefSeq NP_002197.2 protein is Q13683-7 (Alpha-7X2B, 1137 aa), which lacks 224-267, so a position beyond 223
on NP_002197 is 44 lower than the same residue in the displayed sequence. NP_001138468.1 is Q13683-3
(Alpha-7X1B), which lacks 268-307. The mapping of RefSeq proteins to isoforms is UniProt's (cross-references
of Q13683, retrieved 2026-12-25).

### PAINT

`just phylo human ITGA7` and `just paint-losses human ITGA7`: no IRD or IKR on the lineage. Six IBA rows
come from the family root PTN001144284; `leukocyte migration` comes from PTN001506889 (the
alpha-3/alpha-6/alpha-7 clade), seeded only by mouse Itga6, a paralog of ITGA7.

### Open question judged not worth an OpenScientist run

The remaining functional uncertainty (which downstream signalling is specific to alpha-7 rather than to
beta-1) needs tissue experiments with tail-swap alleles; no public dataset was identified that a
computational hypothesis run could resolve, so none was launched.

### Comparator check for the NEW rows (QuickGO, 2026-12-25)

Queried by term id with descendants (`goUsage=descendants`, taxa 9606, 10090, 10116), so the queries are
shown able to return positives (192, 7, 24 and 2203 hits).

- GO:0043236 laminin binding and descendants: mouse Itga7 carries it by IDA (PMID:1839357, PMID:1315319,
  PMID:16282198) and IMP (PMID:9004048); mouse Itga3 by IDA and IMP; mouse Itga6 by IPI; ITGB1 by IBA.
  Human ITGA7 has no laminin-binding row. The NEW row fills a gap that the mouse ortholog's curators
  filled from the same paper used here, with the same plain term (see the review round below).
- GO:0034677 integrin alpha7-beta1 complex: mouse Itga7 IPI (PMID:1839357) and IDA (PMID:18611855); ITGB1 IEA.
  Human ITGA7 has only the generic integrin complex.
- GO:0005927 muscle tendon junction: mouse Itga7 IDA (PMID:18611855). [source: PMID:18611855 "Cib2 colocalizes with the integrin alpha7B subunit at the sarcolemma and at the neuromuscular and myotendinous junctions."]
- GO:0042383 sarcolemma: the first 200 of 2203 hits did not include Itga7; the row rests on the
  localisation quotes, not on a comparator.

No NEW biological-process row is proposed. The muscle phenotype shows the gene is necessary for junction
maintenance; the work it does is adhesion, which is already annotated.

## 2026-12-25: reconciliation with the disease-mechanism entry (first exchange)

The paired session sent its pathograph and several papers this review had not read. What changed here:

- **X1/X2 specificity residues are mapped by mutagenesis.** [source: PMID:17618648 "distinct clusters of surface-exposed acidic residues located in different positions of the X1 and the X2 loops are responsible for the specific recognition of laminins"]. The first draft of the structure knowledge gap said the
  residues were unknown; it now says that what is missing is the structure of the complex. The paper's
  residue numbers (L205, Y208) were not mapped to the displayed sequence because the abstract does not say
  which sequence they are numbered on.
- **Hinge thiol switch placed.** [source: PMID:32164274 "we pinpoint one specific thiol-switch (Cys604-C610) and show its dominant role in binding activity and integrin conformation"]. UniProt records a disulfide at 681-687
  of the displayed precursor. 681 - 604 = 77 = 33 (signal peptide) + 44 (X1 segment), and likewise for 687,
  so the paper numbers the mature X2 chain. By the same arithmetic the uPA site "603RRQ605" of
  PMID:18940796 (UniProt site 647-648) is numbered on the X2 precursor (offset 44).
- **Neuromuscular junction added as a NEW location row** (GO:0031594, ISS). [source: PMID:8626012 "The alpha7A and alpha7B isoforms were confined to synaptic sites in adult muscle"]. It is not named in core_functions.
- **Regeneration.** [source: PMID:19074617 "alpha7 integrin-deficient muscle exhibited defective regeneration"], with
  delayed satellite cell activation. Injected laminin-111 [source: PMID:19074617 "restored myogenic repair and muscle regeneration in alpha7 integrin-null muscle to wild-type levels"], that is, without alpha-7. The defect is
  therefore downstream of a laminin-poor environment and does not show that alpha-7 does the work of
  satellite cell activation; no NEW process row is proposed. The description now mentions the phenotype.
- **Alternative mechanisms recorded as findings, not functions:** persistence of alpha5beta1D and
  fibronectin at alpha-7-deficient junctions (PMID:12588796); c-Raf-1/MAP kinase activation in null muscle
  (PMID:10488105, single study) and ERK activation in null vascular smooth muscle cells (PMID:17704212).
  Together with the overexpression result (PMID:16421207) these agree in direction (alpha-7 restrains MAPK
  activation) but none identifies an alpha-7-specific pathway.
- **Laminin alpha-2 after alpha-7 loss is contested** and is recorded as such on both sides: reduced or
  altered in PMID:16684813 and PMID:19074617, displaced from the junction in PMID:10616209, and reported
  unaltered in human biopsies by the disease session's reading of PMID:10371075 and PMID:36444867.
- Force transmission: [source: PMID:19729483 "Ultrastructural analysis revealed abnormal myotendinous junctions, and functional tests showed a ninefold reduction in endurance and 1.6-fold decrease in muscle strength in these mice."] (alpha-7/utrophin double null).
- Comparator for the neuromuscular junction row (QuickGO, GO:0031594 with descendants, mouse and rat, 551
  hits): mouse Itga7 IDA (PMID:18611855), Itga3 IDA and IMP (PMID:28386022), Itgb1 IDA (PMID:9415431).

## 2026-12-25: first review round on the pull request

Changes made in response to the automated review:

- The NEW molecular function row and both core functions now use GO:0043236 laminin binding, not the
  precomposed GO:0098638 laminin binding involved in cell-matrix adhesion. Cell-matrix adhesion is already
  asserted on three accepted rows, the mouse ortholog carries the plain term, and the adhesion context is
  what the module models (`projects/INVOLVED_IN_PRECOMPOSITION.md`). The family review and module follow.
- The row is `contributes_to` and the core functions use `contributes_to_molecular_function`, matching the
  accepted `contributes_to` laminin binding row on ITGB1: the activity is the heterodimer's.
- `cell adhesion` (IEA) is TOO_GENERAL, for the same reason as `membrane`.
- The three ISS location rows name mouse integrin alpha-7 (UniProtKB:Q61738); the muscle tendon junction row
  now cites the mouse study PMID:18611855, with the chicken study PMID:8282763 as supporting.
- The PMID:20563599 quote is the full sentence; the endodermal differentiation row says why REMOVE was not
  taken.
