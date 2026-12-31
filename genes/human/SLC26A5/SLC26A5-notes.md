# SLC26A5 (prestin, UniProtKB:P58743) — curation notes

Journal for the de-novo review of human SLC26A5, done as one half of a gene/disease
co-review (disease half: autosomal recessive nonsyndromic hearing loss 61,
MONDO:0013471, in dismech).

## 2026-12-25 — session log

### Data and search

- `just fetch-gene human SLC26A5`: 46 GOA rows, 5 GOA-cited papers.
- Deep research: falcon and perplexity are not configured in this environment
  (`Provider 'falcon' not available. Available: asta, openscientist, claude_code`).
  `just deep-research-asta` ran but returned an off-target retrieval (database and
  annotation-resource papers, nothing on prestin), so `SLC26A5-deep-research-asta.md`
  is kept verbatim as provider output and not used as evidence.
  `just deep-research-openscientist` was started at about 06:22 UTC and ended with
  `OpenScientist job cancelled: None` (provider side, well inside the 7200 s timeout), so
  there is no OpenScientist deep-research file. It was not re-run.
- OpenScientist hypothesis workflow: not run. The open questions about prestin's function
  (identity of the voltage sensor; whether the human protein keeps any anion exchange; why
  outer hair cells die without it) need electrophysiology, reconstitution or mouse
  genetics, not a sequence or structure analysis, and the one computational question that
  could be asked (is the anion site that of the exchangers?) is answered by the feature
  map in this folder.
- Gene-review checklist pilot (`rubrics/`): not filled for this review. A scripted fill
  was refused by the session's permission layer, and it was not done another way.
- Own literature search (PubMed, 2026-12-25). Queries and hit counts:
  - `prestin[Title] AND (motor protein OR electromotility) AND outer hair cell` — 186
  - `prestin AND (cryo-EM OR structure) AND (SLC26A5 OR prestin[Title])`, 2019 onwards — 30
  - `(SLC26A5 OR prestin) AND (DFNB61 OR mutation OR variant) AND hearing loss AND human` — 39
  - `prestin AND (bicarbonate OR antiporter OR anion transport OR oxalate OR formate OR sulfate transport)` — 229
  - `prestin AND (calmodulin OR spectrin OR MAP1S OR CFTR OR cardiac myocytes OR cholesterol OR "STAS domain" OR thyroid hormone ...)` — 70
  - author-restricted searches (Oliver D, Schaechinger, Mistrik, Bai JP, Navaratnam; Cheatham, Zuo, Dallos, Liberman) — 51
  About 215 records were cached under `publications/`; abstracts of ~90 were read, and
  full text where PMC supplies it (PMID:34390643, 36893263, 24710176, 39482536, 33951436
  and others). Several key papers are abstract-only in the cache (PMID:10821263,
  11423665, 12239568, 17442754, 22890707, 19383462, 21047933); claims taken from them
  are limited to what the abstract states.
- GO-CAMs: `gocams/index.tsv` has no row for P58743 or for mouse/rat prestin. The only
  prestin-family row is the *Drosophila* Prestin sulfate transporter in model
  `67369e7600004561` (PAPS biosynthesis), which is a different gene product and a
  genuine transporter. There is therefore no GO-CAM to review for this gene.

### What prestin is

Prestin is the voltage-driven motor of cochlear outer hair cells (OHCs).

- Discovery: cloned by subtractive hybridisation of gerbil OHC vs IHC cDNA; expression in
  kidney cells conferred voltage-induced shape changes and nonlinear capacitance (NLC)
  [source: PMID:10821263 "Voltage-induced shape changes can be elicited in cultured human kidney cells that express prestin."]
  [source: PMID:10821263 "We conclude that prestin is the motor protein of the cochlear outer hair cell."]
- Reciprocity (piezoelectric-like behaviour): rat prestin generates force up to at least
  20 kHz and its NLC shifts with membrane stretch
  [source: PMID:11274441 "rprestin generates mechanical force with constant amplitude and phase up to a stimulus frequency of at least 20 kHz"].
- Necessity in vivo: knockout mice lose OHC electromotility and 40-60 dB of sensitivity
  [source: PMID:12239568 "targeted deletion of prestin in mice results in loss of outer hair cell electromotility in vitro and a 40-60 dB loss of cochlear sensitivity in vivo, without disruption of mechano-electrical transduction in outer hair cells"];
  the V499G/Y501H knock-in, which keeps OHC mechanics and transduction normal but cripples
  the motor, has the same phenotype
  [source: PMID:18466744 "These animals have knockout-like behavior, demonstrating that prestin-based electromotility is required for cochlear amplification."].
- Human protein, directly: full-length human prestin (P58743-1) expressed in HEK293 cells
  shows NLC that salicylate reversibly blocks
  [source: PMID:34390643 "Cells transfected with this construct produced a robust NLC"]
  [source: PMID:34390643 "was reversibly inhibited by 10 mM salicylate (Figure 1A), thus demonstrating that this recombinant prestin recapitulates native prestin function"].

### Structure and mechanism

- Human prestin cryo-EM (7LGU 2.3 A with Cl-, 7LGW nanodisc, 7LH2 salicylate, 7LH3
  sulfate): domain-swapped homodimer
  [source: PMID:34390643 "Reconstructions of prestin from both conditions reveal a dimeric architecture with no other oligomeric state found during data"];
  14 membrane segments in a 7+7 inverted repeat split into a core (TM1-4, 8-11) and a gate
  (TM5-7, 12-14) domain; cytoplasmic N-terminus and C-terminal STAS domain form the dimer
  platform. Chloride sits in the central site between the N-termini of TM3 and TM10;
  salicylate occupies the same pocket
  [source: PMID:34390643 "the salicylate was fit into the oval shape of density that appeared in a similar position as the chloride anion in Pres-Cl"].
- Dolphin prestin in six states: the bound anion with its coordinating residues and helix
  dipoles acts as a dynamic voltage sensor; sensor rearrangements are coupled to
  area change at the protein-membrane interface
  [source: PMID:34695838 "Our data suggest that the bound anion together with its coordinating charged residues and helical dipole act as a dynamic voltage sensor."].
- Gerbil prestin: mutating the chloride site removes salicylate competition but keeps NLC,
  which argues against a purely extrinsic (anion) sensor
  [source: PMID:35022426 "Mutation of prestin's chloride binding site removes salicylate competition with anions while retaining the prestin characteristic displacement currents (Nonlinear Capacitance), undermining the extrinsic voltage sensor hypothesis for prestin function."].
- Elevator-like movement of the core (transport) domain against the gate (scaffold) domain
  underlies electromotility: the motor cycle reuses the first steps of an SLC26 transport cycle
  [source: PMID:37932294 "Our data demonstrate that prestin's piezoelectric dynamics recapitulate essential steps of a structurally conserved ion transport cycle."].
- HDX-MS: chloride binding folds the TM3/TM10 N-termini and shortens the electrostatic gap;
  not seen in the transporter SLC26A9
  [source: PMID:38054956 "These folding events upon anion binding are absent in SLC26A9, a non-electromotile transporter closely related to prestin."].
- Dimer interface matters for the motor
  [source: PMID:36266333 "Mutations at the dimeric interface severely diminished NLC, suggesting that stabilization of the gate domain facilitates core domain movement, thereby contributing to the expression of NLC."].
- 2026 MD plus a thiocyanate cryo-EM structure: an extracellular anion site exists, but in
  prestin the central site cannot be reached from outside, i.e. the transport cycle is not completed
  [source: PMID:42327119 "while in prestin, the intracellular site is not accessible from the extracellular side"].
- Note on residue naming: the human structure paper writes "N97" once for the chloride
  ligand; position 97 of P58743 is glutamine (Q97) and the same paper uses Q97 elsewhere.
  The feature map uses the sequence.

### The voltage-sensor question (contested)

- Extrinsic sensor: removing intracellular Cl-/HCO3- abolishes NLC and motility
  [source: PMID:11423665 "The results support a model in which anions act as extrinsic voltage sensors, which bind to the prestin molecule and thus trigger the conformational changes required for motility of OHCs."].
- Intrinsic sensor: charged transmembrane residues contribute unitary charge
  [source: PMID:19383462 "we distinguish 12 charged residues out of 22, residing within prestin's transmembrane regions, that contribute to unitary charge movement, i.e., voltage sensing"];
  chloride changes kinetics, not total sensor charge
  [source: PMID:27276272 "we find that chloride influences prestin kinetics, thereby controlling charge magnitude at any particular frequency of interrogation"].
- Current reading (my interpretation): a hybrid sensor — bound anion partially neutralises
  R399 and the helix dipoles; the remaining charge moves with the core domain. Not settled.

### Is prestin a transporter? (contested; decisive for the GO review)

- Non-mammalian orthologs are real exchangers; mammalian prestin gave no such current
  [source: PMID:17442754 "we show that these prestin orthologs, but not mammalian prestin, generate robust transport currents in the presence of the divalent anions sulfate or oxalate"].
- Across the vertebrate series transport and motor function are inversely related
  [source: PMID:21047933 "The platypus and gerbil prestins retained little transporter function compared with robust anion transport capacities in the zebrafish and chicken orthologs."].
- Counter-evidence: radiolabelled formate and oxalate uptake about twofold over vector in
  prestin-transfected cells
  [source: PMID:19383462 "The prestin-dependent uptake of both these anions was twofold that of cells transfected with vector alone, and comparable to SLC26a6, prestin's closest phylogenetic relative."];
  weak Cl-/HCO3- exchange by rat prestin measured with a pH probe
  [source: PMID:22890707 "These data therefore suggest that prestin can act as a weak Cl(-)/HCO(3)(-) antiporter"];
  uncoupled thiocyanate currents carried by a very small fraction of molecules
  [source: PMID:22063625 "suggesting that only a very small percentage of prestin molecules function as SCN(-) transporters under these conditions"],
  later shown not to use the transporter pathway
  [source: PMID:28422190 "This conductance is independent of the anion transporter mechanism."].
- Physiological test: the S396D knock-in, a change that abolishes anion transport in other
  SLC26 proteins, leaves cochlear function and OHC survival normal
  [source: PMID:36893263 "These observations suggest that mammalian prestin is specialized for mechanical amplification on a cycle-by-cycle basis, and that its weak anion transport function is a vestige of molecular evolution with minimal physiological contribution to mammalian hearing."].
- Fructose: one heterologous study reported hexose uptake by rat prestin (and by pendrin)
  [source: PMID:12938672 "We show both directly and indirectly that SLC26A5, rat prestin, takes up hexoses when expressed in several cell lines."];
  not followed up in OHCs.
- My verdict: transport is a residual in-vitro activity of a neofunctionalised transporter,
  not a function of mammalian prestin. Chloride/bicarbonate/oxalate/anion rows are
  over-annotations; sulfate rows are removed (explicit negative result in mammalian prestin,
  no positive one). This is the promiscuous-activity tier "real in vitro activity of
  unknown relevance" in `projects/ENZYME_SPECIFICITY.md`.

### A donor-side error found while tracing the oxalate rows

The human `GO:0019532 oxalate transport` IEA (Ensembl Compara) and the IBA at
PTN002624492 both draw on a rat annotation: UniProtKB:Q9EPH0 `oxalate transport`, IDA,
PMID:24710176 (assigned by UniProt). I read the full text. The paper uses two proteins
with different assays:
[source: PMID:24710176 "we considered the electromechanically active mammalian prestin (rat prestin, rPres) and a transport competent, non-mammalian orthologue (chicken prestin, cPres18)"].
Oxalate transport is measured on chicken prestin
[source: PMID:24710176 "In wild-type cPres, sulphate and oxalate are transported at similar rates"],
whereas for rat prestin oxalate is a competitor of chloride at the binding site
[source: PMID:24710176 "this inhibition by oxalate was strongly attenuated in the S398C mutant, indicating altered interaction with divalent anions"].
So the rat IDA belongs on chicken prestin (or, for rat, would be an anion-binding
statement). Recorded as a `source_defects` entry (WRONG_GENE_PRODUCT, UniProt GOA,
record Q9EPH0) on the human rows that inherit it.

### Location

- OHC lateral plasma membrane in mouse
  [source: PMID:12584604 "we observed mPrestin expression by immunofluorescence in the lateral membrane of mouse OHCs and found no detectable expression elsewhere in the organ of Corti"];
  whole basolateral surface, weaker at the basal pole, absent from cuticular plate and stereocilia
  [source: PMID:16709400 "We found that prestin labeling was located at the whole OHC basolateral wall, including the basal plasma membrane."]
  [source: PMID:16709400 "Prestin labeling was not found at the cuticular plate and stereocilia."];
  immunogold in rat
  [source: PMID:20525072 "The labelling was confined to the basolateral plasma membrane in hearing rats but declined towards the base of the cells below the nucleus."].
- Vestibular hair cells: cytoplasmic signal, no NLC
  [source: PMID:14553901 "in the VHCs, staining of varying intensity with anti-prestin antibodies was observed in the cytoplasm, but not in the lateral plasma membrane or in the stereociliary membrane"].
- The two human `lateral plasma membrane` IDA rows cite PMID:12584604 and PMID:14553901.
  Both abstracts describe mouse and rat tissue only. The term is right; the evidence code
  on the human protein looks like an ortholog transfer recorded as experimental. Full
  texts not read, so this is logged as a query (PROBABLE, CHECK), not a correction.
- Targeting: tyrosine motifs Y520 and Y667, AP1B-dependent basolateral sorting (MDCK model)
  [source: PMID:25596279 "Both Y520 and Y667 are important for basolateral targeting of prestin."].

### Partners and regulation

- Homo-oligomer: dimer by blue-native PAGE and cross-linking
  [source: PMID:18073211 "All tested SLC26s are assembled as dimers composed of two identical subunits."];
  subunits do not act independently (same paper). Freeze-fracture suggests tetramers in situ
  [source: PMID:20169529 "A comparison of the charge density with the number of IMPs suggests that prestin forms tetramers in the wild type"].
- Calmodulin: Ca2+-dependent binding to the STAS disordered loop shifts the operating voltage
  [source: PMID:24453323 "We found that CaM binds directly to the IDR in the C-terminal domain of prestin in a calcium-obligate manner."]
  [source: PMID:33667636 "We show that the interaction is calcium-dependent and that involves residues at the N-terminal end of the ... variable loop"].
  Rodent proteins only; not proposed as a human annotation (see suggested questions).
- MAP1S and VAPA raise surface expression (heterologous) [PMID:20418376] [PMID:20359505];
  CFTR co-immunoprecipitates and is lost from the OHC lateral membrane in prestin-null mice [PMID:20138822].
- MYH1 (the human IPI row): co-IP in HEK293T cells, and MYH1 raises prestin-dependent NLC
  [source: PMID:39482536 "Interestingly, co-IP using both MYC and FLAG beads revealed a strong physical interaction between prestin and MYH1."];
  the authors themselves say the directness is unclear
  [source: PMID:39482536 "While their direct interaction remains unclear, both prestin and MYH1 are likely regulated by actin cytoskeletal networks."].
- Spectrin: the mouse `spectrin binding` IDA (PMID:18796539) is the donor of the human IEA.
  The abstract says the opposite of direct binding
  [source: PMID:18796539 "Although betaV spectrin does not directly interact with prestin, we found that addition of lysates derived from mature auditory organs, but not from the brain or liver, enables betaV spectrin-prestin interaction."],
  and betaV spectrin was later found absent from OHCs with normal OHC function in the knockout
  [source: PMID:35864018 "Spnb5 mRNA is present in Type I and II spiral ganglion neurons, but undetectable in OHCs"].
  alphaII spectrin does matter for coupling charge movement to cell length change
  [source: PMID:41638427 "We find a significant auditory phenotype likely due to the novel disassociation of prestin's gating charge movement from OHC electromotility."]
  — a property of the cortical lattice as load path, not a prestin binding function.
- Membrane: cholesterol tunes the operating voltage and lateral organisation [PMID:17933870];
  N-glycans at N163/N166 affect self-association and trafficking, not NLC [PMID:19898896].
- Transcription: thyroid hormone/TRbeta drives prestin expression
  [source: PMID:11867734 "The data suggest TH as a first transcriptional regulator of the motor protein prestin and as a direct or indirect modulator of subcellular prestin distribution."];
  this is regulation of the gene, the source of several rat IEP "response to" rows.

### Evolution

- Motor function is a therian/mammalian specialisation of an ancestral exchanger; the
  11-residue motif (158-168 in human) confers motor-like function on zebrafish/chicken prestin
  [source: PMID:22399806 "the substitution of a span of 11 amino acid residues confers the electrogenic anion transporters of zebrafish and chicken prestins with motor-like function"].
- But chicken hair cells show a salicylate-sensitive, prestin-like force generator
  [source: PMID:23746629 "Our results imply that the first use of prestin as a motor protein occurred early in amniote evolution and was not a mammalian invention as is usually supposed."],
  so the PAINT `sensory perception of sound` node at Tetrapoda (PTN008527482) is defensible
  for amniotes; frog prestin has NLC without motility [PMID:23342145].
- Bioinformatics (this folder): the residues lining the anion site are identical in
  zebrafish prestin and nearly identical in SLC26A6 and SLC26A3, so the site is ancestral
  and the specialisation lies elsewhere.

### Human genetics relevant to GO (variants themselves are the dismech side's job)

- The human IMP row for `sensory perception of sound` cites PMID:12719379 (IVS2-2A>G).
  That variant's causal role was disputed: carrier frequency
  [source: PMID:16086836 "The IVS2-2A>G variant was found in a heterozygous state in 4 of 74 hearing impaired subjects of Hispanic, Caucasian or uncertain ethnicity and 4 of 150 Hispanic or Caucasian controls (p = 0.45)."],
  and the equivalent mouse allele hears normally
  [source: PMID:27232762 "Thus, the IVS2-2A>G mutation in the Slc26a5 gene is insufficient to cause hearing loss in mice."].
  The term is correct for the gene; the reference is weak support for it.
- Stronger human anchors: compound heterozygous p.W70X/p.R130S sisters [PMID:26824437];
  R130S slows motor kinetics [PMID:27041369] and causes hearing loss and progressive OHC
  loss in mice [PMID:38431907]; A100T and P119S reduce membrane expression, cut
  electromotility by 70-80% and cause congenital hearing loss with audiogenic seizures
  [source: PMID:40555520 "these missense variants do not deprive prestin of its fast motor function but significantly reduce membrane expression, leading to 70-80% reductions in OHC electromotility"].
- Dosage: about a third of normal sensor charge is enough for normal thresholds at 4-22 kHz
  [source: PMID:23029017 "as low as 26.7% Q(max), 34.0% charge density and 44.0% electromotility in OHCs were sufficient for wild-type-like hearing sensitivity in mice at 4-22 kHz"].

### Other claims not annotated

- Cardiomyocytes: one report that prestin amplifies actomyosin force
  [source: PMID:33951436 "an elastic element-the motor protein prestin (Slc26a5)-serves to amplify actin-myosin force generation in mouse and human cardiac myocytes"].
  Single study, not replicated; UniProt carries it "by similarity". Not proposed.
- Serum/perilymph prestin as an OHC-damage biomarker: not a function.

### GO terms checked (QuickGO, 2026-12-25)

- `GO:0170085 voltage-driven motor activity` exists, is not obsolete, names prestin in its
  definition, and has **no annotations** in any species.
- `GO:0099129 cochlear outer hair cell electromotile response` is annotated only to dolphin
  prestin (IDA, PMID:34695838), zebrafish prestin (IDA, PMID:17272340) and mouse/rat Ikzf2.
  Its ancestors include `GO:0070252 actin-mediated cell contraction` and `GO:0030048
  actin filament-based movement`; electromotility is membrane-motor driven and persists
  without ATP, so that parentage is wrong (recorded as a proposed ontology change).
- Comparator check for the two NEW rows: this is not a "everyone else has it" argument.
  Prestin is the entity that performs the step (it is the motor), and the only other
  annotated prestins carry the process term.

### Receipt for GO:0170085 (no local check can test this id)

The id is absent from the GO release (2026-07-26) behind the validation snapshot and from
OLS, so nothing in the pipeline verifies it. Response of
`https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0170085` on 2026-12-25
(fields copied from the JSON):

- `id`: GO:0170085; `isObsolete`: false; `aspect`: molecular_function; `usage`: Unrestricted
- `name`: voltage-driven motor activity
- `definition.text`: "A motor activity that detects and converts a change in transmembrane
  electrical potential directly into mechanical force or a conformational change, without
  coupling to ATP hydrolysis, ion transport, or a proton-motive force. As an example,
  mammalian prestin converts voltage changes into outer hair cell movement which is
  required for sound amplification in the hearing organ."
- `definition.xrefs`: PMID:12239568
- `synonyms`: electromechanical transducer activity (exact), voltage-sensitive motor
  activity (exact), electromotility activity (related)
- history: term, definition, synonyms and relation all "Added" on 2026-09-04; relation
  text "is a GO:0031992 (energy transducer activity)"
- `.../GO:0170085/paths/GO:0003674?relations=is_a`: GO:0170085 -> GO:0031992 -> GO:0060089
  -> GO:0003674
- OLS4 (`/api/ontologies/go/terms/...GO_0170085`): HTTP 404 on 2026-12-25; OLS serves GO
  release 2026-07-26.
- QuickGO annotation search for the term with descendants: 0 annotations.

### Receipts for the membrane-term relations (2026-12-25)

Raw results, three sources, so the direction can be re-checked later:

- QuickGO `/ontology/go/terms/GO:0016328/ancestors?relations=is_a,part_of`:
  `['GO:0016328', 'GO:0016020', 'GO:0110165', 'GO:0005575', 'GO:0005886', 'GO:0071944']`
  — lateral plasma membrane is not under GO:0016323.
- QuickGO `/ontology/go/terms/GO:0016323/ancestors?relations=is_a,part_of`:
  `['GO:0009925', 'GO:0045178', 'GO:0016020', 'GO:0098590', 'GO:0110165', 'GO:0005575', 'GO:0016323', 'GO:0005886', 'GO:0071944']`
  — basal plasma membrane GO:0009925 is among the ancestors of basolateral.
- QuickGO `/ontology/go/terms/GO:0016323/paths/GO:0009925?relations=is_a,part_of`:
  `[('GO:0016323', 'part_of', 'GO:0009925')]`
- QuickGO `/ontology/go/terms/GO:0016323/children`: none.
  `/ontology/go/terms/GO:0009925/children`:
  `[{'id': 'GO:0016323', 'name': 'basolateral plasma membrane', 'relation': 'part_of', 'hasChildren': False}]`
- OLS4 `hierarchicalParents` of GO:0016323: GO:0009925 basal plasma membrane, GO:0098590
  plasma membrane region; `parents` (is_a): GO:0098590 only. Of GO:0016328: GO:0005886
  plasma membrane, GO:0110165.
- Local GO snapshot (release 2026-07-26, `edge` table): GO:0016323 has
  `BFO:0000050 GO:0009925` and `rdfs:subClassOf GO:0098590`; GO:0009925 has
  `BFO:0000050 GO:0045178`; GO:0016328 has `BFO:0000050 GO:0005886`.

So GO does assert basolateral part_of basal. That direction contradicts GO's own
definitions (basolateral "includes the basal end and sides of the cell") and is recorded
as a proposed ontology change. The reviewer of the PR argued the edge must run the other
way; biologically that is right, and it is what GO should say, but it is not what GO says
today. The basolateral rows are now accepted on the localisation evidence alone and the
review no longer rests any decision on this edge.

Also checked on QuickGO the same day: GO:0042803 protein homodimerization activity is_a
GO:0042802 identical protein binding; GO:0099129 is_a GO:0070252 actin-mediated cell
contraction.

### Curation gaps (not knowledge gaps)

- Mouse prestin (Q99NH7) and rat prestin lack `GO:0170085` and `GO:0099129`; the mouse
  knockout and knock-in papers would support IMP rows there.
- Calmodulin binding by the STAS loop is unannotated in rodents.

### Co-review with the dismech session

- Sent: function brief (core function, GO ids, location, partners, contested points,
  variant mechanism classes, GOA rows judged wrong, feature-map location).
- Received: the DFNB61 pathograph (variants; reduced membrane abundance; loss of motor
  activity; loss of electromotility; loss of cochlear amplification; progressive outer
  hair cell degeneration), the ClinGen validity tier (Limited, 2022) and the statement
  that IVS2-2A>G is recorded as benign (about 1% in gnomAD with homozygotes; figures are
  the disease session's, not re-derived here).
- Where the disease side corrected this review:
  - Outer hair cell death. I had proposed loss of lateral-wall architecture as an
    untested candidate. It has been tested: motor-dead V499G/Y501H prestin, in the
    membrane and with normal cell stiffness, gives faster cell loss than the knockout
    [source: PMID:26682723 "Although 499 prestin OHCs were normal in stiffness and longer than OHCs lacking prestin, accelerated OHC death was unexpectedly observed relative to that documented in prestin knockout (KO) mice."],
    and the loss is Bak-independent
    [source: PMID:26682723 "Our results indicate that premature OHC loss in 499 prestin KI mice appears to be induced intrinsically in a Bak-independent manner."].
    Threshold shift precedes cell loss in the knockout
    [source: PMID:15207913 "Our results demonstrate that the absence of prestin, not hair-cell loss, is the primary cause of high-frequency hearing threshold elevation in prestin-/- and +/- mice."].
    Knowledge gap and suggested experiment rewritten.
  - Description softened from "cause" to "associated with ... in few families".
  - "Cochlear amplification" has no GO term; both sides used GO:0007605. Added as a
    proposed new term.
- Where this review corrected the disease side (sent as requests): qualify the apoptosis
  node with Bak-independence; cite the 499 knock-in for the electromotility node; R150 is
  not solvent-exposed in 7LGU (3.0 A from D342); call the exon-skipping product predicted
  non-functional. Its placements of R130 (contacts Y367, K409, T410) and S441 (packs on
  M225, L229) were confirmed with the feature map.
- Agreed: one molecular function (voltage-driven motor); GO:0099129 then GO:0007605;
  lateral wall of the outer hair cell; recessive loss of function with a steep dose
  threshold; anion transport not part of the disease mechanism.

## 2026-12-31 — merged with the cross-species pass (PR #10080)

The human review in this folder is the one from PR #9653, kept as it merged. A separate
pass, opened before #9653 merged and reconciled here, added reviews of the seven other
prestin orthologs and reassessed the family around them:

| Species | Review |
|---|---|
| mouse | `genes/mouse/Slc26a5/Slc26a5-ai-review.yaml` |
| rat | `genes/rat/Slc26a5/Slc26a5-ai-review.yaml` |
| gerbil (*Meriones unguiculatus*) | `genes/MERUN/SLC26A5/SLC26A5-ai-review.yaml` |
| bottlenose dolphin | `genes/TURTR/SLC26A5/SLC26A5-ai-review.yaml` |
| chicken | `genes/CHICK/SLC26A5/SLC26A5-ai-review.yaml` |
| zebrafish | `genes/DANRE/slc26a5/slc26a5-ai-review.yaml` |
| *Drosophila melanogaster* | `genes/DROME/Prestin/Prestin-ai-review.yaml` |

The two passes agree where they overlap, which is worth recording because they were
independent: both read mammalian prestin as a motor that has lost the ancestral sulfate
cargo, both reached GO:0170085 and the same release-lag problem with its id, and both
asked PAINT for an IRD at PTN000212082 (Mammalia) on the sulfate nodes. The 2026-12-25
QuickGO receipt above was re-checked on 2026-12-29 and returned the same fields; the
ortholog notes cite that re-check.

Two things the cross-species pass added:

- **The mammalian sulfate exception now covers five members, not one.** Mouse, rat, gerbil
  and dolphin prestin carry the same removal as human, so the family review's member
  exceptions name all five.
- **PANTHER's placement of SLC26A7 is wrong.** Node PTN002624492 joins the prestin
  subfamily to the SLC26A7-type subfamily and leaves teleost prestin outside. With 10
  tetrapod prestins, 5 teleost prestins and 6 SLC26A7 sequences that grouping scores 76.9
  log-likelihood units worse than the maximum-likelihood topology, in which all prestins
  form one clade with SLC26A6 as its sister. The oxalate assertion at that node therefore
  descends to a set that is not a clade; #9653 had read the node as SOUND. The family
  review now records it as WRONG_NODE, and says that the tree grouping is a PANTHER
  matter rather than a PAINT one.

The second analysis in `SLC26A5-bioinformatics/` (scripts/, results/, second half of
`RESULTS.md`) belongs to that pass: dimer geometry and membrane footprint across 22 SLC26
structures, a cross-clade residue scan over 196 prestin orthologs, and the likelihood
comparison above. The mouse and rat reviews quote it. The feature map from #9653 is
unchanged and is still the first half of `RESULTS.md`.
