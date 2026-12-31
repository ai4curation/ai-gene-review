# nox (MG275, Q49408) review notes

Mycoplasma genitalium G37 NADH oxidase, a class-III pyridine nucleotide-disulfide
oxidoreductase (PNDR). Part of the whole-cell-model (WCM) mismatch pilot. The key
question is the claim by Karr et al. 2012 (PMID:22817898) that Nox substitutes for the
pyruvate dehydrogenase E3 LpdA (PdhD, MG271).

## Literature search (2026-12-02, PubMed MCP; no deep-research provider available)

No deep-research provider file exists for this gene; this section is the documented
literature search.

| Query | Hits | Relevant |
|---|---|---|
| `Mycoplasma NADH oxidase` | 25 | PMID:28246386 (M. bovis NOX: recombinant NADH oxidase, H2O2, adhesin); PMID:35366872 (M. hyopneumoniae NOX, virulence); PMID:36581820 (M. synoviae NOX, plasminogen/fibronectin binding); PMID:4063067 (M. capricolum FAD NADH oxidase purified, 72.5 kDa); PMID:8863414 and PMID:9439886 (Pollack, NADH oxidase activity across mollicutes) |
| `Mycoplasma genitalium NADH oxidase` | 2 | PMID:8844861 (M. capricolum naox-lplA-pdh locus), PMID:9439886 |
| `Mycoplasma pneumoniae NOX MPN394` | 1 | none (off-target e-cigarette review, PMID:36561957) |
| `Mycoplasma pneumoniae NADH oxidase hydrogen peroxide` | 0 | - |
| `Mycoplasma NADH oxidase lipoamide dehydrogenase activity NADH oxidation` | 0 | - |

Result: **no study of M. genitalium Nox protein**, and no PubMed-indexed
biochemical or virulence study of M. pneumoniae NOX (MPN394) was found by these
queries. The coordinator's premise that "M. pneumoniae NOX/MPN394 papers exist,
including roles in H2O2 production and adhesion/virulence" could not be verified.
The NOX papers with H2O2/adhesion/virulence data are on **M. bovis** (PMID:28246386),
**M. hyopneumoniae** (PMID:35366872) and **M. synoviae** (PMID:36581820). In
M. pneumoniae, H2O2 production is generally attributed to glycerol-3-phosphate oxidase
GlpO (Hames 2009); I did not cache or cite that paper.

## Evidence on function

- UniProt: class-III PNDR; EC 1.6.3.4 (H2O-forming NADH oxidase) by similarity to
  Lactococcus lactis NoxE (A2RIB7); FUNCTION "four-electron reduction of molecular
  oxygen to water" ECO:0000250 (by similarity, no publication). Redox-active Cys43
  (Cys-SO2H by similarity), His11 proton acceptor, FAD and NAD binding by similarity.
  PE 3.
- Bioinformatics (nox-bioinformatics/RESULTS.md):
  - Nox vs M. bovis NOX (WP_013954704, the assayed protein in PMID:28246386): 51%
    identity over 94% of Nox; catalytic Cys conserved (Nox C43 = M. bovis C42).
  - Nox vs PdhD: 28-29% identity over ~80-87% (Karr: 25%/61%). Nox has no CXXXXC
    redox disulfide; PdhD has Cys40-Cys45 (CLNVGC) and a C-terminal His437. The two
    are different PNDR classes with different redox centres.
- M. bovis NOX [source: PMID:28246386 "The enzymatic activity of recombinant NOX (rNOX) was confirmed based on its capacity to oxidize NADH to NAD+ and reduce O2 to H2O2."]
  So the closest assayed mollicute homolog forms H2O2, whereas UniProt's FUNCTION
  (from Lactococcus NoxE) says water. The product of the M. genitalium enzyme is not
  established; GO:0050664 (oxidoreductase activity, acting on NAD(P)H, oxygen as
  acceptor) is product-neutral and is the right level. GO has no H2O-forming
  NADH oxidase term (GO:0106293 NADH oxidase H2O2-forming activity is obsolete).
- M. bovis NOX was also an adhesin binding fibronectin, and similar host-binding
  claims exist for M. synoviae and M. hyopneumoniae NOX. None has been tested in
  M. genitalium, and moonlighting surface functions are not transferred.
- Genome context: nox (MG275) is at the end of the lplA-pdhD-pdhC-pdhB-pdhA-nox
  block; in M. capricolum naox is likewise adjacent to lplA and the PDH genes
  [source: PMID:8844861 "The deduced gene organization is naox (encoding NADH oxidase)-lplA (encoding lipoate-protein ligase)-odpA"].
  Conserved linkage to PDH genes is real. A plausible physiological reading is that
  Nox reoxidises the NADH produced by glycolysis and PDH in a cell with no respiratory
  chain (mollicutes have no cytochromes, PMID:9439886). That would be functional
  coupling through the NADH pool and does not imply that Nox performs the E3 reaction.
- Essentiality: [source: file:MYCGE/nox/nox-uniprot.txt "Probably essential, it was not disrupted in a global transposon mutagenesis study."] (UniProt DISRUPTION PHENOTYPE) (ECO:0000269 PubMed:16407165).
  Absence of insertions in a saturating screen suggests, but does not prove, that the
  gene is needed (a negative result). It is a necessity statement, not function.

## Whole-cell model claim (Karr 2012)

- Claim: because the lpdA (pdhD) disruption strain is viable (slow), "substrate
  promiscuity of Nox is likely to enable the lpdA disruption strain to survive"; the
  model needs a hypothetical Nox-dependent E3 reaction with kcat ~50 s-1.
- Kind of evidence: computational inference (parameter fitted to reproduce a growth
  rate) plus sequence similarity (25% identity), operon context and co-expression
  with pdhA. No assay. Their supporting citation that NADH oxidase "has been shown to
  oxidize NAD" (Schmidt 1986) is both a slip (NADH oxidases oxidise NADH) and about
  a non-mycoplasma enzyme.
- Assessment:
  1. The E3 reaction is dihydrolipoyl-protein + NAD+ -> lipoyl-protein + NADH. Nox's
     physiological reaction runs the other way for NAD (NADH + O2 -> NAD+), and Nox
     lacks the class-I disulfide that accepts electrons from the lipoyl dithiol. An
     E3 substitute would have to reduce NAD+, which is the opposite of what an NADH
     oxidase is built to do.
  2. A more plausible variant, not considered by Karr, is that Nox (or its flavin)
     oxidises the PdhC dihydrolipoyl arm with O2 as acceptor (a dihydrolipoamide
     oxidase reaction). That would regenerate the lipoyl arm and allow slow PDH
     turnover without producing NADH. It is untested.
  3. 25% identity is the background level between PNDR classes; Nox is the closest
     LpdA homolog only because the genome has just three PNDRs (PdhD, TrxB, Nox).
  4. Other explanations for the lpdA strain's viability were not excluded (residual
     or truncated PdhD activity, non-enzymatic lipoyl reoxidation, acetyl-CoA from
     other routes, polar effects).
  Verdict: a hypothesis; no GO annotation (no NEW dihydrolipoyl dehydrogenase or PDH
  complex row) is made on it. Recorded in suggested_questions and
  suggested_experiments.
- What the model gets right: Nox is a flavoprotein NADH-oxidising enzyme (agrees with
  the reviewed annotation) and its gene is linked to the PDH genes. What is
  questionable: the specific substrate assignment (E3/dihydrolipoamide chemistry), and
  the mechanistic direction of the proposed reaction.

## Decisions

- GO:0016491 oxidoreductase activity (IEA, InterPro FAD/NAD-binding domain): TOO_GENERAL,
  given the NEW GO:0050664 row.
- NEW GO:0050664 oxidoreductase activity, acting on NAD(P)H, oxygen as acceptor (ISS,
  from M. bovis NOX WP_013954704, 51% identity, catalytic Cys conserved, direct assay
  in PMID:28246386; family membership class-III PNDR). Two independent lines (family
  signature/residues, and the assayed close homolog).
- No location row: GOA has none. Cytoplasmic location is likely, but in other
  mycoplasmas NOX has also been reported membrane- or surface-associated, so I do not
  add one without data.
- No process row. The physiological role (NADH reoxidation and redox balance, possibly
  O2 scavenging or H2O2 production) is inferred, not shown.
