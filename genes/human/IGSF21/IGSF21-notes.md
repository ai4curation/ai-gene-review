# IGSF21 (Immunoglobulin superfamily member 21, Q96ID5) research notes

## Summary

IGSF21 is a 467-residue precursor (51,835 Da by the SQ line of `IGSF21-uniprot.txt`) with a
cleaved signal peptide at 1..24, a mature chain annotated 25..467, two Ig-like domains
(Ig-like 1 at 25..132, Ig-like 2 at 344..429), four predicted N-glycosylation sites and one
disulfide (46..116). It has no transmembrane segment; the hydrophobic C-terminal stretch is a
GPI-anchor signal, and UniProt carries `Lipid-anchor, GPI-anchor` and the `GPI-anchor` keyword
(both `ECO:0000250|UniProtKB:Q7TNR6`, i.e. by similarity to mouse). PANTHER places it in
PTHR23277 "Nectin and Nectin-like" (`DR   PANTHER; PTHR23277:SF121; IMMUNOGLOBULIN SUPERFAMILY
MEMBER 21; 1.`); the family's cached representative-entry subset
(`interpro/panther/PTHR23277/PTHR23277-entries.csv`, 24 proteins across 5 of the family's 11
subfamilies) puts only three proteins in SF121 — human Q96ID5, mouse Q7TNR6 and rat M0RAS4 —
beside nectin-1/-3/-4, *Drosophila* Fasciclin-3 and poxvirus OPG185. The gene is
vertebrate-specific; HPA calls the human gene "Tissue enriched (brain)".

Biologically, IgSF21 is a postsynaptic organiser of inhibitory (GABAergic) synapses. Its Ig-like
1 domain binds the first LNS domain of presynaptic neurexin-2alpha in trans, selectively among
neurexins, and that engagement induces differentiation of GABAergic presynaptic terminals.

**Every one of the 17 human GOA rows is non-experimental.** They break down as 5 IBA
(GO_REF:0000033, two PANTHER nodes), 7 IEA (6 Ensembl-Compara transfers from mouse Q7TNR6 under
GO_REF:0000107, plus 1 combined-method row under GO_REF:0000120) and 5 ISS (GO_REF:0000024,
donor UniProtKB:Q7TNR6). They cover 9 distinct terms — 13 rows cellular_component, 4 rows
biological_process, **0 molecular_function**. There are no PMID-backed rows, no ND rows, no
Reactome TAS rows and no GO-CAM for this gene, so nothing was cached from GOA; both functional
papers cited below were fetched for this review. No byte-identical duplicate rows
(`sort | uniq -d` on the data rows returns nothing).

Per-term row counts on `IGSF21-goa.tsv`: GO:0042734 presynaptic membrane 3 rows; GO:0098839,
GO:0099550, GO:0045211, GO:0009897, GO:0060074, GO:0060077 2 rows each; GO:0005886 and
GO:0030054 1 row each (1+1+3+2+2+2+2+2+2 = 17).

## Key papers

Europe PMC `TITLE_ABS:"IgSF21" OR TITLE_ABS:"IGSF21"` returns 28 records (queried 2026-12-23).
Only three are about the gene itself; the rest are omics tables, GWAS loci and reviews.

- **PMID:28864826** (Tanabe et al. 2017, Nat Commun; `full_text_available: true`). The founding
  paper, all rodent. Isolated IgSF21 from a rat brain cDNA expression screen in a
  fibroblast–neuron artificial synapse assay. Structure and anchoring: "IgSF21 has two
  extracellular immunoglobulin-like domains (Ig1 and Ig2) and a putative C-terminal signal
  sequence for a glycosylphosphatidylinositol (GPI)-anchor modification but no transmembrane
  domain", and "IgSF21 is expressed on the cell surface but can be stripped from the surface
  using phosphatidylinositol-specific phospholipase C (PI-PLC), confirming that IgSF21 is a
  GPI-anchored protein". Selectivity: rat and mouse IgSF21 on HEK293 cells clustered VGAT but
  not VGLUT1 on contacting axons, "indicating that IgSF21 selectively induces inhibitory
  presynaptic differentiation"; it "also induced the uptake of an antibody directed against the
  synaptotagmin I luminal domain", so the induced terminals recycle vesicles; and "IgSF21 did
  not induce the accumulation of either gephyrin or PSD-95 in contacting dendrites", so it has
  no postsynaptic-inducing activity. Domain mapping: "These results demonstrate that the Ig1
  domain of IgSF21 is indispensable for synaptogenic activity whereas its Ig2 domain is
  secondarily responsible for the activity". Ligand: a crosslinking proteomics screen with
  IgSF21-Fc beads returned NRX2alpha and PTPsigma, but in cell-surface binding "IgSF21-Fc
  interacted only with NRX2α and not with any other NRX isoforms" (PTPsigma did not bind);
  "The binding of IgSF21-Fc with NRX2α is at high affinity" (Kd 21.0 nM on cells, written in the
  source with thin spaces); "The first LNS (laminin, neurexin and sex hormone-binding
  globulin-like) domain (LNS1) of NRX2α was necessary and sufficient for IgSF21-binding"; and
  "IgSF21-Fc-coated beads induced strong accumulation of HA-NRX2α in contacting transfected
  axons". Localisation: "IgSF21 is expressed in neurons but not in glia"; "Upon fractionation of
  mouse brains, IgSF21 protein is present in the synaptosome and postsynaptic density (PSD)
  fractions"; "IgSF21-HA predominantly targeted to dendrites but also to axons"; and
  "IgSF21-HA puncta on dendrites were associated significantly more with VGAT puncta than with
  VGLUT1 puncta". Loss of function (mouse gene trap): VGAT and gephyrin fall in cortical
  synaptosomes with excitatory proteins unchanged; VGAT immunoreactivity drops ~20% in CA1
  stratum radiatum while "no change in VGAT expression was detected in the stratum pyramidale";
  by EM "There was no difference in the number of symmetric or asymmetric synapses in the
  stratum pyramidale or stratum radiatum" — "This suggests that IgSF21 is dispensable for the
  formation of both inhibitory and excitatory synapses." — but dendritic inhibitory boutons have
  far fewer total and docked vesicles; "mIPSC frequency was significantly decreased" with
  amplitude and mEPSCs unchanged, so "these data indicate that IgSF21 regulates inhibitory
  synaptic transmission by controlling presynaptic function at inhibitory synapses"; and the
  mice show reduced prepulse inhibition.
- **PMID:38571813** (Chofflet et al. 2024, Front Mol Neurosci; `full_text_available: true`).
  **The one paper with human-protein experiments.** Methods: "Recombinant human His-tagged
  IgSF21 protein (R&D Systems; #10330-S2) was immobilized on carboxymethylated dextran CM5
  sensor chips"; "Binding kinetics of recombinant human Fc-tagged NRXN2α (analyte) over the
  IgSF21 (target) sensor chip was evaluated"; the pull-downs used "3 μg of human Nrxn2α-Fc (R&D
  Systems; #6636-NX), Nrxn1β-Fc (R&D Systems; #5268-NX), or Fc protein alone ... incubated with
  2.5 μg human IgSF21-His"; and "Purified human IgSF21-His (R&D Systems; #10330-S2) was
  purchased from R&D Systems." Results with those human proteins: "Nrxn2α-Fc, but not two
  negative control Fc proteins (Nrxn1β-Fc and Fc alone), pulled down IgSF21-His, revealing a
  direct protein interaction", and by SPR "Soluble Nrxn2α bound immobilized IgSF21 with low
  nanomolar concentration (KD = 5.7 nM)" / "IgSF21 binds Nrxn2α with nanomolar affinity (KD:
  5.67 nM)". In mouse brain, "we unambiguously identified Nrxn2α as the top binding partner for
  IgSF21" by IgSF21-Fc pull-down with MS, and "Anti-IgSF21 co-immunoprecipitated endogenous
  α-Nrxns". Functional dependence: IgSF21 on HEK293T cells induced VGAT only on wild-type and
  not on Nrxn2alpha-knockout mouse neurons. Interface: an AlphaFold2 model of the mouse Ig1/LNS1
  pair, validated by mutagenesis — "All of the IgSF21 molecules harboring mutations at the
  predicted binding interface failed to interact with Nrxn2α" with surface expression unchanged,
  and the same mutants lost synaptogenic activity. Compartment: "IgSF21 overexpression led to a
  significant increase in VGAT immunoreactivity on dendrites but not on somatic regions" (rat
  neurons), whereas Nlgn2 raised both. Pharmacology: JNK inhibition blocks the synaptogenic
  activity of both IgSF21 and Nlgn2; CaMKII and Src inhibition blocks only Nlgn2's.
  **Localisation, and the key negative for this review:** rat forebrain fractionation separating
  a Triton-soluble (presynaptic, synaptophysin) from a Triton-insoluble (postsynaptic, PSD-95)
  synaptosome fraction found that "both isoforms of IgSF21 were enriched in the Triton-insoluble
  synaptosome fraction but absent from the Triton-soluble fraction".
- **PMID:30470893** (Martinez-Ferre et al., Brain Struct Funct; `full_text_available: true`).
  Uses *Igsf21* only as a regional marker of the mouse thalamic mantle layer by in situ
  hybridisation: "Igsf21 was expressed in the posterior and dorsal thalamic nuclei", and in
  Fgf8-hypomorphic embryos "Igsf21 transcripts were reduced in Po and DL nuclei". This says
  nothing about what the protein does; it is cited here only because the Affinage record relies
  on it. Relevance LOW.

Other hits worth recording and not annotating: PMID:27607899 reports an association between
*IGSF21*–*KLHDC7A* polymorphisms and diabetic retinopathy in type 2 diabetes — a locus, not a
protein function. The rest of the Europe PMC set is expression-table and GWAS background.

## Evidence for and against each annotated term

- **GO:0005886 plasma membrane** (1 IBA row, node PTN002760328, 12 WITH/FROM entries including
  FB:FBgn0000636 Fas3, RGD:620791, UniProtKB:P15151, Q15223, Q96NY8, Q9NQS3, i.e. the broad
  nectin/fasciclin node). Independently true of this protein from its own sequence (signal
  peptide, no TM, C-terminal GPI signal) and from PI-PLC release of the rodent protein. Kept.
- **GO:0009897 external side of plasma membrane** (IEA Compara + ISS). Where a GPI anchor puts
  the mature chain. The mouse donor carries this term as a UniProt **IDA** from PMID:28864826.
  Kept.
- **GO:0030054 cell junction** (1 IBA row, nodes PTN002760328 + PTN002760362, `is_active_in`).
  True but uninformative: GO:0042734, GO:0045211, GO:0098839 and GO:0060077 are all descendants
  of GO:0030054 (checked in QuickGO) and all are asserted on this entry, one of them
  (GO:0098839) with the same `is_active_in` qualifier. TOO_GENERAL.
- **GO:0042734 presynaptic membrane** (3 rows: IBA, IEA Compara, ISS). **The weak claim on this
  entry.** All three trace to one mouse row — UniProt's `located_in` IDA on Q7TNR6 from
  PMID:28864826 — and the IBA node PTN002760362 lists MGI:MGI:2681842, i.e. mouse *Igsf21*
  itself, as a seed, so the phylogenetic row adds no evidence beyond that same mouse row. What
  the 2017 paper offers for a presynaptic location is the axonal targeting of an overexpressed
  HA-tagged construct ("IgSF21-HA predominantly targeted to dendrites but also to axons") and
  enrichment in a crude synaptosome fraction, which contains presynaptic terminals. The 2024
  paper from the same laboratory then fractionated rat forebrain specifically to resolve the two
  faces and found both isoforms "absent from the Triton-soluble fraction". The whole model also
  puts neurexin-2alpha, not IgSF21, on the presynaptic side. Marked over-annotated on all three
  rows, with source defects filed to UniProt, Ensembl and GO Central respectively.
  Worth noting as a pattern rather than a one-off: human NLGN2 (Q8NFZ4), the other selective
  inhibitory postsynaptic organiser, also carries GO:0042734 by UniProt ISS and IEA.
- **GO:0045211 postsynaptic membrane** (combined IEA GO_REF:0000120 + ISS). Best-supported
  location. Mouse Q7TNR6 carries it as a UniProt **EXP** row from PMID:28864826, rat M0RAS4 as a
  UniProt EXP row from the same paper, and the mouse row set also includes an ISO from rat.
  Kept. The GO_REF:0000120 route runs through `ARBA:ARBA00027496` and
  `UniProtKB-SubCell:SL-0219`, i.e. the entry's own by-similarity location keyword; this review
  keeps the row on the publication evidence, not the keyword.
- **GO:0098839 postsynaptic density membrane** (IBA + IEA Compara, both `is_active_in`). The
  mouse donor carries six SynGO rows for this term from PMID:28864826 (IDA ECO:0000314,
  ECO:0005589, ECO:0006042, ECO:0007695; IMP ECO:0006063; IEP ECO:0000279). Grounded in PSD-
  fraction enrichment and in the Triton-insoluble fraction of the 2024 paper. Kept.
  *Open precision question, not a verdict:* GO:0098839 sits under GO:0014069 postsynaptic
  density, and a biochemical whole-brain PSD fraction does not separate the excitatory PSD from
  the gephyrin-based inhibitory postsynaptic specialisation, which is where this protein works.
  GO:0099634 postsynaptic specialization membrane — which both comparators, NLGN2 (IBA, IEA) and
  SLITRK3 (SynGO IDA and IMP), carry — would be the safer parent. Recorded in
  `suggested_questions`; SynGO read the full text and is not overruled here.
- **GO:0060074 synapse maturation** (IEA Compara + ISS). Donor row is a UniProt **IMP** from
  PMID:28864826. The term's definition ("attains its fully functional state") is exactly the
  mouse phenotype: synapse counts unchanged, vesicle content and release probability reduced.
  Kept, core.
- **GO:0060077 inhibitory synapse** (IEA Compara + ISS). Donor row is a UniProt **IDA** from
  PMID:28864826. Kept.
- **GO:0099550 trans-synaptic signaling, modulating synaptic transmission** (IBA + IEA Compara).
  Donor carries SynGO **IMP** (ECO:0001225) and **IDA** (ECO:0006013) rows from PMID:28864826.
  This is the process term that best describes the mechanism. Kept, core.

### The ISS rows and the ISO question

All five ISS rows (GO:0045211, GO:0009897, GO:0042734, GO:0060074, GO:0060077) name
UniProtKB:Q7TNR6 in WITH/FROM, and **the donor carries every one of those five terms** (checked
in QuickGO 2026-12-23: EXP, IDA, IDA, IMP, IDA respectively). So ISO (ECO:0000266) would also
fit each of them. They are kept as ISS per the repo's settled convention: ECO:0000250 records a
curator's own inference from the similar protein's experimental data, and the repo does not
recode such rows. This is stated on each row rather than left implicit.

### Where the human entry stands against its functional comparators

Querying by term id with `goUsage=descendants` (and confirming each query returns a positive on
a gene known to carry the term) shows what the human entry lacks relative to the only two other
selective inhibitory postsynaptic organisers:

| term | human IGSF21 | human NLGN2 (Q8NFZ4) | human SLITRK3 (O94933) |
|---|---|---|---|
| GO:0042043 neurexin family protein binding | 0 rows | ISS, IEA, NAS | — |
| GO:0032228/GO:0032230 (GABAergic transmission) | 0 rows | GO:0032230 ISS, IEA | — |
| GO:0099560 synaptic membrane adhesion | 0 rows | — | IDA, IMP (SynGO) |
| GO:1905606 regulation of presynapse assembly | 0 rows | IEA | IDA, IMP (SynGO) |
| GO:0098982 GABA-ergic synapse | 0 rows | IEA | IBA, IDA, IMP |
| GO:0099634 postsynaptic specialization membrane | 0 rows | IBA, IEA | IDA, IMP |

Mouse Q7TNR6 carries none of these six either (0 rows each, descendants included). Two of the
six are proposed as NEW rows here; the other four are deliberately not, for the reasons below.

## What this review proposes, and what it declines

**Proposed (2 NEW rows).**

1. **GO:0042043 neurexin family protein binding, IPI, PMID:38571813,
   `supporting_entities: [UniProtKB:Q9P2S2]`.** The entry has no molecular-function row at all,
   and this is the activity everything else on the gene depends on. Uniquely for this gene, the
   evidence is human protein against human protein: commercial recombinant human IgSF21-His and
   human NRXN2alpha-Fc, a direct pull-down with Nrxn1beta-Fc and Fc as negative controls, and
   SPR giving KD 5.67 nM. Human NRXN2 alpha is UniProtKB:Q9P2S2 (`NRX2A_HUMAN`, "Neurexin-2";
   the beta form is P58401), verified against the EBI proteins API rather than assumed. The
   term is preferred to bare GO:0005515 protein binding, which repo policy rejects, and to
   GO:0098631 cell adhesion mediator activity (see the Affinage assessment below). Neither the
   human nor the mouse entry carries GO:0042043 or any descendant.
2. **GO:0032230 positive regulation of synaptic transmission, GABAergic, ISS, PMID:28864826,
   `supporting_entities: [UniProtKB:Q7TNR6]`.** Mouse loss of function lowers mIPSC frequency
   in CA1 pyramidal neurons with amplitude and mEPSCs unchanged, and lowers VGAT and gephyrin in
   synaptosomes; gain of function in rat neurons raises dendritic VGAT. The sign is therefore
   positive. GO:0032230 and GO:0032228 are siblings of GO:0099550 under GO:0050804 and
   GO:0099177, not ancestors or descendants of it (ancestry checked in QuickGO), so this is not
   redundant with the row already on the gene; GO:0099550 names the trans-synaptic mechanism,
   GO:0032230 the transmitter-specific outcome. Human NLGN2 carries GO:0032230 by ISS for the
   same kind of claim. The donor does not itself carry the term, which is why the row stays ISS
   rather than ISO, and the gap on the mouse orthologue is a curation gap worth reporting.

**Declined, with reasons (recorded so a later reviewer does not re-litigate them).**

- **GO:1905606 / GO:1905608 regulation of presynapse assembly.** The coculture assay reads like
  an IDA for this term, and both comparators carry it. But SynGO curated PMID:28864826 for mouse
  *Igsf21* in 2024 and chose GO:0099550 and GO:0098839, not a presynapse-assembly term; and the
  in vivo electron microscopy in the same paper found no change in the number of symmetric
  synapses. Reading those together, the absence looks like a curator decision rather than an
  oversight, and this review does not overturn it.
- **GO:0099560 synaptic membrane adhesion.** Plausible — a GPI-anchored postsynaptic protein
  holding a presynaptic transmembrane partner at 5.67 nM — but no adhesion assay (cell
  aggregation or equivalent) has been done for IgSF21, and SynGO declined this term too on the
  same paper. Left as a suggested experiment.
- **GO:0098982 GABA-ergic synapse.** Checked rather than assumed: GO:0098982 is **not** a
  descendant of GO:0060077 inhibitory synapse; the two are siblings under GO:0045202 synapse.
  It is, however, a descendant of GO:0030054 cell junction, which this entry carries, and
  CLAUDE.md's flat rule forbids proposing a term that is an ancestor or descendant of one the
  gene already holds. It belongs on this gene and is raised in `suggested_questions` instead.
- **GO:0098631 cell adhesion mediator activity** (the Affinage record's molecular grounding) —
  see below.
- **GO:0007156 homophilic cell adhesion via plasma membrane adhesion molecules.** Rat M0RAS4
  carries this by IBA from the nectin node; the human entry does not. It would be wrong here —
  IgSF21 binds neurexin-2alpha heterophilically and no homophilic interaction has been
  reported — so the human entry's escape from that propagation is worth noting, not fixing.

## Source defects filed

1. **UNIPROT, `UniProtKB:Q96ID5`, MISSING_STATEMENT / ADD, slot `FT:LIPID`, CONFIRMED.** The
   entry asserts a GPI anchor twice (`KW ... GPI-anchor` and `SUBCELLULAR LOCATION: Postsynaptic
   cell membrane {...}; Lipid-anchor, GPI-anchor`) but carries no `FT LIPID` GPI-anchor
   amidated-residue feature and no `FT PROPEP` for the removed C-terminal signal; `CHAIN
   25..467` runs to the end of the sequence, including the hydrophobic stretch that the GPI
   transamidase would cut off. The mouse and rat entries are the basis of the by-similarity
   claim, and the experimental basis is the PI-PLC release in PMID:28864826. The record is
   internally inconsistent as it stands, and the fix is to add the features (or to say why the
   site is unassigned), not to remove the keyword.
2. **UNIPROT, `UniProtKB:Q96ID5`, WRONG_TERM / CHECK, slot `GO_ID`, PROBABLE** — the GO:0042734
   ISS row.
3. **ENSEMBL, WRONG_TERM / CHECK, slot `GO_ID`, PROBABLE** — the GO:0042734 Ensembl-Compara row,
   same claim, same cause.
4. **GO_CENTRAL, WRONG_TERM / CHECK, slot `GO_ID`, PROBABLE** — the GO:0042734 IBA row at
   PTN002760362, whose seed list is mouse *Igsf21* itself.
   All three are hedged to CHECK rather than DELETE_ROW because the underlying mouse IDA rests
   on an observation (axonal targeting of the tagged construct) that is real; what is
   over-reached is the step from that to residence of the endogenous protein in the presynaptic
   membrane.
5. **AFFINAGE, `https://affinage.wi.mit.edu/api/gene/IGSF21`, WRONG_STATEMENT / CHECK, slot
   `molecular_activity`, PROBABLE** — see below.

## Assessment of the Affinage record

The mechanistic narrative is short (3 findings, 3 citations) but, read against the two primary
papers, substantially accurate: the postsynaptic placement, the selective organisation of
GABAergic synapses, the high-affinity neurexin-2alpha receptor–ligand relationship, the dendritic
over perisomatic preference, the JNK dependence and the CaMKII/Src independence, and the mouse
loss-of-function phenotype are all supported, and the thalamic finding is correctly labelled
"marks a regionalized thalamic expression domain" (an expression pattern, not a function) and
given Low confidence. Four things are wrong or thin, and all of them matter for curation:

1. **`molecular_activity: GO:0098631 cell adhesion mediator activity`.** Not demonstrated. No
   adhesion assay has been performed on IgSF21; what the literature shows is high-affinity
   heterophilic binding to one neurexin isoform and recruitment of that partner to contact
   sites. GO:0042043 neurexin family protein binding is the term the evidence supports, and it
   is what this review proposes. Filed as a source defect.
2. **`localization: GO:0005886 plasma membrane`** is true but stops two levels above what is
   known, and the record never mentions the GPI anchor — the single most distinctive structural
   fact about this protein, and the reason it has no cytoplasmic domain and therefore needs a
   co-receptor to signal. Recorded in the reference review rather than as a separate defect,
   since a coarse-but-true location is not a wrong statement.
3. **`pathway (Reactome): R-HSA-112316 Neuronal System`** is a top-level Reactome superpathway.
   Its cached entry, `reactome/R-HSA-112316.md`, holds only the summary — "This communication
   occurs across synapses, the functional connection between neurons." — with no participant
   list, so membership cannot be verified from this environment (reactome.org is blocked here)
   and nothing is asserted either way. Even if IGSF21 were a participant, an assignment at that
   level carries no mechanistic information. Not filed as a defect; recorded as unverifiable.
4. **"an identified binding interface"** overstates the 2024 paper, which reports a *predicted*
   (AlphaFold2) Ig1/LNS1 interface subsequently validated by mutagenesis, and says so itself
   ("a putative binding interface"). No experimental structure of IgSF21 or of the complex
   exists. Recorded in the reference review; the residue numbers in that model are mouse
   numbering (Q7TNR6, 468 aa) and are deliberately not transferred to the human sequence
   anywhere in this review.

## Open questions

- IgSF21 is GPI-anchored and has no cytoplasmic domain, yet its synaptogenic activity requires
  JNK. What transduces the signal on the postsynaptic side? No co-receptor is known.
- Why dendritic rather than perisomatic? The protein is present in both compartments, so the
  specificity must come from the partner side or from something local.
- Pre- versus postsynaptic: can the axonal pool of the tagged construct be reconciled with the
  absence of endogenous protein from the Triton-soluble fraction?
- Is the human protein GPI-anchored in human cells, and where is the anchor attached? Everything
  on the UniProt record is `ECO:0000250|UniProtKB:Q7TNR6`.
- Two Ig-like domains or three? The 2024 paper states that AlphaFold (AF-Q7TNR6-F1) and the
  authors' earlier work suggest Ig1–Ig3 for the long isoform, while UniProt annotates only
  Ig-like 1 and Ig-like 2 on Q96ID5.
- Does the human gene have the short isoform? Mouse and rat express a short form with a
  truncated inter-Ig linker whose synaptogenic activity is very weak; UniProt lists no
  alternative products for Q96ID5, only the second accession Q8NBR8 and a single sequence
  conflict at residue 369.
- Is NRXN2alpha the only ligand? PTPsigma was recovered in the IgSF21-Fc proteomics screen but
  did not bind in the cell-surface assay.

## Curation gaps (not knowledge gaps)

- Mouse Q7TNR6's interaction row for PMID:28864826 is bare GO:0005515 protein binding with
  UniProtKB:E9Q7X7 in WITH/FROM; GO:0042043 neurexin family protein binding would be the
  informative term, and the 2024 human SPR and pull-down data are not annotated anywhere.
- Mouse Q7TNR6 carries no GABAergic-transmission term despite the mIPSC data in the paper
  curators already read.
- No GO-CAM model represents the IgSF21–NRXN2alpha complex; `gocams/index.tsv` has no entry for
  this gene.
- `cache/go/terms.csv` in this checkout is stale (noted in earlier batches); every GO term and
  obsoletion status in this review was checked live against QuickGO's ontology service on
  2026-12-23, and all nine existing terms plus both proposed terms are current and not obsolete.

## Methods and environment notes

- PANTHER (`data.pantherdb.org`) is unreachable in this environment, so `just phylo` could not
  be run and no `IGSF21-phylo.yaml` exists; neither PTN002760328 nor PTN002760362 could be
  inspected. There is no `interpro/panther/PTHR23277/PTHR23277-paint.tsv`, so no PAINT extract
  is available for this family either — only the 24-protein representative-entry subset, which
  is a lead about family composition and not a PAINT export. The one IBA row this review marks
  over-annotated therefore carries no tree citation, and the resulting validator warning is
  expected.
- GOA, QuickGO ontology and annotation queries, Europe PMC and the EBI proteins API were all
  reachable; `rest.uniprot.org`, `current.geneontology.org` and `reactome.org` were not used.
- Ortholog identifiers used: mouse Q7TNR6 / MGI:MGI:2681842, rat M0RAS4. The rat RGD identifier
  that the mouse ISO row names (RGD:1310117) is rejected by QuickGO as a gene product, so the
  rat rows were read through M0RAS4 instead.
