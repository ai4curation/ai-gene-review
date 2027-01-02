# KDX1 (MLP1 / YKL161C) — curation notes

*S. cerevisiae* KDX1 (systematic name YKL161C; commonly called MLP1 in the primary literature).
UniProt P36005. This is a poorly-characterized ("dark") paralog of the cell-wall-integrity (CWI)
MAP kinase SLT2/MPK1. This journal separates what is genuinely KNOWN about **KDX1/Mlp1 itself**
from what is known about the well-studied paralog **SLT2/MPK1**, and records inline provenance.

## Identity and nomenclature

- SGD standard name: **KDX1**; the primary literature almost always uses **MLP1**
  ("Mpk1-like protein kinase 1"). Systematic name **YKL161C** [uniprot P36005].
- UniProt AltName is telling: **"Kinase dead X-talker protein 1"** — the "KDX" of the SGD name
  literally encodes "**K**inase **d**ea**d** **X**-talker", i.e. the community regards it as a
  catalytically dead (pseudo)kinase that cross-talks with signaling/transcription machinery
  [source: file:yeast/KDX1/KDX1-uniprot.txt "AltName: Full=Kinase dead X-talker protein 1"].
- Paralog of **SLT2/MPK1** (UniProt Q00772). KDX1 and SLT2 arose from the whole-genome
  duplication; both are terminal-MAPK-like components of CWI signaling.

## Domain / sequence analysis (done inline; pseudokinase determination)

The protein is 433 aa with a single protein-kinase domain (UniProt DOMAIN 23–318). I aligned
the three catalytic motifs of KDX1 (P36005) against its active paralog SLT2/MPK1 (Q00772);
the two align residue-for-residue at each anchor (both HRD-loop at position 151, DFG at ~171):

| Catalytic element (subdomain) | SLT2/MPK1 (active) | KDX1/Mlp1 | Interpretation |
|---|---|---|---|
| Gly-rich P-loop (I) | GHGAYGIV (G30…) | GRGSHS (G30, G32) | Gly-rich loop present |
| β3 VAIK lysine (II) | VAIK**K** (K54/55) | VAIR**K** (R54, **K55**) | SLT2 Lys54 maps to Arg54 in Kdx1; the adjacent Lys55 is retained, but it is not the aligned canonical beta3 lysine |
| **HRD catalytic loop (VIb)** | **H**R**D**LKPGN (H151-R152-D153) | **H**C**D**LKPKN (H151-**C152**-D153) | **HRD→HCD**: the catalytic-loop Arg is lost; the catalytic Asp **D153 is retained** (UniProt ACT_SITE 153 "Proton acceptor") |
| **DFG Mg²⁺-binding (VII)** | C**D**FGLAR (**D171**-F172-G173) | C**N**FGLSC (**N171**-F172-G173) | **DFG→NFG**: the Mg²⁺-chelating Asp is replaced by Asn — a canonical pseudokinase-defining substitution |
| MAPK activation-loop T-x-Y | LT**E**Y (Thr-Glu-Tyr dual phosphoacceptor) | *absent* (no TxY at the aligned position) | The MAPK-defining TEY dual-phosphorylation motif is **not present** in KDX1 |

**Conclusion (inline domain reasoning):** KDX1/Mlp1 is a **degenerate protein-kinase-fold
protein / pseudokinase**. The DFG Asp→Asn substitution removes the essential Mg²⁺-coordinating
residue, and the HRD Arg (which orients the catalytic loop) is also lost. Although the fold and
the catalytic Asp (D153) are retained, loss of the DFG aspartate is on its own strongly
predictive of loss of Mg-ATP–dependent phosphotransfer. In addition, the MAPK TEY
activation-loop dual-phosphorylation motif is absent, so KDX1 cannot be activated as a canonical
MAP kinase the way SLT2 is. This structural prediction is **directly confirmed by the
literature**, which repeatedly and explicitly calls Mlp1 a "catalytically inactive pseudokinase"
(see below). UniProt still carries EC 2.7.11.1 and Ser/Thr-kinase MF terms by family homology
(PROSITE PRU00159), but these are family-propagated, not KDX1-specific evidence.

NB: UniProt annotates K55, not K54, as the ATP-binding Lys, but the reproducible SLT2/KDX1
comparison in KDX1-bioinformatics/ shows that canonical SLT2 Lys54 maps to Arg54 in KDX1.
The adjacent K55 is neither proof nor disproof of ATP binding; ATP binding remains an open
biochemical question, whereas the DFG Asp and HRD Arg substitutions support loss of
Mg-ATP-dependent phosphotransfer.

## What is KNOWN about KDX1/Mlp1 (with provenance)

1. **Mlp1 is a catalytically inactive pseudokinase paralog of Mpk1/Slt2.** Stated explicitly
   in multiple Levin-lab papers:
   - [source: PMID:18268013 "We show that the MAPK of this pathway (Mpk1) and its pseudokinase paralog (Mlp1) use a noncatalytic mechanism to activate transcription of the FKS2 gene."]
   - [source: PMID:20641022 "Induction was only partially dependent on the Mlp1 pseudokinase (Figure 2), a catalytically inactive paralog of Mpk1 (Kim et al., 2008)."]
   - [source: PMID:35420390 "the Swi4/Swi6 activation is noncatalytic and triggered by the binding of phosphorylated forms of both Slt2 and a catalytically inactive pseudokinase (Mlp1)."]

2. **Mlp1 acts non-catalytically with SBF (Swi4/Swi6) to drive FKS2 (and related genes)
   transcription under cell wall stress.** Activated (phosphorylated) Mpk1 *or* Mlp1 binds Swi4
   and confers DNA-binding ability, then recruits Swi6.
   - [source: PMID:18268013 "Activated (phosphorylated) Mpk1 and Mlp1 were detected in a complex with Swi4 and Swi6 at the FKS2 promoter."]
   - [source: PMID:20641022 "the binding of activated (phosphorylated) Mpk1, or its pseudokinase paralog, Mlp1, to the Swi4 transcription factor. This dimer binds to the FKS2 promoter, but requires the further binding of the Swi6 transcriptional activator for transcriptional initiation."]
   - The same non-catalytic mechanism drives CHA1, YKR013w, YLR042c [source: PMID:20641022 "a common mechanism that involves activation of Mpk1 and Mlp1 to engage Swi4 and Swi6."].

3. **Mlp1 is itself a transcriptional target of the CWI pathway (Mpk1→Rlm1), i.e. its
   expression is induced by cell wall stress**, which is why it is only partially required
   (little Mlp1 present unless the pathway is on).
   - [source: PMID:20641022 "The greater dependence on Mpk1 over Mlp1 results from the fact that MLP1 is transcriptionally induced by Mpk1 through the Rlm1 factor (Jung and Levin, 1999; Jung et al., 2002). Therefore, in the absence of Mpk1, very little Mlp1 is present"].
   - Mlp1 protein "accumulated in large amounts when cell wall integrity was compromised" and is "almost undetectable under normal growth conditions" — the basis of the MLP1-promoter cell-wall-stress biosensor [source: PMID:18055054 "One of these activated genes, namely MLP1/YKL161c, is an ideal indicator of cell wall perturbations, Mlp1p, being almost undetectable under normal growth conditions, accumulated in large amounts when cell wall integrity was compromised."].

4. **Mlp1 physically associates with the transcription factor Rlm1** and genetically
   contributes to Rlm1-dependent output; the original identification was as an Rlm1-associated
   protein in a two-hybrid screen. The 1997 paper carefully calls it a "MAP kinase-like kinase"
   (not a kinase) and shows genetic additivity with mpk1Δ.
   - [source: PMID:9111331 "We identified a Mpk1-like protein kinase, Mlp1, as an Rlm1-associated protein by using the yeast two-hybrid system."]
   - [source: PMID:9111331 "the activity of Rlm1 is regulated independently by Mpk1 MAP kinase and the Mlp1 MAP kinase-like kinase."]
   - [source: PMID:9111331 "Overexpression of MLP1 suppresses the caffeine-sensitive phenotype of the bck1 delta mutation."]
   - UniProt SUBUNIT: "Interacts with RLM1" [uniprot P36005, ECO:0000269|PubMed:9111331].

5. **Mlp1 functionally partially overlaps with (is redundant with) Mpk1 in the non-catalytic
   SBF branch**; loss of both, but not either alone, abolishes non-catalytic FKS2/CHA1/…
   induction. [source: PMID:20641022 "all induction was blocked in an mpk1Δ mlp1Δ double mutant, reflecting the partial overlap in function of Mpk1 and Mlp1 in this context."]

6. **Mlp1 appears in a global kinase/phosphatase interaction (KPI) network** (large-scale
   MS/AP-MS study), the basis for the ISS MF annotation transferred from Slt2.
   [PMID:20489023] (abstract-only; the SGD ISS annotation GO:0004674 with:SGD:S000001072
   (=SLT2) is a family/paralog inference from Slt2, NOT direct demonstration of KDX1 catalysis.)

## What is NOT known about KDX1/Mlp1 (knowledge gaps)

- **Does Mlp1 have any residual catalytic (kinase) activity in vivo?** The consensus is NO
  (pseudokinase; DFG→NFG; the community name is "kinase dead"). No study demonstrates
  Mlp1-catalyzed phosphotransfer on a physiological substrate. The UniProt EC 2.7.11.1 /
  Ser-Thr-kinase / ATP-binding annotations are family-homology propagations. (Whether it even
  binds ATP/nucleotide is untested; the adjacent Lys55 is present but the SLT2 beta3
  Lys54-aligned residue is Arg, so ATP binding is not settled and Mg-ATP catalysis is
  predicted lost.)
- **What are Mlp1's direct partners/substrates beyond Swi4 and Rlm1?** Its non-catalytic role
  is a scaffold/adaptor at SBF-dependent promoters, but a complete interaction/target set is
  unknown.
- **What is Mlp1's non-redundant (unique) role vs Mpk1?** In every characterized context Mlp1
  is only *partially* required and overlaps with Mpk1; a phenotype uniquely dependent on Mlp1
  (with Mpk1 intact) has not been clearly defined. mlp1Δ single mutants have subtle phenotypes.
- **The cell-cycle / CDK-holoenzyme IBA annotations** (G1/S, G2/M, cyclin-dependent kinase
  holoenzyme, CDK activity) are phylogenetic propagations from the broad PTHR24055 MAPK/CDK
  family tree and are NOT supported by any KDX1-specific experiment; there is no evidence KDX1
  is a cell-cycle CDK. These are over-annotations for this pseudokinase.

## Annotation-review reasoning summary

- MF kinase terms (protein kinase activity, protein Ser/Thr kinase activity x2, protein serine
  kinase activity, cyclin-dependent kinase activity): all propagated (IEA InterPro/ARBA/RHEA/EC,
  ISS from Slt2, IBA), and all now REMOVE because the target-specific pseudokinase evidence
  contradicts conventional phosphotransfer.
- ATP binding (IEA): UNDECIDED. KDX1 residues 51-55 are VAIRK; adjacent K55 is retained, but the
  canonical SLT2 beta3 Lys54 aligns to KDX1 Arg54, and ATP/nucleotide binding has not been
  directly tested.
- CDK holoenzyme / G1/S / G2/M / regulation of cell cycle (IBA): UNDECIDED. Kdx1's CWI/SBF role
  and kinase inactivity do not settle the inherited noncatalytic process and complex claims, so
  they are preserved pending focused PAINT/topology review.
- nucleus (IBA), cytoplasm (IBA): ACCEPT; the inherited locations are compatible with the
  characterized CWI/SBF transcriptional mechanism, including an Mlp1-Swi4/Swi6 complex at the
  FKS2 promoter.
- signal transduction (IBA, IEA): ACCEPT; Kdx1 directly contributes to CWI signal transmission
  through a noncatalytic transcription-factor complex.
- fungal-type cell wall biogenesis (IEA ARBA): KEEP_AS_NON_CORE as a broader physiological
  output of Kdx1's CWI transcriptional role.
- ND placeholders (GO:0008150, GO:0005575): uninformative root placeholders → REMOVE per
  standard handling (superseded by specific annotations).

## Candidate GO terms for core_functions (validated ids)

- MF: **GO:0140297** DNA-binding transcription factor binding (binds Swi4) — non-catalytic scaffold role.
- BP: **GO:0000196** cell integrity MAPK cascade (mentions SLT2 in its definition).
- (proposed/alt MF: GO:0003713 transcription coactivator activity — definition fits the
  Swi4-binding/DNA-binding-conferring role well.)

## 2026-09-21 full-gene re-review

All 18 rows assessed (17 source rows plus the existing NEW TF-binding proposal). Restored nuclear/cytoplasmic locations and both broad signal-transduction rows to ACCEPT. Kept the supported transcription-factor-binding proposal and withdrew the unnecessary bespoke pseudokinase-scaffold term.

Five kinase activity rows changed OVER to REMOVE: a real kinase fold does not make phosphotransfer activity partly correct. Primary PMID:18268013 abstract, full-text PMID:20641022 and PMID:35420390 consistently describe the catalytically inactive/noncatalytic Kdx1(Mlp1) role. This does not reject cell-cycle participation, ATP binding or complex membership. Three cell-cycle BP rows and CDK-complex membership are now UNDECIDED pending a focused report, rather than rejected from specialization or missing target assays. ATP binding is also UNDECIDED: Kdx1 residues 51-55 are VAIRK; the adjacent K55 cannot simply be assumed to be the canonical ATP-site lysine. Reproducible alignment is being preserved separately.

Inspected source GOA nodes and current IBD/target records: target leaf PTN000623199 still carries all eight IBA rows. NOT/IRD at a different fungal node PTN008603245 does not establish Kdx1 ancestry or loss. Node placement remains unverified beyond these records; no donor-count reasoning. Checked exact GO definitions. No existing OpenScientist KDX1/P36005 report was found; requested cell-cycle/complex/ATP hypothesis in the project audit. Primary PMID:18268013 fulltext endpoints were inaccessible (PMC challenge; Europe PMC HTTP 500), so no unseen fulltext was claimed.

Alignment completed and reproduced with an independent SMK1 input: the canonical SLT2 K54 aligns to Kdx1 R54, while adjacent K55 remains. DFG D171 maps to N171; TEY T190 maps to K190, with Y192 retained. This supersedes any earlier statement in these notes that K55 is the invariant catalytic lysine. SLT2 accession is Q00772; P41808 is SMK1. Exact inputs, hashes, complete computed alignments, generic script and dependency provenance are in KDX1-bioinformatics/. ATP binding remains unproven rather than excluded. Independent annotation reviewer concurred with catalytic REMOVE and separate regulatory uncertainty.

## 2026-10-10 OpenScientist cell-cycle/CDK/ATP follow-up

The focused OpenScientist cell-cycle, complex and ATP-binding report was read. I adopted its core conclusion that the cyclin-dependent protein kinase holoenzyme complex and G2/M transition IBA rows are cross-clade PAINT overpropagations from bona fide cell-cycle kinases and should be removed. I also changed the broader regulation-of-cell-cycle and G1/S rows from `UNDECIDED` to `MARK_AS_OVER_ANNOTATED`: Kdx1 binds SBF in the wall-stress transcriptional branch, while SBF's separate G1/S program is a partner property and not direct Kdx1 participation in Start.

The ATP-binding row remains `UNDECIDED`. The report agrees that GO:0005524 is InterPro-rule-based and lacks a direct nucleotide-binding assay, but it repeats the rule-based interpretation that K55 is the retained beta3 ATP-site lysine. The local SLT2/KDX1 coordinate check is still the coordinate authority: canonical SLT2 K54 aligns to Kdx1 R54, adjacent K55 remains, and this sequence evidence qualifies but does not settle ATP binding.
