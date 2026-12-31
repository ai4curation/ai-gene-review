# HIF1AN (FIH-1) review notes

UniProt Q9NWT6, 349 aa. EC 1.14.11.30 (HIF asparaginyl hydroxylase) and
EC 1.14.11.n4 (ankyrin-repeat Asn/Asp/His hydroxylase). Reviewed as part of the
RGD pathway-ontology campaign, to complete the gene coverage of the
`hif_oxygen_sensing` module. 114 GOA rows, of which ~70 are bare
`GO:0005515` protein binding IPIs.

## What the protein does

FIH is an Fe(II)- and 2-oxoglutarate-dependent dioxygenase of the JmjC/cupin
fold. Its defining reaction is beta-hydroxylation of Asn803 in the C-terminal
transactivation domain (CAD) of HIF-1alpha, which blocks the CAD's interaction
with the p300/CBP coactivators and so switches off HIF transactivation under
normoxia. It therefore acts as the second, activity-directed limb of oxygen
sensing, alongside the EGLN prolyl hydroxylases that control HIF-alpha
stability.

- Asparaginyl hydroxylase identity and cofactor requirement
  [source: PMID:12080085 "Here we show that the protein FIH-1, previously shown to interact with HIF, is an asparaginyl hydroxylase. Like known hydroxylase enzymes, FIH-1 is an Fe(II)-dependent enzyme that uses molecular O(2) to modify its substrate."].
- The hydroxylation is on the beta-carbon of Asn803
  [source: PMID:12215170 "NMR and other analyses of a hydroxylated HIF fragment produced in vitro demonstrate that hydroxylation occurs at the beta-carbon of Asn-803 and imply production of the threo -isomer"].
- Structures with the physiological cofactor and cosubstrate
  [source: PMID:12446723 "we report crystal structures of the asparagine hydroxylase (factor-inhibiting HIF, FIH) complexed with Fe((II)), 2-oxoglutarate cosubstrate, and CAD fragments, which reveal the structural basis of HIF modification"].
- Discovery as a HIF-1alpha-binding repressor of transactivation
  [source: PMID:11641274 "Here, we report the identification of factor inhibiting HIF-1 (FIH-1), a protein that binds to HIF-1alpha and inhibits its transactivation function."].

UniProt records kinetic constants for the recombinant enzyme, including
KM 90 uM for O2 and KM 25 uM for 2-oxoglutarate (PMID:14701857, not in the GOA
set and not cached here), and homodimerisation as essential for catalysis.

## Second substrate class: ankyrin repeat domains

A large body of work shows FIH is not HIF-specific. It hydroxylates conserved
residues in ankyrin repeat domains (ARDs) of many proteins, which is why the
GOA set carries three distinct dioxygenase terms rather than one.

- IkappaB family, the first ARD substrates
  [source: PMID:17003112 "the ARDs of p105 (NFKB1) and IkappaBalpha were shown to be efficiently hydroxylated by FIH at specific Asn residues in the hairpin loops linking particular ankyrin repeats"].
- Aspartate as well as asparagine, on the cytoskeletal ankyrins, including
  endogenous protein
  [source: PMID:21177872 "We show that the ARD of ankyrinR is multiply hydroxylated by FIH both in vitro and in endogenous proteins purified from human and mouse erythrocytes."].
- Histidine, on tankyrase-2
  [source: PMID:21251231 "we report that histidinyl residues within the ankyrin repeat domain of tankyrase-2 can be hydroxylated by FIH. NMR and crystallographic analyses show that the histidinyl hydroxylation occurs at the β-position."].
- MYPT1/PPP1R12A as a further ARD substrate (the basis of the GO:0036140 IMP row)
  [source: PMID:19245366 "In the present study we assay for asparagine hydroxylation in a bioinformatically predicted FIH substrate, the targeting subunit of myosin phosphatase, MYPT1."].

So all three of GO:0036140 ([protein]-asparagine 3-dioxygenase), GO:0062101
(peptidyl-aspartic acid 3-dioxygenase) and GO:0036139 (peptidyl-histidine
dioxygenase) are each directly demonstrated, on separate papers. They are not
redundant with one another: they name three different reactions.

## Zinc: the annotation captures an inhibitor, not a cofactor

`GO:0008270 zinc ion binding` is an IDA from PMID:12446723. That paper's own
abstract calls Zn(II) an inhibitor, used as an Fe(II) surrogate to trap the
active site for crystallography
[source: PMID:12446723 "Together with structures with the inhibitors Zn((II)) and N-oxaloylglycine, analysis of the FIH-CAD complexes will assist design of hydroxylase inhibitors with proangiogenic properties."].
FIH is an Fe(II) oxygenase; substituting Zn(II) into the iron site is standard
practice for crystallising 2OG oxygenases because it blocks turnover. The
binding is real but is not a function the protein evolved for, and reading it
as a zinc-binding activity inverts the paper's meaning. Marked as
over-annotated. The companion `GO:0008198 ferrous iron binding` IDA from the
same paper is correct and is the cofactor the enzyme actually uses.

## Carboxylic acid binding: TCA intermediates in the 2OG pocket

`GO:0031406 carboxylic acid binding` is an IDA from PMID:17135241, a study of
whether TCA-cycle intermediates inhibit the HIF hydroxylases. The structural
result is real
[source: PMID:17135241 "X-ray crystal structures of FIH in complex with Fe(II) and fumarate or succinate revealed similar binding modes for each in the 2OG co-substrate binding site."],
but the paper's finding for FIH is explicitly negative
[source: PMID:17135241 "Under the assay conditions, no significant FIH inhibition was observed by the TCAIs or pyruvate, but fumarate, succinate, and isocitrate inhibited PHD2."].
So the row records that the 2OG cosubstrate pocket will accommodate other small
dicarboxylates, with no demonstrated consequence for FIH. The pocket itself is
functional, so the binding is not wrong; it is peripheral. Note that the
physiologically relevant ligand of that pocket, 2-oxoglutarate, is not itself
annotated in the GOA set.

## Localisation: predominantly cytoplasmic

The one dedicated localisation study reports endogenous protein in the
cytoplasm, unchanged by hypoxia mimetics
[source: PMID:14734545 "Using immunohistochemistry, we showed that both endogenous and transfected FIH-1 are primarily confined to the cytoplasm and remain there under normoxia and following treatment with the hypoxia mimetic, dipyridyl."].
A perinuclear pool is reported in the Mint3 work
[source: PMID:19726677 "Purified Mint3 binds FIH-1 and inhibits the ability of FIH-1 to modify HIF-1alpha in vitro."].
There are also nucleus and nucleoplasm rows. The tension is genuine and worth
stating rather than resolving by fiat: FIH's substrate HIF-1alpha is nuclear
when it acts as a transcription factor, yet FIH itself is reported as
cytoplasmic, which is consistent with CAD hydroxylation happening on
HIF-1alpha before or independently of its nuclear role. The cytoplasm rows are
handled under the project's CYTOPLASM policy: cytosol is asserted elsewhere in
the review (two rows), so the bare cytoplasm rows are uninformative on their
own.

## Notch: a real conflict in the literature

Two papers disagree on whether FIH's hydroxylation of the Notch ARD changes
Notch signalling.

- Negative regulation, with a developmental phenotype
  [source: PMID:18299578 "We show that FIH-1 hydroxylates Notch ICD at two residues (N(1945) and N(2012)) that are critical for the function of Notch ICD as a transactivator within cells and during neurogenesis and myogenesis in vivo. FIH-1 negatively regulates Notch activity and accelerates myogenic differentiation."].
- No effect on canonical signalling; the ARD proteins are instead cast as
  competitive inhibitors of FIH
  [source: PMID:17573339 "AR hydroxylation decreases the extent of ARD binding to FIH while not affecting signaling through the canonical Notch pathway."]
  [source: PMID:17573339 "We propose that ARD proteins function as natural inhibitors of FIH and that the hydroxylation status of these proteins provides another oxygen-dependent interface that modulates HIF"].

Both are from strong groups and both are direct. The GOA `GO:0045746 negative
regulation of Notch signaling pathway` IDA rests on PMID:18299578. It is kept,
but as non-core and with the disagreement recorded, rather than accepted as a
settled core function. This is recorded as a `finding_review` conflict on the
PMID:17573339 side.

## Transcription corepressor activity

`GO:0003714 transcription corepressor activity` carries two IDA rows, from
PMID:11641274 and PMID:12080085. Read closely, the corepressor claim in
PMID:11641274 is made about VHL, not about FIH
[source: PMID:11641274 "we demonstrate that FIH-1 binds to VHL and that VHL also functions as a transcriptional corepressor that inhibits HIF-1alpha transactivation function by recruiting histone deacetylases."].
FIH does repress HIF-1 transactivation, and UniProt records it in a complex
with VHL, HIF1A and HDAC1/2/3, so the term is not false. But FIH's mechanism of
repression is catalytic — it hydroxylates the CAD so p300 cannot bind — and
that mechanism is already captured precisely by GO:0036140. The corepressor
term describes the downstream consequence through a different mechanism
(HDAC recruitment) that the cited papers attribute to VHL. Kept as non-core;
not treated as a core molecular function. Only the abstract of PMID:11641274 is
cached, so this is not pushed as far as a source defect.

## HDAC4/HDAC5 and the Pol II transcription factor binding row

PMID:19071119 is about HDAC4 and HDAC5 enhancing HIF-1alpha transactivation,
and FIH-1 is the factor they displace
[source: PMID:19071119 "In the presence of these HDACs, binding of HIF-1alpha to FIH-1 decreased, whereas binding to p300 increased."].
Although the paper's title foregrounds the HDACs, FIH-1 binding to HIF-1alpha
is directly assayed in it, so the `GO:0061629` (Pol II-specific DNA-binding
transcription factor binding; the partner is HIF-1alpha) and `GO:0000122`
(`acts_upstream_of`) rows are properly supported. This is exactly the case the
project guidance warns about — a title naming other genes is not evidence of
mis-attribution — so no wrong-gene claim is made here.

## Vasculogenesis

`GO:2001214 positive regulation of vasculogenesis` is an NAS on PMID:17636018,
which identifies ASB4 as a FIH substrate in the vascular lineage
"ASB4 is a hydroxylation substrate of FIH and promotes vascular differentiation via an oxygen-dependent mechanism." (PMID:17636018).
The gene doing the promoting in that paper is ASB4; FIH's contribution is to
hydroxylate it. UniProt states the positive direction for FIH
("Positively regulates ASB4 activity, promoting vascular differentiation"),
so there is an author statement behind the NAS. Kept as non-core: the effect is
real but is mediated through a substrate, and vasculogenesis is not what this
enzyme is for.

## Provider research

`just deep-research human HIF1AN --provider perplexity` is unavailable in this
environment (only asta, openscientist and claude_code are configured). The asta
run returned 20 papers, none of which concerns HIF1AN — they are genome
annotation protocols, a tendon pharmacology study, fungal gene prediction and
similar. The artifact is retained verbatim as
`HIF1AN-deep-research-asta.md` per project policy, but it contributed nothing
to this review; everything above comes from the cached publications and the
UniProt record. Its `reference_review` records `relevance: NONE`.
