# KCNJ6 (GIRK2 / Kir3.2, P48051) review notes

## 2026-11-26 session

### Deep research status

- `just deep-research-falcon human KCNJ6 --fallback perplexity-lite` failed for both providers
  (no Falcon/Edison or Perplexity credentials in this environment). No provider file was written.
- `just deep-research-openscientist human KCNJ6` was started as the replacement provider run.
- Because no provider deep research was available while reviewing, the literature search below was
  done by hand through PubMed (queries: "Keppen-Lubinsky syndrome", "KCNJ6 AND (variant OR
  mutation)", "GIRK2 AND (crystal structure OR cryo-EM)", "GIRK2/Kir3.2 AND (knockout OR weaver OR
  SNX27 OR sodium OR trisomy)", "GIRK AND insulin secretion", "KCNJ6 AND lipodystrophy",
  "GIRK2 AND adipocyte"). 43 papers were cached under `publications/`; full text was available for
  about a third. The two key disease papers are abstract-only in the cache; PMID:29852244 was read in
  full through PMC, PMID:25620207 could not be retrieved as full text.

### What the protein is

- Pore-forming subunit of G protein-gated inward rectifier K+ channels. Human Kir3.2 gives inward
  rectifier currents in oocytes alone or with Kir3.1 [source: PMID:10659995 "homomeric Kir3.2c and heteromeric Kir3.1/3.2c channels mediate, in our studies, inward currents with largest amplitude of any other Kir3.0 channel combinations"].
- G protein gating shown for the human islet clone [source: PMID:7592809 "co-injection of CIR plus GIRK2 along with M2 resulted in expression of carbachol-activated strong inwardly rectifying currents"].
  It is not a KATP subunit [source: PMID:7592809 "Activators of KATP channels failed to elicit currents in the presence or absence of co-expressed sulfonylurea receptor"], despite the cloning-era name
  KATP-2 [source: PMID:7796919 "cloning of the gene (KCNJ6) encoding a putative subunit of a human ATP-sensitive K-channel expressed in brain and beta-cells"].
- Structures (mouse GIRK2, numbering = human + 2): PIP2 couples the G-loop and inner-helix gates
  [source: PMID:21962516 "in the presence of PIP(2) the G loop gate and a second inner helix gate become coupled, so that both gates open"]; an intracellular Na+ site [source: PMID:21962516 "We also identify a strategically located Na(+) ion-binding site, which would allow intracellular Na(+) to modulate GIRK channel activity"]; four G beta-gamma bind between subunits [source: PMID:23739333 "Short-range atomic and long-range electrostatic interactions stabilize four βγ G-protein subunits at the interfaces between four K(+) channel subunits, inducing a pre-open state of the channel"]; PIP2
  docks the cytoplasmic domain [source: PMID:32844743 "In GIRK channels, they prepare the channel for activation by Gβγ"].
- Physiology: postsynaptic, not presynaptic, inhibition in hippocampus [source: PMID:9331358 "The outward currents evoked by agonists for GABA(B) receptors, 5HT1A receptors, and adenosine A1 receptors were essentially absent in mutant mice"]; GIRK2 homomers in nigral dopamine neurons
  [source: PMID:16339040 "this current was completely absent in neurons from GIRK2 knock-out mice"] [source: PMID:9920664 "The channels were localized specifically at the postsynaptic membrane on the dendrites of dopaminergic neurons"]; analgesia [source: PMID:12493843 "opioid, alpha adrenergic, muscarinic cholinergic, gamma-aminobutyric acid-B, and cannabinoid receptors are coupled with postsynaptic GIRK2 channels in vivo"]; islets [source: PMID:18523799 "GIRK channels are responsible for a major part of the electrical response to adrenaline in islet cells"].
- Trafficking: SNX27 binds the C-terminal PDZ motif [source: PMID:17828261 "associating with the C-terminal end of Kir3.3 and Kir3.2c (-ESKV)"]. The human canonical sequence ends in ESKV, so
  P48051 corresponds to the GIRK2c splice form. UniProt lists no alternative products for P48051;
  GIRK2a (shorter, no PDZ motif) is described in rodents [PMID:28487514].
- Loss of function in mouse: viable, normal cerebellum, seizures [source: PMID:9023358 "They also develop spontaneous seizures and are more susceptible to pharmacologically induced seizures using a gamma-aminobutyric acid antagonist"].

### Disease mechanism (carried into the dismech Keppen-Lubinsky entry)

- Variants: p.Thr152del (two individuals) and p.Gly154Ser [source: PMID:25620207 "de novo heterozygous mutations in KCNJ6 (GIRK2), which encodes an inwardly rectifying potassium channel"];
  p.Gly154Ser again with infantile spasms [PMID:41523402]; p.Gly154Cys, mild [PMID:36071510];
  p.Gly154Arg [PMID:34964963]; p.Leu171Arg, hyperkinetic movement disorder without lipodystrophy
  [PMID:29852244].
- Mechanism class: altered function (toxic gain of function with a dominant-negative component),
  not haploinsufficiency.
  - weaver G156S (= human G154S): [source: PMID:8630252 "the mutation leads to constitutive activation, loss of monovalent cation selectivity, and increased sensitivity to three channel blockers"];
    Na+ and Ca2+ permeable [PMID:8986828]; the null is not weaver-like [source: PMID:9023358 "the weaver phenotypes arise from a gain-of-function mutation of GIRK2"].
  - human G154C: [source: PMID:43080660 "loss of potassium selectivity, aberrant sodium permeation, and loss of inward rectification, indicating a severe gain-of-function phenotype"].
  - L171R (mouse L173R): constitutive non-selective current, Ca2+ entry, no G protein activation;
    heteromers silent [source: PMID:29852244 "Expression of a tandem dimer containing GIRK1 and GIRK2(p.Leu171Arg) did not lead to any currents, suggesting heterotetramers are not functional"].
  - human G154S: [source: PMID:35411015 "We observe mutation-induced loss of selectivity, changes in ion occupancy and altered filter geometry"] [source: PMID:35411015 "We further present a functional characterization of the human GIRK2G154S mutant validating our computational findings"].
  - T152del: assayed as mouse Kir3.2 T154del among the selectivity-loss mutants [source: PMID:34881429 "Kir3.2 G156S permeates Li+ better than Rb+ , while T154del or L173R of Kir3.2 and T158A of Kir3.4 permeate Rb+ better than Li+"]. That paper also reports a second, blocker-resistant
    Li+-permeable route specific to G156S.
  - No functional data were found for p.Gly154Arg; its mechanism is inferred from position (see
    bioinformatics results).
  - Heteromers: whether mutant subunits silence GIRK1-containing channels or are rescued by them
    depends on the study and stoichiometry (weaver rescued by GIRK1, PMID:10493734; tandem
    GIRK1-GIRK2 L171R silent, PMID:29852244). Treated here as a second consequence alongside the
    cation leak, not as the primary mechanism.
- Structural placement and ClinVar/gnomAD analysis: `KCNJ6-bioinformatics/RESULTS.md`.
- Open: why lipodystrophy? GIRK2 in AgRP neurons restrains adiposity in mice [PMID:37594983], which
  makes a neuroendocrine route plausible, but neither route has been tested for the human variants.
  Two OpenScientist hypothesis jobs were launched on (1) the gain-of-function mechanism and (2)
  adipose cell-autonomy; see `KCNJ6-hypotheses/`.

### Annotation decisions worth flagging

- 59 protein-binding IPI rows removed under the protein-binding policy (55 HuRI yeast two-hybrid
  hits, 4 co-immunoprecipitations from PMID:12297500).
- `potassium ion import across plasma membrane` (IBA): MODIFY to the non-directional
  `potassium ion transmembrane transport`, as for KCNJ11; family-level argument in
  `interpro/panther/PTHR11767/PTHR11767-review.yaml`.
- `voltage-gated potassium channel complex`: MODIFY to `inward rectifier potassium channel complex`.
- Golgi (HDA): first kept as non-core, then changed to UNDECIDED in review round 1 (see below); the
  cited screen itself emphasises plasma membrane.
- Curation gap, not a knowledge gap: human KCNJ6 lacks synaptic location rows that the mouse
  ortholog carries by IDA (presynaptic membrane, parallel fibre to Purkinje cell synapse); not added
  here. This is held to a stricter bar than the two ISS rows that were added: those name a specific
  source (mouse Kcnj6, P48542, knockout and crystal structure), whereas the postsynaptic immuno-EM
  (PMID:9920664) does not state its species in the cached abstract, so no source entity can be named
  for an ISS location row without reading the full text.
- UniProt note: the SUBUNIT text has a typo ("KCNJ5/GRIK4" for GIRK4). Recorded here only; it does
  not affect any annotation.

### 2026-11-28 addendum

- A companion session curating the dismech Keppen-Lubinsky entry sent its own variant-on-structure
  results. They agree with `KCNJ6-bioinformatics/RESULTS.md` (mouse = human + 2; T152 and G154 in
  the filter; L171 on M2, about 14.4 A from the axis, packing against the neighbouring pore helix
  and Y155) and with the gain-of-aberrant-function call. It cited PMID:35411015 and PMID:34881429,
  which were then checked in PubMed and added above; an earlier statement here that no functional
  data existed for T152del was wrong and has been corrected.
- The first OpenScientist runs (deep research and two hypothesis jobs) were lost when the session
  was interrupted and left no output; the hypothesis jobs were relaunched on 2026-11-28.
- GO-CAM reviews written for the two mouse models that contain Kcnj6
  (gomodel:62f58d8800006739 and gomodel:62f58d8800007392).

### 2026-11-28 review round 1 (automated reviewer on the PR)

- Golgi (HDA, PMID:16780588): changed KEEP_AS_NON_CORE to UNDECIDED. The paper's narrative says
  KCNJ6 "localized at the PM only"; the table the row rests on is not in the cache.
- DRD2 co-IP row: changed REMOVE to MODIFY with D2 dopamine receptor binding (GO:0031749, checked in
  QuickGO). The earlier reason wrongly said no more specific term existed. The three Kir3-subunit
  co-IP rows stay REMOVE.
- NEW ISS rows now carry `supporting_entities: UniProtKB:P48542`; the G beta-gamma binding row also
  quotes the UniProt by-similarity SUBUNIT statement.
- RESULTS.md now mentions the three ClinVar variants with conflicting classifications.

### 2026-11-28 OpenScientist hypothesis report (gain of function)

Report: `KCNJ6-hypotheses/core-function-keppen-lubinsky-syndrome-variants-of-human-kcnj6-girk2-in-the-selectivity-filter-p/openscientist.md`
(third launch; the first two died without output). The local bioinformatics results were not given
to it and the report does not quote them. It is an independent reading of largely the same public
evidence, not independent evidence.

- Verdict: "partially supported, and supported on its main clause" (toxic gain of function, not
  haploinsufficiency). It reproduces the +2 offset, L171 on M2 away from the pore, and the ClinVar
  pattern, and proposes the same two term changes made in this review (GO:0008076 to GO:1902937;
  GO:1990573 to a non-directional or export term).
- Adopted after checking the papers: Ca2+ permeability is not a general property of the variant
  channels. Weaver GIRK2 is Ca2+-impermeable in mammalian cells [source: PMID:10794678 "when recombinant GIRK2wv is expressed in mammalian cells it is impermeable to Ca(2+)"], and in weaver dopamine
  neurons Ca2+ enters indirectly [source: PMID:15240766 "they mediate membrane depolarization and an indirect Ca2+ influx through VGCC rather than via wvGIRK2 channels"]. Direct Ca2+ permeability is
  reported for L171R on heterologous expression [source: PMID:29852244 "lost K+ selectivity and gained Ca2+ permeability"] and for weaver in oocytes [source: PMID:8986828 "We also show that the wvGIRK2 channel is permeable to Ca2+"]. The difference may follow the expression system and not the
  variant; the L171R result has not been tested in native tissue. The review
  description was narrowed accordingly.
- Lead, not verified here: GTEx v8 median expression of KCNJ6 is reported as 0.025 TPM in
  subcutaneous adipose against about 8 TPM in cerebellum, which would favour a neurally relayed
  origin of the lipodystrophy over an adipose cell-autonomous one. The numbers were not re-derived
  locally, so the knowledge gap is left as written.
- Lead, not verified here: 15 pathogenic copy-number losses containing KCNJ6 with no
  Keppen-Lubinsky diagnosis, cited against haploinsufficiency.
- Lead for GO: the report says the definition of GO:0015467 attributes rectification to pore block
  "by a G protein"; not checked against the ontology here.
- Disagreement: the report states that T152del and G154S have no functional assay. PMID:35411015
  (human G154S) and PMID:34881429 (mouse T154del) do assay them; the report did not find these.

### 2026-11-29 OpenScientist hypothesis report (adipose cell-autonomy)

Report: `KCNJ6-hypotheses/core-function-kcnj6-girk2-is-expressed-and-functional-in-human-adipocytes-or-adipocyte-precursor/openscientist.md`.
The local bioinformatics results were not given to it and are not quoted in it.

- Verdict: "refuted". The hypothesis that Keppen-Lubinsky lipodystrophy arises cell-autonomously in
  adipose tissue is not supported.
- Leads, none re-derived locally:
  - KCNJ6 detected in 0.255% of adipocytes (185 of 72,582) in a human adipose single-cell census,
    against 12.58% of neuron-associated cells in the same tissue; bulk GTEx 0.025 TPM in subcutaneous
    adipose against 7.46 TPM in cerebellum.
  - IMPC Kcnj6 null homozygotes: no significant adipose or body-composition call (fat mass p=0.815),
    with behavioural calls dominating.
- Own reading: the expression argument is the relevant one. A toxic cation leak can only harm cells
  that express the channel, so near-absent adipocyte expression argues for a neurally relayed
  origin (hypothalamic or autonomic), in line with GIRK2 in AgRP neurons controlling adiposity in
  mice [source: PMID:37594983 "NPY/AgRP neuron-selective deletion of the GIRK2 subunit results in a persistently increased excitability of the NPY/AgRP neurons"]. The IMPC null result is weak evidence either way, because the disease
  alleles are gain of function and the null is not a model of them.
- Effect on the review: none yet. The knowledge gap (mechanism of the lipodystrophy) stands: the
  report narrows where to look but no experiment shows the route. If the expression figures are
  verified, the second suggested experiment should be reworded to test the neural route first.

### 2026-12-03 review round on the follow-up PR

- Description: the Ca2+ statement now attributes the difference to the expression system (oocytes
  versus mammalian cells and native neurons), not to the variant, and notes that the L171R
  case was reported without lipodystrophy [source: PMID:29852244 "similar to the Keppen-Lubinsky syndrome but without lipodystrophy"].
- Both OpenScientist reports are now `file:` references in the review, with findings and a
  `reference_review` (correctness UNVERIFIED, since their figures were not re-derived).
- Not done: pruning the 1.6 MB single-cell panel among the adipose report's artifacts. Provider
  artifacts are kept verbatim under the repository rule against hand-editing them.

### 2026-12-05 re-derivation of the expression and IMPC figures

- `KCNJ6-bioinformatics/expression_check.py` re-derives the GTEx bulk and IMPC figures that the
  OpenScientist adipose report cited. They reproduce: subcutaneous adipose 0.025 TPM against 8.31 TPM
  in cerebellar hemisphere; 213 IMPC parameters, 33 significant calls, none on fat or lean mass
  (fat mass p = 0.815). See RESULTS.md section 7.
- Adipose is at the all-tissue median for KCNJ6, so "adipose is low" really means "KCNJ6 is a brain
  and pituitary gene". Bulk data cannot exclude a rare expressing population.
- The single-cell figures were not checked and stay unverified.
- Effect on the review: the question and the second suggested experiment now put the neural route
  first; the knowledge gap stands. The dismech Keppen-Lubinsky entry (merged 2026-12-04) deliberately
  does not assert these figures; it could cite section 7 on a future touch.

### 2026-12-05 provider deep research (OpenScientist)

`just deep-research-openscientist human KCNJ6` completed (about 89 minutes) and wrote
`KCNJ6-deep-research-openscientist.md` with its artifacts. The file is provider content and is kept
verbatim. It arrived after the review was written, so it was read as a cross-check, not as a source
for the annotation decisions.

- Agreement: K+ as substrate, Gbeta-gamma and PIP2 gating, plasma membrane and extrasynaptic
  postsynaptic location, SNX27 sorting through the C-terminal PDZ ligand, and a dominant gain of
  function for every disease allele. No annotation action changes.
- Disagreement: it states "sustained depolarisation and Ca2+ loading" as the consequence of the leak
  without qualification. The review keeps the narrower statement by expression system
  [PMID:8986828, PMID:10794678, PMID:15240766].
- New to this review, not adopted as annotations: an acrosomal plasma membrane pool in mouse and boar
  sperm [source: PMID:22054410 "localized the GIRK2 K(+) containing channels to the acrosomal region of the sperm plasma membrane"], which is ortholog evidence; R7-RGS/Gbeta5 deactivation kinetics; Ts65Dn
  dosage data.
- Checked: PMID:42926686, PMID:41279669, PMID:39493862 and PMID:22054410 resolve in PubMed to the
  papers the report describes (the first two are bioRxiv preprints).
- Not checked: the report's paralog conservation analysis (14 Kir3 signature positions, 4 of them in
  M2, q = 0.038). The report itself flags that the result does not survive correction over all the
  regions it examined. One of those positions, L172, is next to the disease residue L171; that is an
  observation, not evidence about L171R.

### 2026-12-18 follow-ups (reviewer suggestions; reconciliation with the disease entry)

- The Ca2+ disagreement with the provider deep research is now a `finding_review` (DISPUTED) quoting
  PMID:10794678 and PMID:15240766; the lipodystrophy knowledge gap carries `provenance`; RESULTS.md
  section 7 states two limits of the data; PMID:22054410 is cached, and the acrosomal quote in the
  2026-12-05 entry matches its abstract.
- The curator of the Keppen-Lubinsky disease entry suggested promoting `GO:0031683` G-protein
  beta/gamma-subunit complex binding to a core function, because loss of G protein activation is
  shared by every disease allele assayed. Not adopted: the core molecular function `GO:0015467`
  already asserts gating by G beta-gamma, so a second core function on the binding term would restate
  it, and the term stays as its own annotation row.
- Adopted from the same exchange: the core function description now says that the G beta-gamma site
  and the selectivity filter are allosterically coupled [source: PMID:35411015 "This study identifies an allosteric connection between the SF and a crucial activator binding site"]. The publication cache was
  refreshed to full text for this; the experimental half of the claim is the Ba2+ block result on
  wild-type human GIRK2 [source: PMID:35411015 "In the presence of Gβγ, the affinity of block was about 2.5 times lower"], the other half is MD simulation.
