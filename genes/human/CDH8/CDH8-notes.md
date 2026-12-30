# CDH8 (UniProtKB:P55286, cadherin-8) — review notes

## Entry and architecture

- 799 aa precursor: signal peptide 1-29, propeptide 30-61 (cleaved on a pair of basic
  residues), mature chain 62-799, extracellular 62-621 with five cadherin repeats, one
  helical transmembrane segment 622-642, cytoplasmic 643-799
  [file:human/CDH8/CDH8-uniprot.txt, "TRANSMEM        622..642"]. Six predicted N-glycosylation
  sites. Type II ("atypical") classical cadherin: the EC1 adhesive interface of type II
  cadherins carries "two conserved tryptophan side chains that anchor each swapped strand,
  compared with one in type I cadherins" [PMID:16564015] (that study solved three type II
  ectodomains, not cadherin-8's; P55286 has no PDB cross-reference).
- UniProt curated summary: "Cadherins are calcium-dependent cell adhesion proteins. They
  preferentially interact with themselves in a homophilic manner in connecting cells";
  location "Cell membrane; Single-pass type I membrane protein"; tissue "Mainly expressed in
  brain. Found in certain nerve cell lines, such as retinoblasts, glioma cells and
  neuroblasts" [file:human/CDH8/CDH8-uniprot.txt]. The calcium statement in CC DOMAIN
  ("Three calcium ions are usually bound at the interface of each cadherin domain") carries
  ECO:0000250 (by similarity), i.e. it is not measured on CDH8.
- PANTHER: PTHR24027 (CADHERIN-23 family label), subfamily PTHR24027:SF273 CADHERIN-8. The
  repo's family entry list puts human P55286, mouse P97291 and rat O54800 in SF273, all
  799 aa [file:interpro/panther/PTHR24027/PTHR24027-entries.csv], i.e. human CDH8, mouse Cdh8
  and rat Cdh8 are one-to-one orthologs. (Representative-entry subset; a lead, not proof.)
- Human gene is on chromosome 16 (16q21); the "chromosome 8" mapping in PMID:9521872 is the
  mouse interspecific-backcross map position, not the human locus.

## Evidence on the HUMAN protein (the scarce part)

1. **PMID:10861224 (Shimoyama et al. 2000, Biochem J) — the only functional assay on human
   cadherin-8 found.** Eight human type-II classic cadherins, cadherin-8 among them, were
   expressed in mouse L fibroblasts (which have no endogenous cadherin) and assayed by
   long-term cell aggregation and by mixed cell aggregation. "Cell-cell binding activities of
   the eight human type-II classic cadherins, including the three new molecules, were
   evaluated by long-term cell-aggregation experiments using mouse L fibroblast clones
   transfected with the individual cadherins"; "all the type-II cadherins appeared to possess
   similar binding strength, which was virtually equivalent to that of E-cadherin"; and
   "cadherin-8 and -11 showed an indistinguishable binding specificity against other cadherin
   subclasses". So human cadherin-8 confers cell-cell aggregation on a non-adhesive cell
   (homophilic), and interacts completely with cadherin-11 (heterophilic). The abstract does
   not state whether aggregation was calcium-dependent.
2. **PMID:2059658 (Suzuki et al. 1991)** — the cloning paper behind the PINC TAS cell-adhesion
   row; human fetal brain/retina cDNAs, cadherin-4 to -11 identified; the author statement is
   that they "suggest that the new cadherins may play an important role in cell-cell
   interactions within the central nervous system". No assay; it is a legitimate TAS basis but
   nothing more specific than cell adhesion.
3. **PMID:20972252 (Pagnamenta et al. 2011)** — two families with rare 16q21 microdeletions
   whose only disrupted gene is CDH8, co-segregating with autism and learning disability; no
   CNV disrupting CDH8 in 5023 controls; both CDH8 isoforms expressed in 9-week human embryonic
   cortex. Human genetics + expression, not a function.
4. **PMID:12209956 (Blaschke et al. 2002)** — cadherin-8 detected by RT-PCR, immunofluorescence
   and ISH in 4/16 human renal cell carcinoma lines and matching biopsies, and in normal human
   kidney only during early development. Expression only.
5. **PMID:21389276 (Kher et al. 2011)** — CDH8 found expressed in human ADPKD cystic epithelia;
   ectopic cadherin 8 (adenoviral or Flag-tagged) in human HK-2 3D tubule cultures was
   "sufficient to cause the morphogenic pattern of cyst formation", while Flag-N-cadherin was
   not. Gain-of-function in a tissue that does not normally express it; the cached text does
   not state the species of the construct.
6. UniProt PE 1 (protein-level evidence, "Proteomics identification") — existence, not function.

No human knockout/knockdown, no human structure (the UniProt entry has no PDB cross-reference),
no measured calcium binding, no measured affinity.

## Evidence on rodent (and one chicken) orthologs

- **PMID:9521872 (Kido et al. 1998, Genomics) — rat Cdh8.** The complete form expressed in L
  cells "was located at the cell periphery, mainly at the cell-cell contact sites"; the
  transfectants "showed weak cell adhesion activity"; it "coprecipitated with beta-catenin,
  but did not immunoprecipitate well with alpha-catenin or gamma-catenin"; and, atypically for
  a classical cadherin, "Ca2+ did not protect cadherin-8 from digestion, in contrast to the
  classic cadherins". A second, truncated transcript ending near EC5, lacking the
  transmembrane and cytoplasmic domains, was obtained from rat and also from a human cDNA
  library (a putative soluble form; not a UniProt isoform of P55286). Three chicken Cdh8
  isoforms, two of them soluble, were later described [PMID:18336799].
- **PMID:18682221 (Miloushev et al. 2008, Structure) — mouse Cdh8 EC1 by NMR.** "NMR
  spectroscopic evidence demonstrates that open monomer, closed monomer, and A*strand-swapped
  dimer states of the Type II cadherin-8 EC1 domain (8ec1) are in equilibrium in solution".
  This is the IntAct IPI behind mouse Cdh8's identical-protein-binding row, and it shows the
  strand-swapped homodimer directly.
- **PMID:18064706 (Bekirov et al. 2008, Hippocampus) — rat.** Cadherin-8 function-blocking
  reagents in organotypic hippocampal slices disturb mossy fibre fasciculation and targeting
  (N-cadherin instead shapes CA3 dendrites); both are needed for normal presynaptic terminal
  numbers. Dissociated granule cells "adhere and extend axons on cadherin-8 substrates" but
  growth is not enhanced as on N-cadherin. "Both cadherin-8 and N-cadherin can efficiently pull
  down b-catenin from DG lysates" (P6 rat dentate gyrus) — the second independent line for
  beta-catenin binding.
- **PMID:25158904 (Friedman et al. 2015, J Comp Neurol) — mouse and rat.** Cdh8 mRNA/protein
  peak at P10 in prefrontal cortex and striatum; postembedding immunogold on P30 mouse dorsal
  striatum: "clusters of Cdh8 immunogold particles were concentrated within active zones on
  pre- and postsynaptic membranes at asymmetric synaptic junctions, consistent with homophilic
  binding across synaptic clefts", with gold also "within presynaptic terminals along
  membrane-bound vesicles"; "qualitative observations suggested that Cdh8 was not localized to
  symmetric (inhibitory) synapses". shRNA in rat cortical neurons: "Cdh8 knockdown
  significantly increased the total number of dendritic branches per neuron", with shorter
  segments and dendrites that loop back on themselves (self-avoidance failure). Mouse Cdh8
  transfected into L cells shows "immunolocalization at cellular junctions formed along apposed
  cell-membranes".
- **PMID:17392463 (Suzuki et al. 2007, J Neurosci) — mouse Cdh8 knockout.** cad8 is expressed
  by dorsal-horn and TRPM8+ DRG neurons, "cad8 protein was localized around the synaptic
  junctions formed between them"; menthol-evoked slow mEPSC facilitation is abolished and cold
  sensitivity reduced in cad8-/- mice. This paper is the source of MGI's IDA synaptic cleft and
  axon terminus rows on mouse Cdh8, which Ensembl Compara projects to human CDH8, and (almost
  certainly) of the single mouse seed behind the two PAINT rows at node PTN002771887: mouse
  Cdh8 (P97291) is the only mouse gene product in GOA with an IDA synaptic-cleft row from
  PMID:17392463 (QuickGO, 2026-12-19). MGI is not reachable here, so MGI:MGI:107434 could not
  be resolved to a symbol directly.
- **PMID:25126785 (Duan et al. 2014, Cell) — mouse retina.** cdh8 and cdh9 are each expressed by
  one of two bipolar interneuron types feeding the direction-selective circuit; loss- and
  gain-of-function give distinct defects in visually evoked responses. Source of SynGO's
  regulation-of-synapse-organization rows on mouse Cdh8.
- **PMID:34135003 (Frei et al. 2021, eNeuro) — mouse.** Co-IP from P14 forebrain: "Cadherin-8
  binds to cadherin-11, β-catenin, and neuroligin-1, whereas cadherin-11 binds to cadherin-8
  and β-catenin, but not neuroligin-1"; reciprocal co-IP of overexpressed Cdh8-myc and
  Nlgn1-HA in N2a cells; dSTORM on hippocampal neurons: "cadherin-8 localizes to excitatory
  synapses but to a lesser extent than neuroligin-1". Cdh8 protein rises from P1, peaks P7-P14.
  CDH8 mRNA is up in autism-derived iPSC cortical NPCs and organoids (human, expression only).
- **PMID:33060832 (Hiraga et al. 2020, Commun Biol) — mouse CRISPR KOs.**
  Single Cdh6, Cdh8 or Cdh11 KO has no obvious CNS phenotype. In Cdh6/8 DKO "the Pax6
  expression limit turned to be fuzzy and intermingled with 100% penetrance" at the
  forebrain/midbrain boundary, showing the two opposing expression domains "are indeed necessary
  for compartmentalization by conferring selective adhesiveness to cells in each compartment
  unit". Cdh6/8/11 TKO, Cdh6/8 and Cdh8/11 DKO give exencephaly; in the Cdh8/11 DKO midbrain
  "those neuroepithelial cells express both Cdh8 and Cdh11 lost their original adhesive code at
  the dorsal Mb, increasing the fluidity along the D-V axis", with a less-constricted apical
  actin meshwork and ventral spreading. So the cell-movement phenotype of losing Cdh8 is
  *increased* drift, i.e. Cdh8-based adhesion restrains movement; nothing shows Cdh8 driving
  migration.
- **PMID:30315415 (Memi et al. 2019, Brain Struct Funct) — mouse.** Cdh8 marks ~half of the
  intermediate-zone interneuron stream and the subpallial germinal zones; Cdh8-null embryos have
  more cortical interneurons, blocking Cdh8 raises and overexpression lowers proliferation. A
  proliferation effect in the migratory stream, not a migration defect.
- **PMID:37854688 (Mesías et al. 2023, iScience) — mouse conditional KO.** Deleting Cdh8 from
  prefrontal corticostriatal neurons diminishes PFC axon targeting in dorsal striatum, reduces
  spontaneous glutamatergic activity and impairs action-outcome learning. PMID:36993639 is the
  bioRxiv preprint of this same study, not a second paper.
- Wider context: TBR1 routes through Cdh8 for amygdalar projections and for laminar restriction
  of a retinal ganglion cell type [PMID:24441682, PMID:29632360 — not read here, taken from the
  Affinage file]; a PA-tag knock-in shows Cdh8 protein accumulating along axon tracts beyond the
  mRNA domain [PMID:41277071].

## Annotation-by-annotation reasoning

PANTHER (data.pantherdb.org) is blocked here, so `just phylo` could not be run and no
`CDH8-phylo.yaml` exists. The repo's locally cached PAINT export
`interpro/panther/PTHR24027/PTHR24027-paint.tsv` does give, for each IBA row, the node and its
IBD seeds, and was used as a lead:

| node | taxon | terms | seeds |
|---|---|---|---|
| PTN000616280 | taxon:33213 (Bilateria) | GO:0005912, GO:0000902, GO:0007043, GO:0016339, GO:0034332, GO:0044331 | mouse/human/chicken/zebrafish type I cadherins (Cdh1, Cdh2, Cdh3, Cdh5 …) |
| PTN008601603 | not recorded | GO:0008013, GO:0016342, GO:0045296, GO:0016477, GO:0098609 | type I cadherins plus CDH13, CDH24, CDH26, chicken CDH7, DCHS1 |
| PTN002771887 | taxon:117571 (Euteleostomi) | GO:0043083, GO:0043679 | one mouse gene, MGI:MGI:107434 |

- The two synaptic-location IBAs sit at a narrow vertebrate node seeded by a single mouse gene
  whose claims coincide exactly with mouse Cdh8's own IDA rows; they are, in effect, ortholog
  transfers of this gene's own data and are accepted.
- The adhesion, junction and catenin IBAs sit at deep cadherin nodes seeded by type I cadherins.
  For CDH8 the adhesion claims hold on its own data; the *epithelial* framing of
  GO:0005912 adherens junction ("composed of the epithelial cadherin-catenin complex"),
  GO:0034332 and GO:0016342 catenin complex ("alpha-, beta- and gamma-catenin … uvomorulin/
  E-cadherin") goes beyond what CDH8 has been shown to do: it binds beta-catenin but not
  alpha- or gamma-catenin well (rat), and the junctions it is actually found in are synaptic.
  These rows are kept as non-core rather than overruled — a classical type II cadherin at
  cell-cell contacts is not the CELSR2 case, where an atypical cadherin was absent from
  cadherin junctions.
- GO:0016339 calcium-dependent cell-cell adhesion is kept as non-core: the adhesion is real,
  but calcium dependence has never been tested for cadherin-8 and the one biochemical probe
  (trypsin protection, rat) was negative, so the homophilic term carries the core claim.
- GO:0016477 cell migration is kept as non-core with the sign stated: the only cell-movement
  data are the rodent DKO fluidity/spreading phenotypes, in which losing Cdh8 *increases*
  movement.
- GO:0044331 is obsolete as of 2026-11-10 (QuickGO; replaced_by GO:0098609, with the comment
  that "The reason for obsoletion is that this term classifies adhesion by the molecule that
  mediates it"). It is modified to GO:0007156, a descendant of the replacement that keeps the
  homophilic mode this gene's own data show; the cadherin-mediated half goes to the NEW
  molecular function.
- Reactome: both TAS rows cite cached events. R-HSA-419001 is the trans-dimerization event
  ("Classical cadherins are Ca2+-dependent, homophilic adhesion molecules that link adjacent
  cells") and R-HSA-419002 the cadherin-catenin interaction; both place the cadherin in the
  plasma membrane and are sound for the location they assert. R-HSA-418990 (Adherens junctions
  interactions, the parent pathway listed in UniProt) is also cached but is not cited by a GOA
  row.
- NEW: GO:0098632 cell-cell adhesion mediator activity (IDA, PMID:10861224). GOA gives CDH8 only
  binding terms; the activity itself — conferring cell-cell adhesion on a cell that has none —
  is what the human L-cell aggregation assay measured. GO:0098632 is not in GOA under any code.
  It is a part_of descendant of the BP terms GO:0007155/GO:0098609 that the gene carries, but it
  is the molecular-function counterpart of those processes, not a redundant refinement of them
  (the same pairing the CELSR2 review used).

## Open questions

- Is cadherin-8-mediated adhesion calcium-dependent? The trypsin-protection negative in rat
  (PMID:9521872) is the only direct test and is at odds with the InterPro calcium-binding
  mapping and with the type II consensus.
- Does CDH8 assemble a full catenin complex (alpha/gamma as well as beta) in neurons?
- Is the EC5-truncated, secreted form seen in rat, chicken and a human cDNA library a real human
  product? It is not among P55286's isoforms, so no isoform rows were written.
- Does human CDH8 bind CDH11 and NLGN1 as the mouse proteins do? Both are mouse co-IP results;
  the CDH8-CDH11 pairing also has human cell-aggregation support (PMID:10861224).

## Verdict summary (27 GOA rows + 1 new)

| action | rows |
|---|---|
| ACCEPT (14) | plasma membrane x3 (IEA + two Reactome TAS), homophilic cell-cell adhesion, beta-catenin binding, identical protein binding, cadherin binding, synaptic cleft x2, axon terminus x2, regulation of synapse organization, synaptic membrane, glutamatergic synapse |
| KEEP_AS_NON_CORE (8) | cell morphogenesis, calcium ion binding, adherens junction, cell-cell junction assembly, calcium-dependent cell-cell adhesion, catenin complex, cell migration, adherens junction organization |
| TOO_GENERAL (4) | cell adhesion x2 (InterPro IEA and PINC TAS), membrane, cell-cell adhesion |
| MODIFY (1) | obsolete GO:0044331 -> GO:0007156 homophilic cell-cell adhesion |
| NEW (1) | GO:0098632 cell-cell adhesion mediator activity, IDA, PMID:10861224 |

No row was removed or marked over-annotated, so no propagation_review with a root cause of bad
propagation was needed; the only propagation_review is on the obsoleted term, recorded as a
TERM_SCOPING_PROBLEM. One source defect was filed, a SUSPECTED CHECK query to GO_Central asking
whether the catenin complex IBD at node PTN008601603 is meant to cover a cadherin that recruits
beta-catenin but not alpha- or gamma-catenin.

Defects recorded against the Affinage record in `references[].reference_review`: every dated
finding is rodent or chicken while the record is headed "for CDH8 (human)"; the two
human-protein sources (PMID:10861224, PMID:2059658) and the beta-catenin and EC1-dimer work are
missing; the PMID:41277071 row extrapolates a Cdh6/Cdh11 observation to Cdh8 in its own text;
PMID:36993639 is the preprint of PMID:37854688 but is cited as a separate iScience paper; and the
grounding names GO:0098631 where the cell-cell child GO:0098632 fits a cadherin, with CDH6 and
CDH11 listed as "partners" beside NLGN1, mixing genetic and physical interaction.

Not written: `history/genes/human/CDH8/` has no session record, because this pass was limited to
the gene folder; whoever opens the PR should scaffold one with `just new-history` and record the
28 rows reviewed, the MODIFY of the obsoleted term, the NEW GO:0098632 IDA row and the GO_Central
catenin-complex query.

## Independent review fixes

Applied 2026-12-19 after an independent review of this batch.

- **GO:0043083 synaptic cleft (IBA, PTN002771887) — reason reworded.** The reason said "mouse
  Cdh8 is the only mouse gene product in GOA with an IDA synaptic-cleft row", dropping the
  "from PMID:17392463" qualifier that the note above (line ~103) carries. The unqualified claim
  is false. Checked in QuickGO on 2026-12-19: GO:0043083 exact-term, taxon 10090, evidence
  ECO:0000314 with descendant codes returns **39 rows over 20 gene products** (Adgrb3, C1ql1-3,
  Cbln1-4, Cdh8, Egflam, Lama2/4/5, Lamb2, Lamc1, Lgi1, Lrit1, Nxph1, Prss12, Q3U595); at strict
  ECO:0000314 it is 7 rows over 7 gene products. Those 39 rows cite 14 distinct references and
  **only Cdh8's cites PMID:17392463**, which is what identifies the seed. Mouse Cdh8 (P97291)
  also carries the node's other term, GO:0043679 axon terminus, by IDA from that same paper. The
  reason now states the 39/20 figures and rests the seed identification on the reference, not on
  scarcity of the term. Verdict (ACCEPT) and seed identification unchanged; the PMID:17392463
  `reference_review` needed no change.
