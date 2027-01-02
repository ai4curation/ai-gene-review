# TMEM41B (Q5BJD5) — curation notes

Human TMEM41B, also called Stasimon (KIAA0033), a 291-residue multi-pass ER membrane
protein of the VTT/DedA superfamily. Reviewed as deliverable 1 of the DedA superfamily
curation issue (#11784), which asks specifically to incorporate the direct
phospholipid-scrambling evidence and the purified-protein channel evidence, and to
distinguish calcium permeability from calcium gating and engineered from native
localization.

No provider deep-research file exists for this gene: `just deep-research human TMEM41B
--provider perplexity` was attempted on 2027-01-02 and exited non-zero after its 600 s
timeout, so these notes were written from the cached primary literature and the UniProt
record instead. Nothing here is provider output.

## Family and architecture

TMEM41B carries the VTT (VMP1/TMEM41/TVP38) domain, formerly mis-named the
SNARE-associated domain; UniProt places the domain at residues 140–251 and predicts six
transmembrane helices (52–72, 109–129, 147–169, 197–217, 225–245, 262–282) with a
disordered N-terminal region 1–39. The VTT fold is shared with VMP1 and with the
bacterial DedA proteins
[source: PMID:33850023 "TMEM41B and VMP1 share a six-helix transmembrane domain also present in the DedA family of bacterial proteins, predicted half transporters with poorly understood roles in membrane homeostasis"].
The gene sits in PANTHER family PTHR43220 (subfamily SF18, TRANSMEMBRANE PROTEIN 41B) and
InterPro IPR045014 (TM41A/B) / IPR032816 (VTT_dom).

## Core activity: phospholipid scramblase (GO:0017128)

Three independent groups reconstituted purified TMEM41B into liposomes and measured
transbilayer lipid movement, each with proper controls, so this is genuine IDA and not a
homology inference.

- Ghanbarpour et al. used the standard NBD/dithionite scrambling assay with the
  intramembrane protease GlpG as a negative control
  [source: PMID:33850023 "Using this assay, we found that TMEM41B, VMP1, or a 1:1 mixture can scramble NBD-phosphatidylethanolamine (PE)"].
- Li et al. ran the same assay with opsin as a positive and DGGGPase as a negative control
  [source: PMID:33929485 "Opsin, a known scramblase, but not digeranylgeranylglyceryl phosphate synthase (DGGGPase), a lipid-modifying enzyme with nine transmembrane helices, reduced NBD fluorescence by >50% upon addition of dithionite"],
  concluding
  [source: PMID:33929485 "Together, these data indicate that both TMEM41B and VMP1 are scramblases."].
  The activity is ATP- and calcium-independent
  [source: PMID:33929485 "The scramblase activity of TMEM41B/VMP1 did not depend on ATP and was not affected by calcium"]
  and has little headgroup preference
  [source: PMID:33929485 "no apparent specificity toward the head groups of phospholipids was detected"].
  TMEM41B does not need VMP1 for the activity in vitro
  [source: PMID:33929485 "indicating that TMEM41B’s or VMP1’s scramblase activity does not require the other in vitro"].
- Huang et al. reached the same conclusion from the lipoprotein side
  [source: PMID:34015269 "Here, we show that TMEM41B, present in the lipoprotein export machinery, encodes a previously conceptualized ER lipid scramblase mediating trans-bilayer shuttling of bulk phospholipids."].

UniProt records four Rhea reactions for the entry (PS, cholesterol, PC, PE flip-flop),
consistent with the non-selective scramblase reading.

**Engineered vs native localization.** None of these papers put TMEM41B at the plasma
membrane. The plasma membrane appears in Li et al. only as the destination of the
*cholesterol probe* D4H in TMEM41B/VMP1-deficient cells, not as a TMEM41B location; the
scrambling assays are on artificial liposomes, which carry no compartment identity at all.
TMEM41B's own localization is consistently the ER membrane (below). This matters for the
existing GO:0017121 row, which asserts a plasma-membrane process.

## Localization: ER membrane, with a MAM subpool

- [source: PMID:30093494 "TMEM41B localizes on the ER and functions together with VMP1, a structurally related autophagy protein."]
- [source: PMID:30933966 "define transmembrane protein 41B (TMEM41B) as an integral ER membrane protein that is required for phagophore maturation in higher eukaryotes"]
- Van Alstyne et al. localized the protein more finely
  [source: PMID:30352685 "ER-resident protein that localizes at mitochondria-associated ER membranes"],
  by subcellular fractionation plus super-resolution microscopy, and showed the mouse gene
  is essential
  [source: PMID:30352685 "Stasimon is an essential gene for mouse embryonic development"].

Per the repository's organelle policy the ER membrane term is already a sub-compartment
term, so no `NEW` sub-compartment row is needed; the MAM term is a genuine but peripheral
sub-pool whose functional role is not established, so it is kept as non-core.

The two `GO:0005737 cytoplasm` rows and the two `GO:0012505 endomembrane system` rows are
both strict ancestors of `GO:0005789` (checked against QuickGO: GO:0005789 has GO:0005737
and GO:0012505 among its is_a/part_of ancestors), which the review asserts with the same
`located_in` qualifier, so both are `TOO_GENERAL` under the cytoplasm policy and the
general too-general rule. The cytoplasm EXP row traces to the flavivirus-induced
relocalization described by Hoffmann et al., which is an infection-induced aggregate, not a
resolved cytosolic pool.

## Autophagosome assembly (GO:0000045)

Three independent genome-wide CRISPR screens found TMEM41B as an autophagy factor and
followed up with knockout phenotyping
[source: PMID:30126924 "autophagosome biogenesis is stalled"], with enlarged lipid droplets
[source: PMID:30126924 "TMEM41B knockout cells display significantly enlarged"].
Mechanistically the scramblase reequilibrates the ER leaflets as ATG2 extracts lipid
[source: PMID:33850023 "TMEM41B and VMP1 reside in a complex on the ER and are necessary during autophagosome expansion"].
TMEM41B therefore does part of the work of autophagosome assembly (it supplies the
transbilayer lipid movement a step of the process depends on), so the participation test is
satisfied and the rows are kept rather than demoted.

## Viral host factor

TMEM41B is required, post-entry, for both flavivirus and coronavirus replication
[source: PMID:33382968 "We show that the VMP1, TMEM41, and TMEM64 (VTT) domain-containing protein TMEM41B is a critical host factor required for infection by SARS-CoV-2, HCoV-OC43, HCoV-NL63, and HCoV-229E as well as several flaviviruses of high interest to public health"].
Hoffmann et al. showed the VTT domain is needed for flavivirus infection and that the
common I266L and I266V variants reduce infection without affecting lipid-droplet
mobilization (UniProt VAR_084309, VAR_084310; residue 266 checked against the sequence and
confirmed as Ile, inside predicted TM helix 262–282).

This is a **proviral** dependency: the virus co-opts the host scramblase. The existing
`GO:0044830 host-mediated perturbation of viral RNA genome replication` row therefore has
the wrong polarity — GO defines it as
"A process in which a host organism alters or subverts viral RNA genome replication", while
GO:0044829 host-mediated activation of viral genome replication is defined as
"A process in which a host organism initiates, promotes, or enhances the normal execution
of viral genome replication" (both definitions read from OLS on 2027-01-02; GO:0044829 is
live and childless). The row is MODIFYed to GO:0044829 as a sign correction.

Trimarco et al. also checked, and did *not* find, enrichment of TMEM41B at the coronavirus
replication complex — worth recording because it argues against a structural role in the
replication organelle and for an upstream lipid-supply role.

## Reported ER Ca2+ release channel activity — recorded, not annotated

Ma et al. 2025 report TMEM41B as an ER Ca2+ release channel. The evidence is substantial:

- purified recombinant protein in painted planar lipid bilayers gives single-channel
  currents, cation-selective (PK+/PCl– = 31.77)
  [source: PMID:40038246 "indicating that TMEM41B is a cation-selective channel"],
  ~27 pS in KCl and ~59.6 pS in pure Ca2+ solution;
- cellular direction matches: KO raises and overexpression depletes the ER store
  [source: PMID:40038246 "TMEM41B deficiency resulted in an increase in ER Ca2+ levels and an attenuated SOCE in HEK293T cells"];
- a triple mutant of the acidic TM1–TM2 loop reduces Ca2+ conductance and open probability
  [source: PMID:40038246 "Thus, D91/93/94 are critical for Ca2+ permeability of the TMEM41B channel."]
  and fails to rescue the T-cell phenotype.

Residues D91, D93 and D94 were checked against the sequence with
`ai-gene-review sequence-read residues human TMEM41B D91 D93 D94`; all three match
UniProtKB:Q5BJD5 sequence version 1. They sit in the loop between predicted TM1 (52–72) and
TM2 (109–129), i.e. **outside** the VTT domain (140–251).

Why no `NEW` annotation is proposed from this:

1. **Permeability is not gating.** The paper establishes that Ca2+ passes through and that
   Ca2+ concentration scales current amplitude, and is explicit that it does not establish
   gating
   [source: PMID:40038246 "Thus, D91/93/94 determine the amplitude but not the open probability of the TMEM41B channel."].
   Cation selectivity was measured against Cl–, not against other cations, so the channel is
   cation-selective rather than shown to be Ca2+-selective.
2. **The two activities were never separated.** The D91/93/94A mutant was not tested for
   scramblase activity, so the cellular and in vivo rescue failures are equally consistent
   with a scrambling defect. Lipid scramblases are a known source of ion conductance through
   the same hydrophilic groove, and a detergent-purified six-TM protein in a painted decane
   bilayer is a setting where adventitious conductance is a recognised risk.
3. **One report.** No independent replication, and no structure of an open pore.

Recorded instead as a BIOLOGY knowledge gap plus a suggested experiment, and summarised in
the review's `description`. This is deliberately conservative under the repository's rule
that `NEW` is the one action that manufactures an assertion.

## Interactions

UniProt records VMP1, COPA, COPB1, VDAC1, ERLIN2, ATG2A and SURF4, plus Zika NS4A and
yellow-fever NS4B under microbial infection. All six `GO:0005515 protein binding` rows are
removed under the repository protein-binding policy; the informative content (the TMEM41B–
VMP1 ER complex, the ATG2A partnership, the SURF4 link to lipoprotein export) is carried in
`description` and `core_functions` instead.

## Ontology gaps

GO has no membrane-agnostic or ER-specific phospholipid *scrambling* process term: the only
population-level scrambling term, GO:0017121, is scoped to the plasma membrane, and its
membrane-agnostic ancestor GO:0045332 phospholipid translocation is explicitly noted in GO
as covering individual molecules rather than population scrambling. The review therefore
repeats the `endoplasmic reticulum membrane phospholipid scrambling` request already made in
the VMP1 review rather than inventing a second name for the same gap, and files a source
defect against the GOC inter-ontology inference that produces a plasma-membrane process term
for every GO:0017128 holder regardless of where it sits.

## Divergence with the VMP1 review, for the VMP1 re-review to reconcile

`genes/human/VMP1/VMP1-ai-review.yaml` gives VMP1 `directly_involved_in: GO:0042953
lipoprotein transport`, while this review rejects `GO:0042953` for TMEM41B on the ground
that it describes movement of the finished particle rather than its construction, and
proposes `GO:0034377 plasma lipoprotein particle assembly` instead. The two sibling VTT
scramblases therefore now disagree about which lipoprotein term applies. Whichever way it
is settled it should be settled for both: either VMP1's row moves to the assembly term, or
the argument against transport for TMEM41B does not hold. Flagged here so the VMP1
re-review reconciles the two rather than rediscovering the conflict.

## Open items for the DedA issue (not done here)

This PR covers only the TMEM41B deliverable. Still open on the issue: the VMP1 re-review,
the 2026 liver complementation and FZD2 papers, the bacterial UptA/PetA/PA4029 reviews,
TMEM41A/TMEM64, the flippase/floppase mapping audit, the ATG2/ATG9 reconciliation, and the
family/subfamily mapping work.
