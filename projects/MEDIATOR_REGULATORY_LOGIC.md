---
title: "Mediator regulatory logic"
maturity: SCOPING
tags: [BIOLOGY_DOMAIN]
index_group: MAMMAL
species: [human]
# Words on this page that collide with gene symbols: ARC and CKM name the
# activator-recruited cofactor preparation and the CDK8 kinase module, GLP-1 is
# the peptide hormone and not the worm receptor, Drp1 and SREBP are quoted as
# mammalian proteins, and "act" is an ordinary verb here.
autolink_exclude: [ARC, CKM, "GLP-1", "glp-1", Drp1, SREBP, act]
genes: [MED1, MED4, MED6, MED7, MED8, MED9, MED10, MED11, MED12, MED12L, MED13, MED13L, MED14, MED15, MED16, MED17, MED18, MED19, MED20, MED21, MED22, MED23, MED24, MED25, MED26, MED27, MED28, MED29, MED30, MED31, CDK8, CDK19, CCNC]
description: Is there a subunit-to-transcription-factor code in Mediator, and what regulatory logic do the human subunits actually implement?
---

# Mediator regulatory logic

**Bottom line:** there are real preferred contacts between individual Mediator
subunits and individual transcription factors, but they do not add up to a
lookup table, and the evidence behind them is lopsided in a way that matters for
curation. Subunit-to-activator **binding** is often mapped to a domain or a
residue; subunit-specific **function** almost never is, because nearly every
coactivator assay in the human literature was done on a purified multisubunit
preparation. Most of what deserves to be called regulatory logic sits elsewhere:
a structural switch at initiation built from the kinase module, a single
scaffold subunit (MED14) that confers polymerase binding on the whole complex, a
single surface (MED26) that swaps initiation factors for elongation factors, and
direct phosphorylation of the coactivator itself by at least four signalling
kinases. Written 2027-01-02 from the review of the 26 human subunits that had no
review; see [what this means for reviews](#what-this-means-for-reviews).

## The question

> What is known about combinatorics of complex members and TFs? And broader
> regulatory logic?

## The evidence is lopsided: binding versus function

This is the first thing to say, because it constrains everything below.

Reviewing all 33 human subunits made one pattern inescapable: the assays behind
`GO:0003712` and `GO:0003713` are assays of **complexes**, not of subunits.
Human Mediator was purified under half a dozen names and tested as a unit
[source: PMID:9989412 "Immunodepletion studies confirm that these subunits have an essential cofactor function."],
and the one preparation that was affinity-purified to homogeneity had no
activity by itself at all
[source: PMID:10882111 "Furthermore, affinity-purified PC2, which lacks independent activity, acts in synergy with USA-derived coactivators PC3/topoisomerase I and PC4 to mediate the effects of a variety of activators"].

So a subunit-to-activator contact being real does not establish that the contact
is what makes the output gene-specific. MED25 is the clearest case of the gap:
its binding to VP16 and to ETS factors is mapped to specific surfaces
[source: PMID:28728983 "The AD binds to a single site on MED25 and the DBD interacts with three MED25 sites, allowing for simultaneous binding of both domains in full-length ETV4."],
while the claim that MED25 confers *retinoid selectivity* on the complex rests on
knockdown and reporter assays. Both may well be true. They are not equally
established, and a GO annotation flattens the difference.

## The initiation switch

The best-evidenced piece of regulatory logic is a structural gate, and it is
built from the dissociable kinase module rather than from the core.

1. **The module blocks polymerase recruitment.** It docks on core Mediator
   through MED13, and that occludes Pol II
   [source: PMID:19240132 "Structural and biochemical studies confirm the CDK8 submodule binds the Mediator leg/tail domain via the Med13 subunit, and this submodule-Mediator association precludes pol II recruitment."].
   The block is structural, not catalytic: it needs MED12 and MED13 but not
   kinase activity
   [source: PMID:19240132 "Med12 and Med13 are critical for subcomplex-dependent repression, whereas CDK8 kinase activity is not"].
2. **A disordered segment is the physical occluder, and a nuclear receptor moves
   it.** A large intrinsically disordered region of MED13 blocks both MED26 and
   the polymerase C-terminal domain
   [source: PMID:38955181 "Biochemical analysis of CKM-MED showed that the CKM blocks binding of the RNA Pol II carboxy-terminal domain (CTD), preventing RNA Pol II interaction."],
   and receptor binding lifts that restriction in a MED26-dependent way
   [source: PMID:38955181 "This restriction is eliminated by nuclear receptor (NR) binding to CKM-MED, which enables CTD binding in a MED26-dependent manner."].
3. **Catalysis helps release the gate.** In yeast, Cdk8 kinase activity loosens
   the module's own grip on the core
   [source: PMID:33933450 "We further showed that the Cdk8 kinase activity of the CKM weakened CKM-cMed interaction, thereby facilitating dissociation of the CKM and enabling mediator to bind the PIC in order to stimulate transcription initiation."].

Within the module the division of labour is equally specific: MED12, not MED13,
switches the kinase on
[source: PMID:19047373 "we identify Med12--but not Med13--to be essential for activating the CDK8 kinase"],
and the uterine-fibroid mutation hotspot in MED12 exon 2 disrupts exactly that
activation, for CDK19 as well as CDK8
[source: PMID:29440396 "Herein, we show that MED12 allosterically activates CDK19 and that UF-linked exon 2 mutations in MED12 disrupt its CDK19 stimulatory activity."].

So the module is an AND-gate on initiation whose inputs are module occupancy,
receptor binding and its own catalysis — and whose best-known disease mutations
hit the activation step rather than the kinase.

## MED14 is the bridge, molecularly

"Mediator bridges activators and polymerase" is usually said of the complex.
Reconstitution localises it to one subunit. Head and middle modules assemble
stably and are inert; function appears only when MED14 joins
[source: PMID:25383669 "Whereas the reconstituted head and middle modules can stably associate, basal and coactivator functions are acquired only after incorporation of MED14 into the bimodular complex."],
and the reason is polymerase binding
[source: PMID:25383669 "This results from a dramatically enhanced ability of MED14-containing complexes to associate with Pol II."].
The contact has since been narrowed to the subunit's N-terminal half and to a
named polymerase subunit
[source: PMID:41110510 "This complex directly interacts with the RPB1 subunit of Pol II and is required for recruiting Pol II to core promoters."].

This is why the MED14 review proposes `GO:0000993` RNA polymerase II complex
binding as a `NEW` row: it is one of the few places where a function belongs to
the subunit rather than to the assembly.

## MED26 is the initiation-to-elongation switch

MED26 carries overlapping docking sites for the general initiation machinery and
for elongation complexes
[source: PMID:21729782 "We identify in the conserved N-terminal domain of MED26 overlapping docking sites for SEC and a second ELL/EAF-containing complex, as well as general initiation factor TFIID."],
and the structure shows the overlap is literal — the same groove
[source: PMID:28893534 "EAF1 (239-268) and TAF7 (205-235) peptide interactions were both mapped to the same groove formed by H3 and H4 helices of MED26-NTD."].
One surface cannot hold both, so exchange is the transition. MED26 also brings
the little elongation complex to a subset of snRNA genes
[source: PMID:25575120 "Here we show that the human Mediator subunit MED26 plays a role in the recruitment of LEC to a subset of snRNA genes through direct interaction of EAF and the N-terminal domain (NTD) of MED26."].

MED26 was the only subunit whose elongation annotation survived review on its
own evidence; for every other subunit the elongation rows trace to a
complex-depletion experiment that cannot separate initiation from elongation.

## Mediator is itself a signalling substrate

Signalling does not only act on the transcription factors. At least four kinases
write onto the coactivator, and in one case the target is complex composition
rather than activity.

| Site | Kinase | Input | Source |
|---|---|---|---|
| MED14 Ser986 | ERK | mitogens, at immediate-early genes | [source: PMID:24049075 "Here we report that MED14, a core subunit of the Mediator, is a bona fide ERK substrate and identify serine 986 (S986) within a serine-proline rich region of MED14 as the major ERK phosphorylation site."] |
| MED14 Ser983 | PKA | GLP-1 receptor agonists in beta cells | [source: PMID:41779793 "Exposure to Exendin-4 and other GLP-1 receptor agonists stimulates sustained phosphorylation of Med14 at Ser983, which corresponds to a conserved PKA recognition site."] |
| MED17 Ser53 | CK2 | insulin, at lipogenic promoters | [source: PMID:28223413 "Moreover, we showed that MED17 was phosphorylated at Ser53 by casein kinase 2 (CK2) in the livers of fed mice or insulin-stimulated hepatocytes, but not in the livers of fasted mice or untreated hepatocytes."] |
| MED1 | ERK | promotes MED1 joining the complex | [source: PMID:18391015 "We show that MED1 directly binds to the MED7 subunit and that ERK phosphorylation of MED1 enhances this interaction."] |

The MED1 case is the most interesting, because MED1 is present in only a
subpopulation of Mediator. Signalling there controls **which subunits are in the
complex**, not what the complex does once assembled.

A fifth site works by gating a factor contact rather than complex membership.
MED15 Thr603 is phosphorylated by CDK1 downstream of TGF-beta
[source: PMID:40825935 "Transforming growth factor-β selectively induces CDK1-mediated MED15 T603 phosphorylation to control SASP gene expression."],
and the modification decides whether a transcription factor can bind
[source: PMID:40825935 "Mechanistically, forkhead box protein A1 preferentially binds to unphosphorylated but not phosphorylated MED15 at T603 to suppress SASP gene expression."].
Phospho-mimicking and phospho-dead mutants have opposite effects on senescence
[source: PMID:40825935 "The MED15 T603 dephosphorylated mutant (T603A) inhibits the SASP and cell senescence, whereas the T603 phosphorylation-mimicking mutant (T603D) has the opposite effect."].
That is the closest thing in this literature to a switch that makes one
subunit-factor contact conditional on a signal.

## The subunit-to-factor map, as far as it goes

| Subunit | Partner | What is mapped |
|---|---|---|
| MED15 | SREBP | a KIX-like three-helix bundle, by NMR [source: PMID:16799563 "Structural analysis of the SREBP-binding domain in ARC105 by NMR revealed a three-helix bundle with marked similarity to the CBP/p300 KIX domain."] |
| MED15 | SMAD2/3 | required for TGF-beta, Activin and Nodal signalling [source: PMID:12167862 "Here we show that ARC105, a component of the activator-recruited co-factor (ARC) complex or the metazoan Mediator complex, is essential for TGF beta/Activin/Nodal/Smad2/3 signal transduction."] |
| MED23 | ELK1 | a 3.0 Angstrom structure, plus an allosteric change on the far face [source: PMID:40263353 "Binding of Elk-1 induces allosteric changes in MED23 that propagate to the opposite face of the subunit, resulting in the dynamic behavior of a 19-residue segment, which alters the molecular surface of MED23."] |
| MED25 | VP16, ETV1/4/5 | three distinct surfaces, multivalent (quoted above) |
| MED25 | retinoic acid receptor | a C-terminal LxxLL motif [source: PMID:17641689 "We isolated MED25, which associates with retinoic acid (RA)-bound retinoic acid receptor (RAR) through the C-terminal nuclear hormone receptor (NR) box/LxxLL motif, and increases RAR/RXR-mediated transcription."] |
| MED17 | p53, VP16 | direct contact with the isolated subunit [source: PMID:10198638 "In parallel with ligand-dependent interactions of nuclear receptors with the TRAP220 subunit, p53 and VP16 activation domains interact directly with a newly cloned TRAP80 subunit."] |
| MED19 + MED26 | REST/NRSF | a composite, synergistic interface [source: PMID:19049968 "Here, we identify the MED19 and MED26 subunits in Mediator as direct physical and synergistic functional targets of REST."] |
| MED20 | C/EBP-beta | bridges the factor to polymerase at *PPARG* [source: PMID:34233190 "Chromatin immunoprecipitation sequencing (ChIP-seq) analysis reveals that MED20 organizes the early adipogenic complex by bridging C/EBPβ and RNA polymerase II to promote transcription of the central adipogenic factor, PPARγ."] |
| MED1 | nuclear receptors | LxxLL boxes, ligand-dependent |
| MED16 | NRF2 | required for NRF2 target induction, and specifically so [source: PMID:26572828 "Disruption of Med16 significantly attenuated the electrophile-induced expression of NRF2 target genes but did not affect hypoxia-induced gene expression, suggesting a specific requirement for MED16 in NRF2-dependent transcription."] |

Two cautions on reading this table. First, it is a **binding** map; see the
asymmetry above. Second, it is heavily biased by what has been looked for:
MED9, MED10, MED11, MED18, MED21, MED22 and MED31 have no named factor partner
here, which is an absence of experiments rather than a demonstrated absence of
contacts.

## Paralogs change the mode, not just the dose

The kinase module's three paralog pairs (CDK8/CDK19, MED12/MED12L,
MED13/MED13L) allow eight assemblies, and which ones exist in cells is not
established. Where the pair has been compared carefully, the difference is not
quantitative: in the interferon-gamma response CDK8 and CDK19 act through
different mechanisms, one catalytic and one structural
[source: PMID:31495563 "Unexpectedly, CDK8 and CDK19 regulated different gene sets via distinct mechanisms."].
Both also stabilise their shared cyclin without catalysis
[source: PMID:37378433 "both enzymes protected their binding partner cyclin C from proteolytic degradation in a kinase-independent manner"].

A kinase-independent role for a kinase is worth flagging for curation: it means
a CDK19 phenotype is not evidence for CDK19 kinase activity.

## Selective dependence, and bypass

Mediator is required for polymerase II transcription in extracts
[source: PMID:11559591 "The removal of human Mediator abolished transcription by RNA polymerase II."],
but in cells its acute loss is selective: it hits cell-identity circuits hardest
[source: PMID:32483291 "This was accompanied by a selective and pronounced disruption of cell-type-specifying transcriptional circuits, whose constituent genes featured exceptionally high rates of Pol II turnover."],
while other genes are buffered by a compensatory mechanism acting on pause
release
[source: PMID:32483291 "Maintenance of transcriptional activity at these genes was linked to an unexpected CDK9-dependent compensatory feedback loop that elevated Pol II pause release rates across the genome."].
Some enhancers do not need the core scaffold subunit at all
[source: PMID:35650434 "Some enhancers were insensitive to the depletion of the core Mediator subunit MED14 or the bromodomain protein BRD4 and regulated distinct transcriptional programmes."].

So "Mediator is a general coactivator" and "Mediator loss has specific
consequences" are both true, and the reconciliation is buffering plus bypass
routes rather than a restricted target set.

## Not every subunit role is a Mediator role

Several subunits have documented lives outside the complex, which matters before
reading any subunit phenotype as a transcription phenotype:

- **CCNC** drives mitochondrial fission under stress, independently of CDK8
  [source: PMID:25609094 "To regulate fission, a portion of cyclin C translocates from the nucleus to the cytoplasm, where it associates with Drp1 and is required for its enhanced mitochondrial activity in oxidatively stressed cells."].
- **MED19** has a Mediator-independent nucleolar pool
  [source: PMID:41414671 "Here, we uncover a previously unrecognized function whereby MED19 localizes to the nucleolus independently of the Mediator complex."].
- **MED28** was isolated as a cytoskeletal partner of merlin
  [source: PMID:15467741 "Magicin, similar to merlin, associates with the actin cytoskeleton as determined by cofractionation, immunofluorescence and electron microscopy."].
- **MED15** forms nuclear condensates through a glutamine-rich disordered region
  [source: PMID:34789250 "We identified two regions that are required to form Med15 nuclear condensates: the glutamine-rich intrinsically disordered region (IDR) and a short downstream hydrophobic motif."].

## What this means for reviews

1. **Put coactivator activity on the complex.** Use
   `contributes_to_molecular_function` for `GO:0003713` unless the activity was
   assayed on the isolated subunit. In the 26 reviews this applied to every
   subunit; MED1 and MED25 keep their own activator-binding functions because
   those were assayed on the isolated protein.
2. **A mapped contact earns a binding term, not a process term.** MED23-ELK1 and
   MED25-RAR support activator-binding functions. They do not, by themselves,
   support a subunit-specific process annotation for the genes those factors
   regulate.
3. **Do not read a propagated elongation row as elongation evidence.** Only
   MED26 has elongation-specific evidence; the rest trace to complex depletion.
4. **A kinase-module phenotype is not a kinase phenotype.** CDK19's
   interferon-gamma role and both kinases' stabilisation of cyclin C are
   kinase-independent.
5. **Check whether a subunit phenotype is a Mediator phenotype** before
   annotating it as transcriptional, given the moonlighting above.

## Open questions

- There is still **no systematic human map of factor by subunit by gene**. A 2026
  preprint models many activation-domain-to-tail contacts with AlphaFold 3, but
  it is computational and awaits experimental test.
- Which paralog combinations of the kinase module exist in which cells.
- How much of the binding detail generalises: much of the mechanistic work on
  activator binding is on yeast Med15, whose human counterpart MED15 is only
  partly analogous.
- Whether condensate formation causes activation or accompanies it.

## Sources and depth

Every claim on this page is quoted from a paper cached in `publications/`, and
`just validate-quotes` checks each quote verbatim against its cached source.
Depth is mixed: the reconstitution, structural, signalling and
selective-dependence papers were read as full text, while a number of the
factor-partner papers are abstract-only in the cache, so those quotes are
abstract sentences. The subunit reviews themselves record the per-row evidence.
