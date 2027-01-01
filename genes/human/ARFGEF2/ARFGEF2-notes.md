# ARFGEF2 (BIG2) — review notes

Human `ARFGEF2` / `Q9Y6D5` / BIG2_HUMAN, 1785 aa, `PE 1: Evidence at protein level`.
Sec7 domain 654–785; DCB region 2–224; HUS region 508–528
(`file:human/ARFGEF2/ARFGEF2-uniprot.txt`). Two PDB entries, `3L8N` and `3SWV`,
both covering only 635–836 — i.e. the Sec7 catalytic module; nothing structural
outside it.

## What the protein does

BIG2 is one of the three human brefeldin A-sensitive large ArfGEFs (GBF1, BIG1,
BIG2). It was cloned alongside BIG1 from human brain and shown biochemically to
be a GEF: *"BIG2, synthesized as a His6 fusion protein in Sf9 cells, accelerated
guanosine 5'-3-O-(thio)triphosphate binding by recombinant ARF1, ARF5, and ARF6.
It activated native ARF (mixture of ARF1 and ARF3) more effectively than it did
any of the nonmyristoylated recombinant ARFs. BIG2 activity was inhibited by BFA
in a concentration-dependent manner but not by B17, a structural analog without
effects on Golgi function."* [PMID:10212200]. The *in vivo* substrate preference
is class I ARFs: *"We also have shown that BIG2 has an exchange activity toward
class I ARFs (ARF1 and ARF3) in vivo and inactivation of either ARF exaggerates
the BIG2(E738K)-induced tubulation of endosomal membranes."* [PMID:15385626].

`E738K` is the catalytically dead Sec7 mutant used throughout this literature;
UniProt records its phenotype as *"E->K: Disturbs membrane organization at the
TGN, impairs association of the AP-1 complex and GGA1 with the TGN membranes."*
(`file:human/ARFGEF2/ARFGEF2-uniprot.txt`).

Two localisations, two jobs:

- **trans-Golgi network** — recruits AP-1 and GGA clathrin adaptors via ARF
  activation.
- **recycling endosome** — *"we have revealed that another population of BIG2 is
  associated with the recycling endosome and found that expression of a
  catalytically inactive BIG2 mutant, E738K, selectively induces membrane tubules
  from this compartment"* [PMID:15385626]; and the transferrin-receptor result,
  *"Tfn release appeared unaffected by BIG1 siRNA but was significantly slowed
  from cells treated with BIG2 siRNA alone or plus BIG1 siRNA"* [PMID:16477018].

The BIG1/BIG2 division of labour is explicit and experimentally direct:
*"BIG1 is required to maintain the normal morphology of the Golgi; BIG2 is
important for endosomal compartment integrity and cannot replace the function of
BIG1 in Golgi organization."* [PMID:20360857].

Non-catalytic side: BIG2 is an A-kinase anchoring protein with three R-subunit
binding regions — *"Residues 27-48 (domain A) interacted with RI alpha and RI
beta, 284-301 (domain B) interacted with RII alpha and RII beta, and 517-538
(domain C) interacted with RI alpha, RII alpha, and RII beta."* [PMID:12571360].
Note that domains A/B/C sit in the DCB/HUS half of the protein, well N-terminal
of the Sec7 domain (654–785) — the AKAP function is *not* a property of the
catalytic module.

## The single biggest structural fact about this GOA set

**20 of the 66 GOA rows (13 distinct GO terms) are projections from rat Arfgef2
`Q7TSU1`, and 17 of them rest solely on one paper, `PMID:15198677`** — arriving
twice, once as UniProt ISS (`GO_REF:0000024`) and once as Ensembl Compara IEA
(`GO_REF:0000107`). See `file:human/ARFGEF2/ARFGEF2-bioinformatics/RESULTS.md` §1.

`Q7TSU1` is the genuine rat ortholog (BIG2_RAT, Swiss-Prot, 1791 aa vs the human
1785 aa), so the *form* of the transfer is legitimate; what is worth recording is
that a third of the human annotation set has a single point of failure, and that
two pipelines double-count it.

The donor paper is a real BIG2 study: *"BIG2 is present in both inhibitory
GABAergic synapses that contain GABA(A)Rs and in asymmetric excitatory
synapses."* and *"BIG2 is also present in vesicle-like structures in the
dendritic cytoplasm, sometimes colocalizing with GABA(A)Rs."* [PMID:15198677].
It also carries the GABA(A)R β-subunit interaction and the ER-exit result:
*"In transfected human embryonic kidney cell line 293 cells, BIG2 promotes the
exit of GABA(A)Rs from endoplasmic reticulum."* [PMID:15198677] — note that the
ER-exit experiment was done in **human HEK293 cells**, while the synaptic
localisation is rat brain EM.

**The projection discriminator came back negative**, and that is a finding worth
stating: `PMID:15198677` annotates only **2 entities** in all of GOA (rat Arfgef2
and rat Gabrb3), so this is per-gene curation at figure granularity, not a
complex-membership phenotype distributed across subunits. The synapse rows are
therefore kept, as non-core.

### The one row inside that block I cannot reconcile

`GO:0005879 axonemal microtubule`. Three observations, none individually
decisive:

1. `PMID:15198677`'s abstract describes hippocampal neurons, the TGN, dendritic
   vesicle-like structures and synapses. There is no ciliary or flagellar
   content in it at all. The full text is subscription-only (Europe PMC reports
   `isOpenAccess: N`, `inEPMC: N`, no PMC id), so I could not read the figure
   the annotation rests on.
2. The **rat UniProt entry's own `SUBCELLULAR LOCATION` section, curated from the
   same paper**, records the generic *"Cytoplasm, cytoskeleton"* and lists no
   cilium, axoneme or flagellum anywhere.
3. A measured census (RESULTS.md §6) over 13 accessions — the four human large
   ArfGEFs, with accessions **derived by gene-name lookup** rather than written
   by hand, plus the nine proteins resolvable from this gene's WITH/FROM column
   — finds exactly **one** cilium-compartment holder among the large ArfGEFs,
   and it is ARFGEF2 itself by this very projection. (The first pass of that
   script hardcoded `Q9Y678` as GBF1; it is **COPG1**. The conclusion survived,
   the cohort did not, which is why the accessions are now derived and the
   resolved gene symbol is asserted against the one sought.)

The related, non-ciliary observation that *does* exist for human BIG2 is
cytoplasmic-microtubule and centrosome association: *"endogenous BIG2 and Exo70
in HepG2 cells were visualized at Golgi membranes and apparently at the
microtubule-organizing center (MTOC). Both were identified in purified
centrosomes."* [PMID:15705715].

**And the census returned one result that cuts against my own argument, which is
reported rather than suppressed: EXOC7/Exo70 — the exocyst subunit BIG2 binds and
co-localises with at the MTOC — itself carries `GO:0036064` ciliary basal body.**
BIG2 therefore has a documented partner at the ciliary base, even though BIG2 has
never been looked for there. That does not rescue *axonemal microtubule*, which is
a different compartment from the basal body, but it is exactly why the right
action is to flag and measure rather than to delete, and it is the motivation for
the first suggested experiment.

I have **not** asserted the rat IDA is wrong — I cannot see what the curator saw.
The two human rows are ISS and Compara IEA, so I marked those as over-annotated
and filed the rat row for re-examination as a suggested question.

## `GO:0017022 myosin binding` — right term, wrong evidence chain

`PMID:15644318` is titled *"BIG1 is a binding partner of myosin IXb and regulates
its Rho-GTPase activating protein activity"*, and its abstract is BIG1
throughout: *"Through the yeast two-hybrid screening using the tail domain of
myosin IXb as bait we found BIG1, a guanine nucleotide exchange factor for
ADP-ribosylation factor (Arf1), as a potential binding partner for myosin IXb."*
and *"The interaction between myosin IXb and BIG1 was demonstrated by
co-immunoprecipitation of endogenous myosin IXb and BIG1 with anti-BIG1
antibodies in normal rat kidney cells."* [PMID:15644318].

Querying GOA by that reference (RESULTS.md §2) shows it annotates 7 entities with
18 annotations: **6 on human ARFGEF1**, **0 on human ARFGEF2**, and exactly one
BIG2-family row anywhere — `GO:0017022` on **rat** Arfgef2. Human ARFGEF2's
myosin-binding row is the Compara projection of that single rat row.

**But the term is independently true of BIG2**, from a different paper:
*"Reciprocal coimmunoprecipitation of endogenous HeLa cell BIG1 and BIG2 with
myosin IIA was demonstrably independent of Arf guanine nucleotide-exchange factor
activity"* and, for direct binding, *"After incubation of in vitro-synthesized
BIG2 and NMHC IIA, BIG2 IP collected approximately 1% of added NMHC IIA"*
[PMID:23918382]. So the row is kept (non-core) and the recommendation is to
**re-reference it to `PMID:23918382` with human evidence** rather than delete it.

**And the limitation, stated in the same terms as the axoneme row above:**
`publications/PMID_15644318.md` has `full_text_available: false`. The
by-reference census shows **what curators did, not what the full text contains**,
and the rat `GO:0017022` row is an experimental IPI made by someone who read the
paper. Nothing here contradicts it. The defect being reported is on the *human*
side — ARFGEF2's only support for this term is a non-experimental projection of a
single rat row while better, directly human evidence exists uncited — which is
why the `propagation_review` is `EVIDENCE_CIRCULAR_OR_REDUNDANT` with the rat
source left `UNRESOLVED`, not `SOURCE_BAD`. The section heading calls the chain
wrong; it does not call the rat curator wrong.

The same paper draws a clean paralog line that should not be blurred: *"Despite
>70% sequence identity of the two C fragments, no interaction of BIG2-C with
MYPT1 or PP1cδ was detected"* [PMID:23918382]. BIG1 binds the phosphatase
directly; BIG2 binds BIG1 and myosin IIA.

*(Cross-gene note, offered as a claim and not a fact: human ARFGEF1 carries
`GO:0005096 GTPase activator activity` IDA from `PMID:15644318`, whose result is
that BIG1 **inhibits** myosin IXb's GAP activity — *"the GAP activity of myosin
IXb was significantly inhibited by the addition of BIG1 with IC(50) of 0.06
microm"*. ARFGEF1's separate `GO:0034260 negative regulation of GTPase activity`
IDA from the same paper reads the direction the other way. That is ARFGEF1's row,
not this gene's, and the ARFGEF1 review was still an unmodified stub when this
was written, so it is raised as a question rather than acted on.)*

## `GO:0032760` — a receptor/ligand conflation

`PMID:17276987` is about **TNFR1**, the *receptor*: *"We conclude that the
association between BIG2 and TNFR1 selectively regulates the extracellular
release of TNFR1 exosome-like vesicles from human vascular endothelial cells via
an ARF1- and ARF3-dependent mechanism."* [PMID:17276987]. Nothing in it measures
production of the TNF cytokine, and the mechanism it does report is explicitly
*not* proteolysis: *"neither BIG2 nor BIG1 was required for the IL-1beta-induced
proteolytic cleavage of TNFR1 ectodomains"* [PMID:17276987].

`GO:0032760` is *positive regulation of tumor necrosis factor production*, whose
parent `GO:0032680` is about the appearance of TNF itself. The paper's own framing
is that released TNFR1 *"can bind and modulate TNF bioactivity"* — a soluble
decoy receptor, if anything an antagonist. Querying GOA by this reference returns
exactly 2 annotations on 1 entity, both on ARFGEF2, so this is one curator's term
choice and not a propagated error.

Replacement proposed: `GO:1903553 positive regulation of extracellular exosome
assembly`, which is what the constitutive-release result measures.

## Coverage, not over-annotation — the disease-gene trap inverted

The union of the UniProt `RX` list and the affinage citation list is 43
literature PMIDs. **26 produce zero GO annotations anywhere in GOA; 33 produce
zero on ARFGEF2** (RESULTS.md §4). The silent set includes the founding disease
paper [PMID:14647276], the myosin-phosphatase scaffold paper [PMID:23918382],
integrin β1 recycling and migration [PMID:22908276], Filamin A transport
[PMID:16320251], the AP-1/GGA dominant-negative papers, PP1γ regulation, the
RIIβ/TNFR1 AKAP paper, the DCB/HUS homodimer paper, β-catenin S675, and dendritic
Golgi deployment.

Meanwhile GOA carries **no** cerebral-cortex, neuron-migration, neural-progenitor
or heterotopia term for ARFGEF2 at all. The over-annotation-from-pathology
failure mode was specifically looked for and **is not present**. This is the
"uncharacterised rather than over-annotated" diagnosis.

**I deliberately did not propose a neurodevelopmental BP term.** The cell-biology
in [PMID:14647276] rests on brefeldin A (which inhibits GBF1 and BIG1 as well as
BIG2) and on a dominant-negative construct (BIG1 and BIG2 are in the same
macromolecular complex, [PMID:10716990]), so neither isolates BIG2, and the
human genetics establishes a *disease*, not a molecular process. The PVNH2
material belongs in the gene description as disease context and in
`suggested_questions`, not in `existing_annotations`.

The two NEW rows I did propose both come from **human** siRNA experiments in
HeLa cells with reversal controls, so the evidence code is IMP and the species is
right:

- `GO:0051497 negative regulation of stress fiber assembly` — *"Stress fibers
  were significantly more prominent after BIG1 or BIG2 depletion than in control
  cells"* [PMID:23918382].
- `GO:0030335 positive regulation of cell migration` — *"Motility of HeLa cells
  transfected with BIG1 or BIG2 siRNA was significantly impaired relative to that
  of cells transfected with NT siRNA, and overexpression of BIG1 or BIG2,
  full-length or C fragment, but not N or S fragments, reversed those effects"*
  [PMID:23918382], corroborated independently by *"Treatment of HeLa cells with
  BIG2 siRNA resulted in perinuclear accumulation of integrin β1 and its delayed
  return to the cell surface. Motility of BIG2-depleted cells was simultaneously
  decreased"* [PMID:22908276].
- `GO:0034067 protein localization to Golgi apparatus` — *"we have demonstrated
  that AMY-1 is associated with the TGN through interacting with BIG2 but not
  with BIG1 using an RNA interference approach"* [PMID:16866877].

## `GO:0005085` is already maximal

`GO:0005086` *ARF guanyl-nucleotide exchange factor activity* **no longer exists
as a distinct term**: QuickGO's `complete` record for `GO:0005085` lists
`GO:0005086`–`GO:0005090`, `GO:0008321`, `GO:0008433`, `GO:0016219`, `GO:0016220`,
`GO:0017034`, `GO:0017112`, `GO:0017132`, `GO:0019839` and `GO:0030676` among its
`secondaryIds` — every substrate-specific GEF term was merged in. So there is no
child to propose, and proposing one would recreate what GO deliberately merged.
The ARF1/ARF3 preference is recorded machine-readably instead, via
`core_functions[].substrates` and a `has_input` (`RO:0002233`) extension.

The `GO:0005085` IBA node is also genuinely heterogeneous — GNOM, Sec71, garz,
cytohesins, PSD/PSD3, IQSEC2, yeast GEA1/GEA2/SEC7/MON2/SYT1 — so the general
term is the LCA of the donor set, not lazy curation. `GRANULARITY_MISMATCH` does
not apply.

## Per-partner disposition of the 10 `GO:0005515` rows

Decided per partner, not per gene (all partner accessions resolved to reviewed
canonical entries of the expected length — no TrEMBL or ORFeome substitutions):

| partner | rows | disposition |
|---|---|---|
| `Q9Y6D6` ARFGEF1 | 4 (`PMID:10716990`, `19332778`, `22084092`, `35271311`) | real and heavily replicated (UniProt `NbExp=14`); still uninformative as `protein binding` → REMOVE the generic rows, keep the fact in `core_functions.in_complex` |
| `Q99417` MYCBP | 4 (`PMID:16866877`, `33961781`, `35271311`, `40205054`) | one targeted study plus three orthogonal proteome-scale screens; MODIFY to the functional consequence (`GO:0034067`) rather than keep `protein binding` |
| `Q9UPT5-1` EXOC7 | 1 (`PMID:15705715`) | real (Y2H + co-IP of *in vitro*-translated fragments), but no informative MF term exists for exocyst binding → REMOVE as uninformative |
| `Q14432` PDE3A | 1 (`PMID:19332778`) | real, part of the AKAP/cAMP module → REMOVE as uninformative, function captured by `GO:0034237` |

`GO:0005515` removal here means "the generic term carries no functional
information", not "the interaction is false" — each interaction is stated in the
`reason` and, where it supports one, in a replacement term.

## MON2 has the family's DCB and HUS modules but not the catalytic domain

The `GO:0005085` IBA node's heterogeneity is the reason the general term is the
LCA, and one donor makes that concrete. Measured against UniProt rather than
asserted:

| protein | SEC7 `Domain` feature | Pfam |
|---|---|---|
| `P11075` yeast SEC7 | `824..1010` | PF20252, PF16213, **PF01369**, PF09324, PF12783 |
| `Q9Y6D5` human ARFGEF2 | `654..785` | PF20252, PF16213, **PF01369**, PF09324, PF12783 |
| `P48563` yeast MON2 | **none** | PF16213, PF16206, PF12783 — **no PF01369** |

MON2 keeps DCB (PF16213) and HUS (PF12783) and lacks the catalytic Sec7 domain.
It nevertheless holds `GO:0005085` itself, by ISS + IGI + IPI from
`PMID:12052896` (SGD) — which is an observation about MON2's own record, not an
argument about ARFGEF2, and is recorded that way.

## Things I checked that came back negative

- **Retraction / erratum check.** None of the PMIDs relied on here carries a
  retraction, erratum or expression-of-concern notice in its cached PubMed
  record.
- **Non-numeric PMID tokens in the affinage record.** None; all 24 citations are
  numeric PubMed ids.
- **affinage recall.** The record is good on this gene (24 citations, all real),
  but it did **not** surface `PMID:15198677` — the rat paper behind 17 of the 66
  GOA rows — nor `PMID:15644318`, the BIG1/myosin-IXb paper behind the myosin
  row. Both were found only by resolving WITH/FROM and querying QuickGO by
  reference. Its `## Citations` list has no `gates_passed` key at all; the
  frontmatter reports `faith_pct: 100.0` and `self_evaluation_pairwise: win`,
  which are precision signals and say nothing about recall.
- **Complex-projection check** on the synapse block: negative (2 entities).
- **A species-misdirection hypothesis that did NOT confirm.** `PMID:11809827`
  (Zhao, Lasell & Melançon 2002) is the second rat reference behind the
  `GO:0005802` transfer. It annotates exactly 2 entities, both rat, and **zero**
  on either human protein — which looked like it might be a human experiment
  annotated to rat and then projected back. It is not: the paper's cell systems
  are **NRK (normal rat kidney)** and BHK. The rat annotations are
  species-correct and the missing human row is a coverage gap, not a
  misattribution.
- **PANTHER placement check: negative, no mis-clustering.** In the cached
  `PTHR10663` family, each human large ArfGEF has its own subfamily named for
  itself — ARFGEF2 `SF124`, ARFGEF1 `SF137`, ARFGEF3 `SF344`, GBF1 `SF388`. No
  paralog-named subfamily sweeps this gene in and no architecturally unrelated
  member occupies its node; the IBA rows' breadth comes from the family-level
  node `PTN008950430`, which is the correct place for it.
- **Partner-accession check**: negative (no TrEMBL/partial-clone substitutions).
- **Dead-accession check**: negative (all 45 WITH/FROM tokens resolved, 0 dead).

## 2026-12-31 — ClinGen reassessment

This update supersedes the earlier disposition table. All ten generic binding
rows have evidence of association and are retained as non-core. The current
QuickGO export matches the 66 source rows. The two pre-existing proposals
for stress fibre regulation and migration remain separate from those rows.

### Pair evidence

I filtered [IntAct records for BIG2](https://www.ebi.ac.uk/intact/ws/interaction/findInteractions/Q9Y6D5?page=0&pageSize=5000)
by publicationPubmedIdentifier and uniqueIdA/B on 2026-12-31. The following
are local summaries of selected records. The study abstracts alone do not
identify individual pairs from the high-throughput screens.

- IntAct pairs Q9Y6D5 with Q9Y6D6 under PMID:10716990 in EBI-6249169, EBI-6249183 and EBI-6249188.
- IntAct pairs Q9Y6D5 with Q9UPT5-1 under PMID:15705715 in EBI-6251394, EBI-6251422, EBI-6251444 and EBI-6251469.
- IntAct pairs Q9Y6D5 with Q99417 under PMID:16866877 in EBI-6251858 and EBI-6251894.
- IntAct pairs Q9Y6D5 with Q14432 under PMID:19332778 in EBI-15766336 and EBI-15766444.
- IntAct pairs Q9Y6D5 with Q9Y6D6 under PMID:19332778 in EBI-15766390 and EBI-15766462.
- IntAct pairs Q9Y6D5 with Q9Y6D6 under PMID:22084092 in EBI-15953606 and EBI-15953754.
- IntAct pairs Q9Y6D5 with Q99417 under PMID:33961781 in EBI-54686134 and EBI-54833803.
- IntAct pairs Q9Y6D5 with Q99417 under PMID:35271311 in EBI-52317070.
- IntAct pairs Q9Y6D5 with Q9Y6D6 under PMID:35271311 in EBI-52317070 and EBI-52317057.
- IntAct pairs Q9Y6D5 with Q99417 under PMID:40205054 in EBI-61216599.

The last four rows have spoke expansion in IntAct. Each pair comes from a
larger purification. For example, EBI-52317070 includes both MYCBP and BIG1
with BIG2. In the [OpenCell table](https://opencell.sf.czbiohub.org/data/datasets/opencell-protein-interactions.csv)
the ARFGEF2 target has MYCBP and ARFGEF1 enrichment values of 5.741316 and
8.903248, respectively. The ARFGEF1 target also recovers ARFGEF2 (8.155806).
These are current release values rounded to six decimals. UniProt INTERACTION
lists all four partners, including the specific Exo70 accession Q9UPT5-1.

The fragment boundary belongs to BIG2 [source: PMID:15705715 "interacted with BIG2 amino acids 1-643 and 1-832"].
The MYCBP paper distinguishes the paralogues in the recruitment assay
[source: PMID:16866877 "AMY-1 is associated with the TGN through interacting with BIG2 but not with BIG1"].
Neither result establishes recognition of a particular domain on the partner.
The imaging and fractionation in PMID:12571360 distinguish the resting
cytosol from membrane recruitment, making generic cytoplasm redundant.

### Migration and myosin evidence

The earlier concern about a positive GAP annotation on BIG1 is resolved.
At revision 565e0d2b1996, ARFGEF1-goa.tsv records NOT|enables for GO:0005096
with PMID:15644318. This is consistent with inhibition of myosin IXb GAP
activity. The abstract cannot resolve whether the authors also assayed rat
BIG2. I withdraw the earlier categorical interpretation of that donor paper.

Human BIG2 has separate myosin IIA evidence. In the Transwell experiments,
[source: PMID:23918382 "Motility of HeLa cells transfected with BIG1 or BIG2 siRNA was significantly impaired"].
The integrin study corroborates the direction of the effect
[source: PMID:22908276 "Motility of BIG2-depleted cells was simultaneously decreased"].
BIG2 limits stress fibres while supporting migration. The human genetic
association with periventricular heterotopia and microcephaly (PMID:14647276,
abstract) does not identify which of these cellular mechanisms explains
neuronal migration in vivo.

The local action-count check predated the GO:0032012 revision. Before this
pass it expected 27 ACCEPT and three MARK_AS_OVER_ANNOTATED decisions while
the file had 26 and four. After the binding and cytoplasm changes the totals
are 25 ACCEPT, 35 KEEP_AS_NON_CORE, four MARK_AS_OVER_ANNOTATED, one MODIFY,
one TOO_GENERAL and two NEW.
