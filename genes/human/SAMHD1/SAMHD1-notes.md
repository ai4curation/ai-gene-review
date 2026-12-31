# SAMHD1 (Q9Y3Z3) — curation notes

Curated for the [cGAS-STING project](../../../projects/CGAS_STING_PATHWAY.md) cohort
(issue 3955). No provider deep-research file was generated for this gene; these notes were
assembled from the cached publications, the UniProt record and the Reactome entry, all of
which are cited inline. Nothing here is a substitute for a provider research file — if one
is generated later, it should be added alongside these notes, not merged into them.

## One-paragraph summary

SAMHD1 is a nuclear, tetrameric deoxynucleoside triphosphate triphosphohydrolase (dNTPase,
EC 3.1.5.-) that hydrolyses all four canonical dNTPs to the deoxynucleoside plus inorganic
triphosphate, with dGTP the preferred substrate. It is the dominant catabolic arm of
mammalian dNTP-pool homeostasis, and the depletion of dNTPs below the level that reverse
transcriptase needs is how it restricts HIV-1 and other retroelements in myeloid and resting
T cells. The enzyme is allosterically switched on by nucleotide-induced tetramerisation (GTP
at allosteric site 1, dNTPs at site 2) and switched off by CDK1/cyclin-A phosphorylation of
Thr592, which destabilises the tetramer. Separately, and independently of catalysis, SAMHD1
acts at stalled replication forks and at double-strand breaks, where it stimulates the MRE11
exonuclease and recruits CtIP to promote end resection; loss of that activity releases ssDNA
into the cytosol, which activates cGAS-STING and drives type I interferon production. Both
arms are visible in disease: biallelic loss causes Aicardi-Goutières syndrome 5 and chilblain
lupus 2, interferonopathies rather than immunodeficiencies.

## Catalytic activity and substrate range

- dNTPase activity, discovered independently by two groups in 2011
  [source: PMID:22056990 "we show that human SAMHD1 is a potent dGTP-stimulated triphosphohydrolase that converts deoxynucleoside triphosphates to the constituent deoxynucleoside and inorganic triphosphate"] and
  [source: PMID:22069334 "We show that SAMHD1 contains a dGTP-regulated deoxynucleotide triphosphohydrolase."].
- UniProt curates five separate catalytic-activity reactions (generic dNTP, dATP, dCTP, dGTP,
  dTTP), each with `ECO:0000269` PubMed evidence, and the cofactor as Mn(2+), "Binds 1 Mn(2+)
  ion per subunit" [file:human/SAMHD1/SAMHD1-uniprot.txt].
- dGTP is the preferred substrate in cells: "In all cases the largest effect was on dGTP, the
  preferred substrate of SAMHD1" [PMID:23858451].
- Reactome models the catalytic species as a zinc-containing tetramer: "The active form of the
  enzyme is a tetramer with one Zn2+ ion associated with each monomer subunit"
  [Reactome:R-HSA-8866601]. The metal assignment is unsettled — PDB 4MZ7 (PMID:24217394) and
  3U1N contain Zn, while UniProt's `FT BINDING` lines assign Mn(2+) from PDB 4BZB
  (PMID:24141705). Both readings agree that an active-site divalent metal is required; which
  metal is physiological is open.

## Allosteric activation and the Thr592 switch

- Apo-SAMHD1 interconverts between monomer and dimer; nucleotide binding drives assembly of
  the active tetramer [source: PMID:24141705 "The inactive apo-SAMHD1 interconverts between monomers and dimers, and in the presence of dGTP the protein assembles into catalytically active tetramers."], [source: PMID:24217394 "the mechanism of dGTP-dependent tetramer formation, which requires the cooperation of three subunits and two dGTP/dATP molecules at each allosteric site"].
- The early "dGTP-activated" model was superseded: UniProt's CAUTION records that activation
  is "via the combined actions of GTP and dNTPs (dATP, dGTP, dTTP and dCTP), which bind two
  separate binding sites" [file:human/SAMHD1/SAMHD1-uniprot.txt]. GTP binding at allosteric
  site 1 is recorded as `FT BINDING` features at residues 116, 117, 137, 142 and elsewhere,
  but **GOA carries dGTP binding (GO:0032567) and no GTP-binding annotation** — a gap this
  review proposes to fill.
- Thr592 phosphorylation by CDK1 is the physiological off-switch
  [source: PMID:23601106 "SAMHD1 contains a target motif for cyclin-dependent kinase 1 (cdk1)"],
  acting by destabilising the tetramer [source: PMID:26431200 "SAMHD1 phosphorylation also ablates restriction and tetramer formation"]. Herpesviral kinases exploit the same switch
  [source: PMID:31291580 "we find that BGLF4 phosphorylates SAMHD1 and thereby inhibits its deoxynucleotide triphosphate triphosphohydrolase (dNTPase) activity"].

## Virus and retroelement restriction

- Restriction of HIV-1 in myeloid and resting T cells follows from dNTP depletion
  [source: PMID:22056990 "restricts HIV-1 replication by hydrolysing the majority of cellular dNTPs, thus inhibiting reverse transcription and viral complementary DNA (cDNA) synthesis"].
  HIV-2/SIV Vpx degrades SAMHD1 via a DCAF1-containing CRL4 complex
  [file:human/SAMHD1/SAMHD1-uniprot.txt].
- LINE-1 and LINE-1-dependent Alu/SVA retrotransposition are also restricted
  [source: PMID:24035396 "SAMHD1 ... is also a potent regulator of LINE-1 and LINE-1-mediated Alu/SVA retrotransposition"], by a mechanism that at least partly survives active-site mutation
  [source: PMID:24035396 "An enzymatic active site mutant SAMHD1 maintained substantial anti-LINE-1 activity."] and involves ORF2p
  [source: PMID:29610582 "we found that SAMHD1 binds to ORF2 protein of L1 and that this interaction is regulated by T592 phosphorylation"]. The two restriction arms also differ in cell state:
  the retroviral arm needs non-dividing cells, whereas L1 restriction is seen in dividing cells,
  where dNTP synthesis is high and the dNTPase is downregulated
  [source: PMID:24035396 "SAMHD1 inhibits HIV/SIV in nondividing but not dividing cells. In contrast, LINE-1 inhibition by SAMHD1 is observed in dividing cells."]. The top-level `description`
  therefore attributes dNTP depletion to the retroviral and DNA-virus arms only, and describes
  L1 restriction as not following from dNTP depletion alone.
- **Curation gap:** no SAMHD1 entry in any species carries a transposable-element term, while
  same-role human L1 restriction factors do (APOBEC3A `GO:0010526` IDA PMID:16527742 and
  PMID:21123384; MOV10 `GO:0010526` IDA PMID:23093941; APOBEC3B/3C/3F/3G IDA on the same
  APOBEC3A paper; APOBEC3H by its own IDA and IMP). The comparator query was run against the
  term id, not by filtering on term names, and returns 130 human annotations to `GO:0010526`
  with no SAMHD1 among them, so the absence is a real gap and not an artefact of a query that
  cannot return positives. All three comparator papers are now cached under `publications/`
  and listed in the review's `references`, so the check can be repeated (re-checked in QuickGO
  on 2026-12-05).
- Because an HD active-site mutant keeps substantial anti-L1 activity, the review models L1
  restriction as its own core function rather than as a consequence of the dNTPase arm, and
  asserts no molecular function for it: the activity through which SAMHD1 acts on the L1
  ribonucleoprotein is the open question recorded in `knowledge_gaps`.

## Replication-fork and double-strand-break function (dNTPase-independent)

- At stalled forks SAMHD1 stimulates MRE11 and limits cytosolic ssDNA release
  [source: PMID:29670289 "SAMHD1 promotes degradation of nascent DNA at stalled replication forks in human cell lines by stimulating the exonuclease activity of MRE11"], and the consequence of
  losing it is interferon induction, not immunodeficiency
  [source: PMID:29670289 "single-stranded DNA fragments are released from stalled forks and accumulate in the cytosol, where they activate the cGAS-STING pathway to induce expression of pro-inflammatory type I interferons"]. This is the direct link to the cGAS-STING cohort.
- At DSBs SAMHD1 recruits CtIP
  [source: PMID:28834754 "SAMHD1 complexes with CtIP via a conserved C-terminal domain and recruits CtIP to DSBs to facilitate end resection and HR."], localising to damage sites
  [source: PMID:28834754 "Both endogenous SAMHD1 and SAMHD1-GFP expressed in U2OS cells also localized to DNA damage sites induced by laser microirradiation, which co-localized with RPA70, a marker for ssDNA formed by DSB end resection"], and the function is catalysis-independent
  [source: PMID:28834754 "a cancer-associated mutant with impaired CtIP interaction, but not dNTPase-inactive SAMHD1, fails to rescue the end resection impairment of SAMHD1 depletion"].
- Thr592 phosphorylation has opposite signs on the two arms: it inhibits dNTPase and
  restriction while promoting resection [file:human/SAMHD1/SAMHD1-uniprot.txt].

## The nuclease claim is refuted

A 2014 paper reported an essential ssRNase activity
"The ribonuclease activity of SAMHD1 is required for HIV-1 restriction." (PMID:25038827), and
GOA still carries the resulting `GO:0004540` IDA row. It was refuted by chromatographic
separation of the activities
[source: PMID:26101257 "We conclude that the trace exonuclease activities detected in SAMHD1 preparations arise from persistent contaminants that co-purify with SAMHD1 and not from the HD active site."], and UniProt now records a CAUTION to that effect. GOA independently
carries a `NOT enables GO:0004540` row from PMID:29670289, i.e. the two rows contradict each
other and the review resolves them in favour of the negative. PMID:25038827 is **not**
retracted (checked against PubMed `esummary`: publication types are "Journal Article" and
"Research Support, Non-U.S. Gov't" only), so it is recorded as `DISPUTED`, not `is_invalid`.
Nucleic-acid *binding* survives: SAMHD1 binds ssRNA and ssDNA
[source: PMID:22461318 "we identify SAMHD1 as a nucleic-acid-binding protein displaying a preference for RNA over DNA. In contrast to TREX1 and the RNase H2 complex, SAMHD1 has no obvious nuclease activity."], and binding and catalysis appear mutually exclusive
[source: PMID:26101257 "Monomeric SAMHD1 was found to bind preferentially to single-stranded RNA, while the tetrameric form required for dNTPase action bound weakly."].

## Localisation

Nuclear at steady state across GFP-fusion, fractionation and immunofluorescence assays
[source: PMID:23858451 "The protein was nuclear and variably expressed during the cell cycle, maximally during quiescence and minimally during S-phase."], [source: Reactome:R-HSA-8866601 "localized in the nucleus (Franzolin et al. 2013; Rice et al. 2009)"]. AGS mutants mislocalise
[source: PMID:22461318 "although wild-type SAMHD1 displays almost exclusive nuclear localization, 11 of 12 SAMHD1 mutants show at least partial mislocalization to the cytosol"], and chromatin
association at DSBs is induced by damage [file:human/SAMHD1/SAMHD1-uniprot.txt].

The `GO:0097197` tetraspanin-enriched-microdomain row needs care. The CD81 paper reports no
resting-state co-localisation — [source: PMID:28871089 "However, the absence of clear co-localization in resting conditions indicates a transient interaction."] — and the sub-membrane patches
appear only after antibody crosslinking of CD81 [source: PMID:28871089 "the hydrolase accumulated in patches at the cellular basal layer upon CD81 or CD4 (a CD81 partner7) crosslinking"], while
the compartment SAMHD1 actually accumulates in when CD81 is lost is the early endosome
[source: PMID:28871089 "the circular-shaped intracellular structures that accumulated SAMHD1 partially co-localized with EEA1, a marker of early endosomes"]. Treated here as an over-annotation of
an induced state rather than a residence.

## Somatic hypermutation

The human `GO:0016446` rows are ISS/IEA projections of a mouse IMP annotation (Q60710,
PMID:29669924), which is a genuine germinal-centre B-cell experiment
[source: PMID:29669924 "Samhd1 inactivation increased B cell virus susceptibility, increased transition mutations at C:G base pairs, and substantially decreased transversion mutations at A:T and C:G base pairs in both strands."]. The mechanism is the conserved dNTPase function acting on the
G1-phase dNTP supply, so the propagation is sound; it is kept as non-core because it is a
B-cell-restricted downstream consequence and has not been shown in human cells.

## Things deliberately not done here

- `just phylo human SAMHD1` was not run (it needs the PANTHER release download). No IBA row is
  overruled in this review — all five are accepted — so no tree evidence is required by the
  phylogeny rule. A later revision that wants to challenge one must run it first.
- No bioinformatics folder: every structural, residue and topology claim used here is already
  curated in the UniProt record or in a deposited PDB entry, so a local analysis would add
  nothing.
