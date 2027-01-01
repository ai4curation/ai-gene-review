# BNIP3L (NIX) curation notes

UniProt: O60238 (BNI3L_HUMAN). Synonyms: BNIP3A, BNIP3H, NIX, B5, NIP3L, BNIP3alpha.
219 aa, single-pass tail-anchored membrane protein. C-terminal transmembrane domain (FT TRANSMEM 188..208),
BH3 motif (FT MOTIF 126..148), large N-terminal disordered region (1..101).

## Core function synthesis

BNIP3L/NIX is an outer-mitochondrial-membrane, tail-anchored, atypical BH3-containing member of the
BNIP3/NIP3 family. Its best-supported, conserved function is as a **selective autophagy (mitophagy)
receptor**: it is anchored in the mitochondrial outer membrane via its C-terminal TM domain with the
N-terminus facing the cytosol, where an LIR (LC3-interacting region) motif binds the Atg8-family proteins
LC3 and GABARAP/GABARAPL1/GABARAPL2, tethering mitochondria to the forming autophagosome. This drives
programmed clearance of mitochondria, most strikingly during terminal erythroid/reticulocyte maturation,
and also during developmentally programmed and stress-induced mitochondrial turnover.

[source: PMID:20200478 "Nix is a mitochondrial outer membrane protein that is required for mitochondrial clearance during erythrocyte maturation. Recently, it was reported that Nix is a mitochondrial receptor that can directly connect to one of the autophagic machinery components, the Atg8 homologs LC3 and GABARAP."]

The UniProt IntAct interaction table directly records NIX binding to the human Atg8 orthologs GABARAPL1
(Q9H0R8), GABARAPL2 (P60520) and yeast ATG8 (P38182, Xeno), consistent with the LIR-dependent receptor model
(see BNIP3L-uniprot.txt INTERACTION block).

Historically NIX/BNIP3L was first described as a pro-apoptotic BCL-2/NIP3-family protein, but this is
context-dependent and atypical: NIX and BNIP3 do not act through classical cytochrome-c/caspase apoptosis.

[source: PMID:9973195 "Overexpression of BNIP3alpha in transfected cells results in apoptosis and suppresses the antiapoptosis activity of E1B-19K and BCL-xL. Like BNIP3, BNIP3alpha seems to be predominantly localized in mitochondria."]

[source: PMID:21264228 "in contrast to other mitochondrial Bcl-2 family proteins, NIX and BNIP3 are not involved in the release of cytochrome c and the resulting caspase-dependent apoptosis, but rather related to necrosis through the regulation of mitochondrial permeability transition pore (MPTP)"]

Notably, the original "B5"/BNIP3L paper found it does NOT itself induce apoptosis but rather inhibits
Nip3(BNIP3)-induced apoptosis, and localized it to nuclear envelope, ER and mitochondria:

[source: PMID:10381623 "B5 binds strongly to Nip3 and itself, weakly to E1B19K, but not to Bcl-2 and localizes in nuclear envelope, endoplasmic reticulum and mitochondria... Unlike other E1B19K binding BH3 proteins so far characterized, B5 does not induce apoptosis, but inhibits apoptosis induced by Nip3."]

This explains why both positive and negative regulation of apoptosis annotations exist in GOA; the
apoptotic role is genuine but secondary/contextual and direction-dependent, and is best treated as
non-core relative to mitophagy.

## Hypoxia / autophagy (survival)

Under hypoxia, HIF induces BNIP3 and BNIP3L; together they promote (macro)autophagy as a survival
mechanism, via their atypical BH3 domains disrupting the Bcl-2-Beclin1 complex, WITHOUT inducing cell death.

[source: PMID:19273585 "the combined silencing of these two HIF targets suppresses hypoxia-mediated autophagy... the atypical BH3 domains of hypoxia-induced BNIP3/BNIP3L have been designed to induce autophagy by disrupting the Bcl-2-Beclin1 complex without inducing cell death. Hypoxia-induced autophagy via BNIP3 and BNIP3L is clearly a survival mechanism"]

Note: the GOA IGI annotations to "negative regulation of programmed cell death", "positive regulation of
macroautophagy" and "cellular response to hypoxia" all trace to PMID:19273585 and are well supported.

## Mitochondrial quality control via SPATA18/MIEAP (MALM)

NIX interacts (via its BH3 domain) with SPATA18/Mieap (via coiled-coil) at the mitochondrial outer
membrane, in a ROS-dependent manner, and is required for MALM (Mieap-induced accumulation of lysosome-like
organelles within mitochondria), a non-canonical mitochondrial protein degradation/quality-control process.

[source: PMID:21264228 "A mitochondrial outer membrane protein NIX interacted with Mieap in a ROS-dependent manner via the BH3 domain of NIX and the coiled-coil domain of Mieap. Deficiency of NIX also completely impaired MALM."]

This is the source of the GOA "mitochondrial protein catabolic process" (GO:0035694, IMP) and
"mitochondrial outer membrane" (GO:0005741, IMP) annotations.

## Viral hijacking of NIX-mediated mitophagy (defense response to virus)

Multiple viruses hijack NIX-mediated mitophagy. SARS-CoV-2 ORF10 binds NIX (and LC3B) to drive mitophagy
and degrade MAVS, suppressing innate immunity; KSHV vIRF-1 likewise activates NIX-mediated mitophagy.

[source: PMID:34845370 "ORF10 was translocated to mitochondria by interacting with the mitophagy receptor Nip3-like protein X (NIX) and induced mitophagy through its interaction with both NIX and LC3B... NIX-mediated mitophagy is responsible for the elimination of spontaneously aggregated MAVS."]

The GOA "defense response to virus" (GO:0051607, IDA, PMID:9973195) actually traces to the 1999 BNIP3alpha
paper, which is about apoptosis/anti-apoptosis-protein interaction, not antiviral defense per se; the
modern antiviral connection is via mitophagy/MAVS turnover (PMID:34845370). The original PMID:9973195 does
not provide direct "defense response to virus" evidence, so that annotation is weakly supported by its
cited reference.

## Localization

UniProt subcellular location: Nucleus envelope; Endoplasmic reticulum; Mitochondrion outer membrane;
Membrane (single-pass). Colocalizes with SPATA18 at the mitochondrion outer membrane.
[source: file:human/BNIP3L/BNIP3L-uniprot.txt "SUBCELLULAR LOCATION: Nucleus envelope. Endoplasmic reticulum. Mitochondrion outer membrane. Membrane"]

The mitochondrial outer membrane is the core functional location. ER localization is reported (and linked
to Ca2+ handling in the Mieap-paper introduction) but is secondary. Nuclear envelope/lamin binding derives
from the original B5/PMID:10381623 study; nucleus / nuclear speck / nuclear envelope annotations are
weakly supported, likely reflecting the disordered N-terminus and the tail-anchor insertion behaviour, and
are not the core functional compartment for the mitophagy receptor role.

## Protein binding annotations

Numerous GO:0005515 "protein binding" and GO:0042802 "identical protein binding" IPI annotations come from
high-throughput interactome papers (16189514, 19060904, 21516116, 25416956, 25910212, 27107012, 28514442,
31515488, 32296183, 33961781, 24981860) and specific studies. "protein binding" is uninformative and is
marked as over-annotated. "identical protein binding"/homodimerization is genuine and informative (NIX
self-associates; UniProt: "Self-associates", IntAct O60238-O60238 NbExp=11; PMID:10381623 reports it
"binds... itself"); homodimerization is retained.

- PMID:10381623: NIX(B5) binds itself and Nip3/BNIP3 -> homodimerization / heterodimerization with BNIP3.
- PMID:22645275: ATP13A2 interactome (α-synuclein) - generic.
- PMID:24316735: TR3/NR4A1 (Nup4A1) autophagic cell death - NIX listed; the UniProt IntAct table records O60238-NR4A1.
- PMID:34845370: SARS-CoV-2 ORF10 (defense/mitophagy, informative for antiviral mitophagy not generic binding).
- PMID:21264221, 21264228: Mieap/SPATA18 (mitochondrial QC).

## Key existing annotation classification summary

CORE (mitophagy receptor / selective autophagy of mitochondria):
- regulation of mitophagy (GO:1901524)
- mitochondrial outer membrane (GO:0005741) localization
- positive regulation of macroautophagy (GO:0016239)
- regulation of protein localization to mitochondrion (GO:1903747)

SECONDARY / NON-CORE:
- apoptosis (positive and negative regulation), mitochondrial fragmentation in apoptosis
- cellular response to hypoxia, negative regulation of programmed cell death
- mitochondrial protein catabolic process (MALM / Mieap)
- defense response to virus
- mitochondrial membrane potential / permeability
- ER, nucleus, nuclear envelope, nuclear speck localizations (secondary/weak)

OVER-ANNOTATED / UNINFORMATIVE:
- protein binding (GO:0005515) - all instances

## Proposed new term
NIX/BNIP3L's defining molecular activity (LIR-dependent Atg8/LC3 binding as a mitophagy receptor) is not
captured by any existing annotation. Candidate: GO:0098780 "response to mitochondrial depolarisation" or
more precisely the molecular function for selective autophagy receptor activity. The most appropriate
existing molecular-function term is GO:0140311 "protein sequestering activity"? No — the canonical term is
mitophagy receptor activity. Existing process term GO:0000423 "mitophagy" (in UniProt DR but not in GOA
seeded set) and GO:1905037 "autophagosome organization" are relevant. I propose adding the molecular
function for the cargo-receptor/Atg8-binding role.

## Falcon deep research findings (2026-06-07)

The Falcon report (BNIP3L-deep-research-falcon.md) reinforces the established mitophagy-receptor core
already in the review, and adds several mechanistic/regulatory findings (mostly 2022-2024) not previously
captured. PMIDs below were resolved from the report DOIs via PubMed and verified by title.

- CONFIRMS (core): NIX is an OMM tail-anchored selective-autophagy (mitophagy) receptor that engages
  ATG8/LC3-GABARAP via its LIR and is central to programmed mitochondrial clearance in erythroid
  maturation; also contributes to basal mitophagy. Consistent with existing GO:1901524 / GO:0005741 /
  PMID:20200478 annotations. "Coordinating BNIP3/NIX-mediated mitophagy in space and time" (PMID:39377319) (Niemi & Friedman 2024 review); [PMID:34597467 Marinkovic & Novak 2021 review].

- NEW (mechanism — initiation beyond LC3 binding): Beyond the LIR, NIX has a minimal essential region
  (MER) that binds and recruits the autophagy effector WIPI2 to mitochondria; both LIR and MER are
  required for robust mitophagy, and the LIR reorganizes WIPI2 into puncta even without ATG8s. This
  places NIX-driven initiation downstream of canonical initiation complexes. "Nix interacts with WIPI2 to induce mitophagy" (PMID:37621214) (Bunker et al. 2023) (EMBO J).

- NEW (negative regulation — receptor turnover): SCF(FBXL4) localizes to the OMM in unstressed cells and
  constitutively ubiquitylates/degrades NIX and BNIP3 to suppress basal mitophagy; an independent CRISPR
  screen of 606 E3 ligases identified VHL and FBXL4 as the strongest negative regulators of basal
  mitophagy (VHL acts indirectly by limiting HIF-1alpha-driven transcription of NIX/BNIP3; FBXL4 acts
  post-translationally). Pathogenic FBXL4 variants fail to degrade NIX/BNIP3, linking dysregulated NIX
  turnover to FBXL4-associated mtDNA depletion syndrome (MTDPS13 / mitochondrial encephalomyopathy).
  "FBXL4 suppresses mitophagy by restricting the accumulation of NIX and BNIP3 mitophagy receptors" (PMID:37161784) (Nguyen-Dien et al. 2023) (EMBO J); "FBXL4 ubiquitin ligase deficiency promotes mitophagy by elevating NIX levels" (PMID:37102372) (Elcocks et al. 2023) (EMBO J). The neddylation inhibitor MLN4924
  (cullin-RING ligase inhibition) elevates NIX/BNIP3 and strongly induces mitophagy (research tool).

- NEW (negative regulation — cofactor): The mitochondrial phosphatase PPTC7 is an essential cofactor for
  SCF(FBXL4)-mediated turnover of BNIP3/NIX. A dual-localized (matrix + OMM) pool of PPTC7 acts as an
  adaptor linking BNIP3/NIX to FBXL4; this turnover function is independent of PPTC7 catalytic
  (phosphatase) activity in one study, and an NIX motif (Arg147-centered) is required for PPTC7 binding.
  Pptc7-KO mice show fully penetrant perinatal lethality with metabolic defects. "Dual-localized PPTC7 limits mitophagy through proximal and dynamic interactions with BNIP3 and NIX" (PMID:38991726) (Wei et al. 2024) (Life Sci Alliance); "PPTC7 antagonizes mitophagy by promoting BNIP3 and NIX degradation via SCF" (PMID:38992176) (Nguyen-Dien et al. 2024) (EMBO Rep).

- NEW (second cargo — pexophagy): NIX is not restricted to mitochondria; it independently localizes to
  peroxisomes and drives pexophagy (selective peroxisome autophagy), e.g. under iron chelation and during
  cardiomyocyte/erythrocyte differentiation; Nix-null mouse tissue has higher peroxisomal content. This
  broadens NIX cargo selectivity beyond mitochondria and is not represented in the current annotation set.
  "BNIP3L/NIX regulates both mitophagy and pexophagy" (PMID:36215693) (Wilhelm et al. 2022) (EMBO J).

- PROVISIONAL / context (do NOT use to change annotations): phosphoregulation of NIX activity
  (Ser34/Ser35 near the LIR enhancing autophagosome recruitment; C-terminal Ser212 tied to monomer-dimer
  equilibrium) and TM-domain dimerization are cited from a 2021 review (PMID:34597467) without primary
  residue-level data in the report; TMEM11 as a spatial restrictor of BNIP3/NIX mitophagy is mentioned in
  the 2024 review (PMID:39377319) but not primary here. A VHL-inhibitor (VH298) pexophagy study
  (Kim et al. 2024, Molecules, doi:10.3390/molecules29020482; 0 citations at time of report) is
  NBR1/ATG5/HIF-1alpha-dependent and only positions NIX as a plausible downstream effector — treat as
  low-confidence/peripheral. The "field2024 role of NIX in calcium/skeletal muscle" item has no resolvable
  journal/PMID and is not used.

Net: the most material, citable NEW additions are the receptor-turnover axis (FBXL4/PPTC7; PMID:37161784,
37102372, 38991726, 38992176), the WIPI2/MER initiation mechanism (PMID:37621214), and pexophagy
(PMID:36215693). These augment but do not contradict any existing annotation action.

## PROTEOSTASIS phase-1 follow-up (2026-09-27)

- Applied the phase-1 recommendation to use existing GO:0140580 "mitochondrion autophagosome adaptor
  activity" for the core NIX mitophagy-receptor MF instead of keeping a bespoke "mitophagy receptor
  activity" `proposed_new_terms` request. The cached PMID:20010802 primary paper directly supports the
  LC3/GABARAP-bridging role.

## 2026-11-04 ORGANELLES ER batch 1 (endoplasmic reticulum rows)

- Rows: GO:0005783 IBA (is_active_in, PTN000795991), IEA GO_REF:0000044 (SL-0095), IDA PMID:10381623. No ER sub-compartment row before this batch.
- IBA: PAINT PTHR15186 PTN000795991 GO:0005783 IBD seeds O60238 (BNIP3L itself) and Q12983 (BNIP3); sound. A separate IBD for GO:0005789 sits at PTN002689498 (seed BNIP3 only; BNIP3L not under it).
- Evidence: [source: PMID:10381623 "localizes in nuclear envelope, endoplasmic reticulum and mitochondria"] (abstract only); [source: PMID:19065046 "Endogenous cardiac NIX and recombinant NIX localize both to the mitochondria and to the ER/SR."] (mouse; fetched this batch); [source: PMID:19065046 "In genetic mouse models, cardiomyocyte ER/SR calcium stores are proportional to the level of expressed NIX."].
- is_active_in verdict: the ER pool does act (ER/SR Ca2+ store control, ER-mitochondria crosstalk in cell death), so is_active_in is defensible for that secondary role; replaces the earlier statement that the qualifier overstates. Qualifier not changed.
- Outcome: all three ER rows KEEP_AS_NON_CORE (consistent). NEW IC GO:0005789 added (TM 188-208, single-pass membrane protein, ER-face Ca2+ function, BNIP3 paralog IBD). MAM and nuclear envelope not asserted. core_functions unchanged.
