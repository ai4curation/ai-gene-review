# RPS4 (Arabidopsis thaliana, At5g45250, UniProt Q9XGM3) — curation notes

Curated for the plant biosensor cohort (`projects/BIOSENSORS.md`, issue #3964), which lists
RPS4 among the NLR genes worth reviewing because an engineered immune-receptor biosensor is
only as reliable as the receptor chassis it borrows.

## Provenance of this file

`just deep-research ARATH RPS4 --provider perplexity` could not be run in this environment:
no provider API key is available (the recipe failed after its 600 s timeout with no output).
Per `CLAUDE.md` these notes are therefore hand-written and named `-notes.md`, **not**
`-deep-research-*.md`. All claims below carry a PMID plus the verbatim text they rest on, so a
later provider run can be compared against them rather than merged into them.

## Identity

- TIR-NB-LRR (TNL) class intracellular immune receptor, 1217 aa, encoded at At5g45250
  [source: PMID:10571887 "RPS4 encodes a predicted protein of 1217 amino acids that contains an N-terminus with homology to the intracellular domains of the Drosophila Toll protein and the mammalian interleukin-1 receptor (TIR domain), a tripartite nucleotide-binding site (NBS), and leucine-rich repeats (LRR)."].
- Domain layout from the UniProt record (Q9XGM3): TIR 14–175, NB-ARC 211–472, eleven LRR
  repeats 581–887, a C-JID/WHD C-terminal region, and a bipartite NLS at 1170–1177. No
  transmembrane segment and no signal peptide are annotated; the protein is a soluble,
  cytosolically synthesised receptor.
- The RPS4 locus was defined genetically before the gene was cloned: *P. syringae* pv. *pisi*
  `avrRps4` was cloned and the resistance locus mapped to chromosome 5 in 1996
  [source: PMID:8589423 "This disease resistance locus, RPS4, was mapped to chromosome 5 between the molecular markers sAT2105 and KG-8."]. This matters for reading the GOA row that cites
  PMID:8589423 with an IDA code (see below).

## Core biology

### A paired receptor, not a solo sensor

RPS4 works as an obligate heterodimer with RRS1, a TNL carrying an integrated C-terminal WRKY
transcription-factor domain. The pair co-confers recognition of at least two unrelated
bacterial effectors:

- Physical association and the TIR/TIR interface
  [source: PMID:24744375 "We show that RPS4 and RRS1 physically associate."] [source: PMID:24744375 "We show that TIR domain heterodimerization is required to form a functional RRS1/RPS4 effector recognition complex."].
- Division of labour inside the pair: RRS1 senses, RPS4 signals, and RRS1's TIR holds RPS4's
  TIR off until an effector is detected
  [source: PMID:24744375 "The RPS4 TIR domain activates effector-independent defense, which is inhibited by the RRS1 TIR domain through the heterodimerization interface. Thus, RPS4 and RRS1 function as a receptor complex in which the two components play distinct roles in recognition and signaling."].
- The sensing half is the integrated WRKY decoy, which the effectors modify
  [source: PMID:26000484 "The Arabidopsis RRS1-R NB-LRR protein carries a C-terminal WRKY DNA binding domain and forms a receptor complex with RPS4, another NB-LRR protein. This complex detects the bacterial effectors AvrRps4 or PopP2 and then activates defense."]
  [source: PMID:26000483 "We show that PopP2 directly acetylates a key lysine within an additional C-terminal WRKY transcription factor domain of RRS1-R that binds DNA. This disrupts RRS1-R DNA association and activates RPS4-dependent immunity."].
- Derepression is conformational and phosphorylation-gated, and differs between the two
  effectors [source: PMID:32234500 "Derepression of RRS1-R or RRS1-S involves effector-triggered proximity between their TIR domain and C termini. This effector-promoted interaction between these domains relieves inhibition of TIRRPS4 by TIRRRS1."].
- Specificity is pairwise and not interchangeable: a second, linked pair exists and the
  mismatched combinations are dead
  [source: PMID:25744164 "Inappropriate combinations (RRS1/RPS4B or RRS1B/RPS4) are non-functional and this specificity is not TIR domain dependent."].

**Curation consequence.** Effector recognition is an activity of the complex, carried by
RRS1's WRKY domain, not by RPS4's own LRR. RPS4's own contribution is TIR-domain signalling
plus heterodimerisation, so the receptor activity belongs in `contributes_to_molecular_function`
rather than `molecular_function`.

### Pathogen range

RPS4 (with RRS1) restricts three taxonomically distinct pathogens, including a fungus
[source: PMID:19519800 "The screening identified an additional susceptible mutant (rps4-21) that has a 5-bp deletion in the neighboring gene, RPS4-Ws, which is a well-characterized R gene that provides resistance to Pseudomonas syringae pv. tomato strain DC3000 expressing avrRps4 (Pst-avrRps4)."] [source: PMID:19519800 "We also found that both RRS1 and RPS4 are required for resistance to R. solanacearum and Pst-avrRps4. Thus, RPS4-Ws and RRS1-Ws function as a dual resistance gene system that prevents infection by three distinct pathogens."]. The fungal arm
(*Colletotrichum higginsianum*) is not represented in GOA and is proposed here as a `NEW` row.

### TIR domain: signalling output and probable NADase

- The RPS4 TIR domain is sufficient to trigger EDS1/SGT1/HSP90-dependent cell death, and
  saturating mutagenesis maps both loss- and gain-of-function residues
  [source: PMID:19132868 "Transient expression in Nicotiana benthamiana leaves of ... TIR + 80 ... , the RPS4 truncation without the NB-ARC domain, leads to EDS1-, SGT1-, and HSP90-dependent cell death."] [source: PMID:19132868 "Site-directed mutagenesis of the RPS4 TIR domain identified many loss-of-function mutations but also revealed several gain-of function substitutions."]. UniProt records E88 as
  the TIR active site; `E88A` abolishes cell death in that screen.
- Plant TIR domains as a class are self-association-dependent NAD+-cleaving enzymes
  [source: PMID:31439792 "Both processes depend on closely related Toll/interleukin-1 receptor (TIR) domains in these proteins, which, as we show, feature self-association-dependent NAD+ cleavage activity associated with cell death signaling."]
  [source: PMID:31439793 "We demonstrate that plant Toll/interleukin-1 receptor (TIR) domains of NLRs are enzymes capable of degrading nicotinamide adenine dinucleotide in its oxidized form (NAD+). Both cell death induction and NAD+ cleavage activity of plant TIR domains require known self-association interfaces and a putative catalytic glutamic acid that is conserved in both bacterial TIR NAD+-cleaving enzymes (NADases) and the mammalian SARM1 (sterile alpha and TIR motif containing 1) NADase."].
- **The enzymology on RPS4 itself is incomplete, and the full text says so explicitly**
  [source: PMID:31439793 "We observed NAD+ depletion by RPS4 and RPP1 TIR domains in the E. coli assay but were unable to confirm NAD+-cleaving enzyme (NADase) activity with these TIR domains as in vitro–purified proteins."]. This is why UniProt's own name is hedged — "AltName:
  Full=Probable NAD(+) hydrolase RPS4" — and why the EC is tagged `ECO:0000305` (curator
  inference), not `ECO:0000269`.
- The product reported for plant TIRs is a *variant* cyclic ADP-ribose, not the canonical
  cADPR of the CD38-type two-step reaction
  [source: PMID:31439793 "We identify a variant of cyclic adenosine diphosphate ribose as a biomarker of TIR enzymatic activity."]. GO:0061809 is defined by that canonical two-step route
  ("first an ADP-ribosyl cyclase reaction to synthesise cyclic ADP-ribose, followed by a cyclic
  ADP-ribose hydrolase reaction to generate (linear) ADP-ribose"), so the GOA row mapped from
  EC 3.2.2.6 asserts a mechanism plant TIRs are not known to use. GO:0003953 (NAD+ nucleosidase
  activity, the bare `NAD+ + H2O = ADP-D-ribose + nicotinamide + H+` reaction) is the honest
  term; the two are siblings under GO:0016799, so this is a lateral MODIFY, not a refinement.

### Where RPS4 acts: nucleus, with resting pools elsewhere

- Nuclear accumulation is required for function, via a mapped bipartite NLS
  [source: PMID:17997306 "RPS4 accumulation in the nucleus, mediated by a bipartite nuclear localization sequence (NLS) at its C terminus, is necessary for triggering immunity through authentic activation by AvrRps4 in Arabidopsis or as an effector-independent ... deregulated ... receptor in tobacco."]. UniProt records the corresponding `KK->AA` mutants at 1172–1173 and
  1184–1185 as losing nuclear localisation.
- The same work shows the receptor is partitioned, not purely nuclear
  [source: PMID:17997306 "We show that epitope-tagged RPS4 expressed under its native regulatory sequences distributes between endomembranes and nuclei in healthy and AvrRps4-triggered tissues."].
- The non-nuclear pool is a membrane-associated complex with the negative regulator SRFR1,
  i.e. an endomembrane/microsomal pool rather than free cytosol
  [source: PMID:21079790 "Intriguingly, when transiently expressed in Nicotiana benthamiana, SRFR1, RPS4 and SNC1 are in a common protein complex in a cytoplasmic microsomal compartment."].
- EDS1 is the transducer, and the two compartments do different jobs
  [source: PMID:22158818 "RPS4-EDS1 and AvrRps4-EDS1 complexes are detected inside nuclei of living tobacco cells after transient coexpression and in Arabidopsis soluble leaf extracts after resistance activation."] [source: PMID:22158818 "Although nuclear processes restrict bacterial growth, programmed cell death and transcriptional resistance reinforcement require nucleo-cytoplasmic coordination."].
- Nuclear accumulation is temperature- and ABA-gated
  "Abscisic acid deficiency antagonizes high-temperature inhibition of disease resistance through enhancing nuclear accumulation of resistance proteins SNC1 and RPS4 in Arabidopsis." (PMID:22454454).

**Curation consequence.** The nucleus is the functional compartment and is where
`core_functions.locations` should point. The endomembrane pool is real and as precise as the
evidence allows, so it is kept as non-core. The `cytoplasm` rows are kept as non-core under the
`projects/CYTOPLASM.md` policy: nothing in this review asserts a location GO places under
cytoplasm (the nucleus is not, and GO:0012505 endomembrane system sits directly under
GO:0110165, not under cytoplasm), so `TOO_GENERAL` does not apply; and the evidence behind
them — a soluble leaf extract, a SubCell keyword, an AtSubP prediction — does not resolve to
cytosol either, so `MODIFY` does not apply.

The `GO:0016020 membrane` ISS row is a different case. Its reference, PMID:10571887, is the
cloning paper, whose recorded scope is sequence, function and alternative splicing — it reports
no localisation experiment, and RPS4 has no transmembrane segment. The real observation behind
any membrane association (the SRFR1 microsomal complex) is already captured by the endomembrane
row, so the ISS is marked over-annotated rather than removed: the protein genuinely is found in
a membrane-associated complex, but this row does not establish it.

## Regulation and other features worth noting (not annotated here)

- Alternative splicing produces truncated TIR-NBS products and both regular and alternative
  transcripts are needed for function (UniProt `CC FUNCTION`, from PMID:17951452), with MOS12
  and the MOS4-associated complex required for correct RPS4 splicing (PMID:22248079).
- Overexpressed RPS4 gives temperature-conditioned, EDS1-dependent autoimmunity that is
  partially RRS1-dependent [source: PMID:24146667 "we establish that RPS4(Col) auto-immunity depends entirely on EDS1 and partially on RRS1(Col)"]. This is an informative genetic tool but a
  property of the transgene, not an annotatable function.
- The RRS1/RPS4 architecture is the founding case of the "integrated decoy" model
  (PMID:25506347), which is the conceptual reason this pair is attractive as a biosensor
  chassis: the sensing specificity sits in a swappable integrated domain.

## Annotation decisions taken

| Term | Code | Action | Reason in one line |
|---|---|---|---|
| GO:0061809 NAD+ nucleosidase, cADPR-generating | IEA (EC) | MODIFY → GO:0003953 | Plant TIRs make variant cADPR, not canonical cADPR by the two-step route the term defines |
| GO:0043531 ADP binding | IEA | KEEP_AS_NON_CORE | Real NB-ARC property (P-loop K242 needed for recognition) but not the core activity |
| GO:0042802 identical protein binding | IPI | KEEP_AS_NON_CORE | TIR self-association is a structurally defined requirement, not an incidental interaction |
| GO:0005515 protein binding | IPI ×2 | REMOVE | Bare protein binding, per the project's protein-binding policy |
| GO:0002758 innate immune signalling | IDA, IEA | ACCEPT | Core: TIR+80 triggers EDS1/SGT1/HSP90-dependent defence |
| GO:0009626 plant-type HR | IMP | ACCEPT | Core |
| GO:0042742 defense response to bacterium | IDA, IEA | ACCEPT | Core; note the IDA reference predates gene cloning |
| GO:0006952 defense response | TAS ×2 | MODIFY → GO:0042742 | True but uninformative; both rows' own papers are about bacterial resistance |
| GO:0007165 signal transduction | IEA | TOO_GENERAL | Generic TIR-domain InterPro mapping; stops at the general term, so not MODIFY |
| GO:0005634 nucleus | EXP ×2, IDA, IEA | ACCEPT | Functional compartment; NLS mapped |
| GO:0012505 endomembrane system | IDA, IEA | KEEP_AS_NON_CORE | Real resting pool, as precise as the evidence allows |
| GO:0005737 cytoplasm | EXP, IEA, ISM | KEEP_AS_NON_CORE | Cytoplasm policy; evidence does not resolve to cytosol |
| GO:0016020 membrane | ISS | MARK_AS_OVER_ANNOTATED | ISS reference reports no localisation; no TM segment |
| GO:0050832 defense response to fungus | — | NEW (IMP) | *rps4-21* loses resistance to *C. higginsianum* (PMID:19519800) |
| GO:7770053 NLR receptor complex | — | NEW (IPI) | Crystallographically defined RPS4–RRS1 heterodimeric receptor complex |

## Open questions recorded in the review

1. Whether UniProt's EC 3.2.2.6 (rather than 3.2.2.5) is the right assignment for plant TIRs,
   given that the characterised product is a variant cADPR.
2. Whether purified RPS4 TIR can be shown to be an NADase directly, closing the gap
   PMID:31439793 left open.
3. Whether the RPS4–RRS1 pair should be modelled as a reusable module, since it is the
   reference case for integrated-decoy engineering.
