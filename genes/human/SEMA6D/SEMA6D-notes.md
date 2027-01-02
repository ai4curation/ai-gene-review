# SEMA6D (human, UniProtKB:Q8NFY4) — research notes

Review written 2027-01-01. Branch `human-no-exp-go-batch15`. Every ontology and annotation
query below was run against QuickGO on 2027-01-01 unless another date is given; PANTHER
(`data.pantherdb.org`), `rest.uniprot.org`, `current.geneontology.org` and `reactome.org` are
blocked in this environment, so nothing here rests on them.

## The protein

Class 6 transmembrane semaphorin. The entry's own `SQ` line gives 1073 amino acids and
119,872 Da; the features give a cleaved signal peptide at 1-20, the mature chain at 21-1073,
an extracellular region of 21-662 carrying the Sema domain (27-512) and a PSI domain
(514-569), one transmembrane helix
[source: file:human/SEMA6D/SEMA6D-uniprot.txt "TRANSMEM        663..683"] and a long
cytoplasmic region of 684-1073 that is largely disordered (five MobiDB-lite regions) and
carries six mass-spectrometry phosphosites (Ser723, Ser744, Thr773, Ser931, Ser957, Ser983,
from PMID:23186163) plus Ser734 transferred from the mouse orthologue. Family membership is
curated [source: file:human/SEMA6D/SEMA6D-uniprot.txt "Belongs to the semaphorin family."]
and the signatures are the semaphorin ones (PROSITE PS51004 SEMA, Pfam PF01403 Sema and
PF01437 PSI, InterPro IPR027231 Semaphorin, PANTHER PTHR11036 SEMAPHORIN with subfamily
PTHR11036:SF65 SEMAPHORIN-6D; both PANTHER labels read from
`interpro/panther/panther.obo`, not from memory).

Eight isoforms are listed. The displayed sequence is isoform 4 (Q8NFY4-1). Isoform 7
(Q8NFY4-7, `VSP_016564`) deletes residues 477-1073, so it loses the PSI domain, the whole
transmembrane helix and the entire cytoplasmic tail and keeps only a truncated Sema domain;
UniProt records isoforms 1-5 as
[source: file:human/SEMA6D/SEMA6D-uniprot.txt "SUBCELLULAR LOCATION: [Isoform 1]: Cell membrane; Single-pass type I membrane protein."]
and isoform 7 alone as
[source: file:human/SEMA6D/SEMA6D-uniprot.txt "SUBCELLULAR LOCATION: [Isoform 7]: Cytoplasm."].
That single line is the whole basis of the cytoplasm row in GOA (see below).

## What GOA holds (counted in this gene's own `SEMA6D-goa.tsv`)

17 rows over 10 distinct GO terms, and **no experimental row of any kind**. Counted with
`awk` over the file: by evidence code, IEA 7, IBA 6, ISS 3, TAS 1; by reference,
`GO_REF:0000033` 6, `GO_REF:0000107` 3, `GO_REF:0000024` 3, `GO_REF:0000044` 2,
`GO_REF:0000120` 1, `GO_REF:0000108` 1, `Reactome:R-HSA-416725` 1. By term: `GO:0071526` and
`GO:0005886` three rows each; `GO:0048018`, `GO:0030215` and `GO:0002291` two each;
`GO:0007411`, `GO:0045499`, `GO:0030335`, `GO:0050919` and `GO:0005737` one each
(3+3+2+2+2+5 = 17). No two rows are byte-identical (`sort | uniq -d` returns nothing), so
there is no duplicate to collapse.

The six IBA rows come from two PAINT nodes, three rows each: `PTN000867340` carries
`GO:0005886`, `GO:0045499` and `GO:0030335`; `PTN000112368` carries `GO:0007411`,
`GO:0071526` and `GO:0030215`. There is no `interpro/panther/PTHR11036/` directory in this
checkout, so there is no family review, no `PTHR11036-paint.tsv` and no
`PTHR11036-entries.csv`; the family/gene cross-check therefore has nothing to disagree with.
No `SEMA6D-phylo.yaml` exists and no node was inspected, which is acceptable because no IBA
row is overruled here.

**Every seed in every IBA row is a semaphorin.** Each identifier was resolved for this review
by fetching the candidate NCBI Gene record and reading its own cross-reference back (a bare
`esearch` on `MGI:MGI:107556` also returns GeneID 107556 `Msbp1` and two other unrelated
records, so the read-back matters), or at the EBI proteins API / dbfetch for the UniProt
accessions:

- MGI:107556 Sema5a, MGI:107557 Sema3c, MGI:107558 Sema3a, MGI:107559 Sema4b, MGI:107560
  Sema4a, MGI:109244 Sema4d, MGI:109252 Sema4c, MGI:1096347 Sema3f, MGI:1202889 Sema6b,
  MGI:1203727 Sema6a, MGI:1306826 Sema7a, MGI:1338032 Sema6c, MGI:1340034 Sema3e,
  MGI:1340055 Sema4f, **MGI:2387661 Sema6d** (this gene's own mouse orthologue)
- RGD:1310554 Sema4d, RGD:3657 Sema3a, RGD:3658 Sema4f, RGD:3659 Sema6c
- FB:FBgn0011259 Sema1a, FB:FBgn0011260 Sema2a, FB:FBgn0264273 Sema2b, FB:FBgn0284221 Sema5c
- WB:WBGene00003111 mab-20, WB:WBGene00004889 smp-1
- ZFIN:ZDB-GENE-990715-2 sema3d, ZDB-GENE-991209-3 sema3aa, ZDB-GENE-991209-6 sema3ab
- UniProtKB:Q92854 human SEMA4D, Q9H2E6 human SEMA6A, Q9H3S1 human SEMA4A, Q9H3T3 human
  SEMA6B, Q13275 human SEMA3F, O15041 human SEMA3E, Q90607 chicken SEMA3A, Q76KF0 mouse
  Sema6d

Mouse Sema6d is a seed on three of the six IBA rows (`GO:0071526`, `GO:0030215`,
`GO:0030335`), so those nodes are grounded in this gene's own one-to-one orthologue and not
only in distant paralogues. The `GO:0045499` node is the narrow case: its three seeds are
mouse Sema3a, mouse Sema3f and human SEMA3F, all **secreted class 3** semaphorins, while
SEMA6D is membrane-bound. A short donor list is not weak support, but that row is carried
here by target-specific evidence rather than by the seeds (below).

The three ISS rows (`GO:0002291`, `GO:0048018`, `GO:0071526`) all transfer from
UniProtKB:Q76KF0, mouse Sema6d. **The donor carries each of the three terms itself, each by
IDA from PMID:16715077** (QuickGO for UniProtKB:Q76KF0, 25 annotations in all on that gene
product, not a term-filtered count). ISO would therefore fit these three rows as well as ISS;
they are left at ISS because the repo's settled convention is not to recode a transfer whose
evidence is the donor's experimental data, and because ISS and ISO say the same thing here.

## Three curated human annotations that UniProt asserts and GOA does not carry

This is the most consequential finding for the GOA record itself. The live UniProt entry for
Q8NFY4 (EBI proteins API, 2027-01-01) lists eleven GO cross-references, three of which have
**experimental** evidence codes assigned by UniProt:

- `GO:0009986` cell surface, `IMP:UniProtKB`
- `GO:0005737` cytoplasm, `IMP:UniProtKB`
- `GO:0030517` negative regulation of axon extension, `IDA:UniProtKB`

QuickGO returns 17 annotations for UniProtKB:Q8NFY4 and none of these three; queried by term
with `goUsage=exact`, `GO:0030517` and `GO:0009986` each return 0 hits on this gene product.
GOA instead carries `GO:0005737` as IEA from the subcellular-location mapping
(`GO_REF:0000044`, `UniProtKB-SubCell:SL-0086`), a weaker code for the same term.

The rows were not imaginary. GO_Central has made **ISO rows on mouse Sema6d sourced from
UniProtKB:Q8NFY4** for `GO:0002291`, `GO:0071526`, `GO:0005886`, `GO:0005737`, `GO:0009986`,
`GO:0005794` Golgi apparatus and `GO:0030517` (QuickGO for UniProtKB:Q76KF0, 2027-01-01). Six
of those seven human source rows are either still present in GOA or still in UniProt's
cross-references; `GO:0005794` is in neither, so that mouse row now has no live donor at all.
Whether GOA dropped rows UniProt still publishes, or UniProt is publishing rows that never
reached GOA, cannot be settled from here, so the defect is filed as a `CHECK` naming both
candidates (filed on the cytoplasm row, where the two resources disagree about the evidence
code for one and the same term).

## Literature

### Human protein, direct assays

**PMID:12110693 (Qu et al. 2002, J Biol Chem)** — the cloning and characterisation of human
SEMA6D, and the only study that tests the human protein's ectodomain on neurons (the
microglial work below also applies a recombinant human ectodomain-Fc, but to microglia). Cached
abstract-only here (`full_text_available: false`); the quotes below are from the abstract, and
nothing is claimed about methods the abstract does not state.
[source: PMID:12110693 "The extracellular domain of SEMA6C inhibited axonal extension of nerve growth factor-differentiated PC12 cells and induced the growth cone collapse of chicken dorsal root ganglion, rat hippocampal neurons, and rat cortical neurons in a dose-responsive manner. SEMA6D acted like SEMA6C except it had no significant effect on the growth cones of rat cortical neurons."]
So the human SEMA6D ectodomain inhibits axon extension and collapses growth cones; the
responding neurons are chicken and rat, the protein is human. This is the evidence behind
UniProt's own `GO:0030517` IDA and behind its FUNCTION line
[source: file:human/SEMA6D/SEMA6D-uniprot.txt "Shows growth cone collapsing activity on dorsal root ganglion (DRG) neurons in vitro. May be a stop signal for the DRG neurons in their target areas, and possibly also for other neurons."]
The same paper reports the expression pattern
[source: PMID:12110693 "SEMA6D is expressed abundantly in kidney, brain, and placenta and moderately in the heart and skeletal muscles"]
and a structure-function result relevant to the cell-surface and cytoplasm claims
[source: PMID:12110693 "Deletion analysis indicated that a sema domain and a PSI domain are integrally necessary for correct post-translation modification and subcellular localization."]
(the abstract names no localisation assay or marker, so no compartment is read off it here).

**PMID:40737431 (D'Oliveira Albanus et al. 2025, Sci Transl Med)** — human recombinant
SEMA6D applied to human iPSC-derived microglia. Full text cached, so the Results are quoted
rather than the abstract.
[source: PMID:40737431 "To determine if SEMA6D can regulate iMGL phagocytic activity and whether this process is TREM2 dependent, we treated WT and TREM2 KO iMGL with recombinant SEMA6D protein."]
[source: PMID:40737431 "Together, these results indicate that SEMA6D increases iMGL phagocytosis and secretion of TNF-α and IL-6 cytokines in a primarily TREM2-dependent manner."]
[source: PMID:40737431 "We observed robust transcriptional changes in SEMA6D-treated WT iMGL but not in SEMA6D-treated TREM2 KO iMGL"]
[source: PMID:40737431 "We replicated the effects of SEMA6D treatment in iMGL generated from an independent WT isogenic iPSC line"]
[source: PMID:40737431 "By leveraging iMGL, we demonstrated that SEMA6D signaling induces a TREM2-dependent microglia activation phenotype marked by increased cytokine release and Aβ phagocytosis, as evidenced by our 3D triculture brain model."]
This paper has an erratum, PMID:42905858 (Sci Transl Med 2026;18(872):eaen0201), recorded in
the reference review; the erratum was not read here and the findings quoted are from the
original article.

**PMID:35571788 (Gunyuz et al. 2022, ACS Omega)** — human breast cell lines.
[source: PMID:35571788 "Furthermore, migration of MCF10A and MCF7 cells and invasion of MDA MB 231 cells were elevated in response to SEMA6D overexpression."]
Gain of function, so it shows sufficiency rather than requirement, and the paper's own point
is that the effect is cell-type specific (SEMA6D raised MCF10A proliferation and lowered
MCF7 proliferation).

**PMID:40777970 (Zhou and Chen 2024, Afr Health Sci)** — loss of function in a human gastric
line, corroborating the same direction.
[source: PMID:40777970 "It was found that scratch healing rate of SGC-7901 cells in si-NC group was higher than that in si-1 and si-2 groups, and the difference was statistically significant (P < 0.05)."]
A scratch assay in one cell line in a low-profile journal; treated here as corroboration of
PMID:35571788, not as independent weight.

**PMID:28453731 (Demolli et al. 2017, Cardiovasc Res)** — endothelial cells, the opposite
direction for cell-cell interaction.
[source: PMID:28453731 "Silencing of SEMA6A and SEMA6D rescued the reduced pericyte adhesion by miR-27 inhibition."]
[source: PMID:28453731 "Furthermore, inhibition of SEMA6D increased barrier function of an endothelial-pericyte co-culture in vitro."]
Note that the first result silenced SEMA6A as well as SEMA6D; the abstract does not separate
their contributions, and it does not state the species of the endothelial cells used in the
adhesion experiments, so neither is asserted here.

**PMID:35757507 (Yang et al. 2022, Oxid Med Cell Longev)** — the human C28/I2 chondrocyte
line plus a rat osteoarthritis model. Full text cached.
[source: PMID:35757507 "SEMA6D promotes the anabolism and reduces the catabolism of C28/I2 chondrocytes via inhibiting the activation of the p38 pathway"]
Not retracted as of 2027-01-01 (Europe PMC `commentCorrection` list is empty), although the
journal's record and the garbled sentence in the deposited abstract both argue for treating
it as weak. **PMID:40184436 (Yang et al. 2025, FASEB J)** is the same direction in the same
tissue, again with a rodent in vivo arm.
[source: PMID:40184436 "SEMA6D overexpression significantly enhanced ECM homeostasis, marked by increased Aggrecan, COL2A1 and decreased COL10A1, MMP13, and Runx2 expression."]
Neither chondrocyte paper yields a GO claim about SEMA6D's own activity that is not already
covered by the ligand and plexin-signalling terms: both are transcriptional-consequence
studies of over- or under-expression.

### Binding and structure

**PMID:36156831 (Tanaka et al. 2022, Protein Sci)** — abstract-only in our cache. Title
checked at Europe PMC: *Hybrid in vitro/in silico analysis of low-affinity protein-protein
interactions that regulate signal transduction by Sema6D*.
[source: PMID:36156831 "Sema6D is a membrane-bound semaphorin that interacts with class A plexins."]
[source: PMID:36156831 "Our biophysical binding analysis indeed confirmed that Sema6D has a higher affinity for Plexin-A1 than for other class A plexins, consistent with the binding selectivity observed in the previous cell-based assays."]
The abstract does not state which species' Sema6D was used, so no species is asserted. The
affinity ranking came from the biophysical binding analysis and the hotspot residues from in
silico alanine scanning; the crystallographic analysis is reported as showing that the polar
interaction pattern is *not* interaction-specific (see the Affinage assessment below).

**PMID:14977921 (Toyofuku et al. 2004, Genes Dev)** — chick cardiac morphogenesis, full text
cached.
[source: PMID:14977921 "Plexin-A1 mediates these activities as the major Sema6D-binding receptor."]
[source: PMID:14977921 "Sema6D also exerts region-specific activities on cardiac explants, a migration-promoting activity on outgrowing cells from the conotruncal segment, and a migration-inhibitory activity on those from the ventricle."]
This is the single clearest statement that SEMA6D drives opposite migration outcomes in
adjacent tissue through different Plexin-A1 co-receptor complexes, and it is the reason the
positive-regulation row in GOA captures only half the biology.

**PMID:15543137 (Toyofuku et al. 2004, Nat Cell Biol)** — reverse signalling, abstract only.
[source: PMID:15543137 "In a ligand-dependent manner, Abl kinase is recruited to the cytoplasmic tail of Sema6D and activated, resulting in phosphorylation of Enabled and dissociation from Sema6D."]
[source: PMID:15543137 "Thus, Sema6D coordinates both compact-layer expansion and trabeculation, functioning as both a ligand and a receptor for Plexin-A1."]
The cytoplasmic tail is therefore a signalling platform, which matters for reading the
cytoplasm row: the tail is cytoplasmic in the full-length protein by topology, not by the
protein being a soluble cytoplasmic species.

### Axon guidance in vivo (rodent)

**PMID:37344233 (Prieur et al. 2023, J Neurosci)** — mouse.
[source: PMID:37344233 "In Plexin-A1 or Sema6D mutant mice of either sex, the optic tract courses through, rather than along, the border of the dorsal lateral geniculate nucleus"]
[source: PMID:37344233 "we show that Sema6D and Plexin-A1 are both required in retinal ganglion cells for axon positioning and targeting"]

**PMID:17145500 (Yoshida et al. 2006, Neuron)** — mouse, abstract only.
[source: PMID:17145500 "PlexinA1 is a proprioceptive sensory axon-specific receptor for sema6C and sema6D, which are expressed in a dynamic pattern in the dorsal horn."]

**PMID:23646199 (Matsuoka et al. 2013, PLoS One)** — the apparent counter-result.
[source: PMID:23646199 "However, we do not observe defects in stereotypical lamina-specific neurite stratification of retinal neuron subtypes in Sema6B-/- or Sema6C-/-; Sema6D-/- retinas."]
This is **not** in contradiction with PMID:37344233, and the distinction is worth stating
once: the 2013 study scored lamina-specific stratification of neurites *within* the retina,
whereas the 2023 study scored retinal ganglion cell axon positioning and targeting in the
*optic tract and dLGN*. Sema6D can be dispensable for the first and required for the second.
The 2013 result does bound the claim: it is evidence against Sema6D being a major PlexA
ligand for retinal laminar assembly, and the axon-guidance annotation here is not asserted
for that process.

### Immune function

**PMID:16715077 (Takegahara et al. 2006, Nat Cell Biol)** — the paper behind the mouse IDA
rows that the three human ISS rows transfer from. Abstract-only in our cache.
[source: PMID:16715077 "we show that plexin-A1 associates with the triggering receptor expressed on myeloid cells-2 (Trem-2), linking semaphorin-signalling to the immuno-receptor tyrosine-based activation motif (ITAM)-bearing adaptor protein, DAP12."]
The abstract states the plexin-A1/TREM2/DAP12 link and plexin-A1's in vivo roles; it does not
describe the Sema6D stimulation experiments that UniProt curated as IDA on mouse Sema6d. That
is expected — the curator read the full text, which is not available here — and nothing in
this review treats it as a curation error. The same paper is the source of UniProt's
[source: file:human/SEMA6D/SEMA6D-uniprot.txt "Ligand of TREM2 with PLXNA1 as coreceptor in dendritic cells, plays a role in the generation of immune responses and skeletal homeostasis"]
and of the cached Reactome event
[source: Reactome:R-HSA-416725 "Plexin-A1 is a receptor for the transmembrane semaphorin, Sema6D."]

**PMID:18728195 (O'Connor et al. 2008, PNAS)** — T cells, abstract only; the abstract does
not state the species.
[source: PMID:18728195 "Consequently, the targeted disruption of semaphorin 6D receptor-ligand interactions inhibited T cell proliferation at late but not early phases of activation."]

**PMID:38329122 (Hirai et al. 2024, JCI Insight)** — the opposite direction, in mouse.
[source: PMID:38329122 "Here, we show that semaphorin 6D (Sema6D) forward signaling, which is reportedly involved in coordinating the orientation of cell development and migration as a guidance factor, impaired the infiltration and activation of tumor-specific CD8+ T cells in murine oral tumors."]
Taken with PMID:16715077 and PMID:18728195, SEMA6D modulates T cell activation in both
directions depending on which plexin and which cell presents the ligand (PLXNA1 with
TREM2/DAP12 on dendritic cells; PLXNA4 on CD8+ T cells in tumours). `GO:0002291` names the
process, not its direction, so the rows stand, but they are kept non-core and the tension is
recorded rather than resolved.

### Cardiac development (mouse)

**PMID:28172500**
[source: PMID:28172500 "our ex vivo culturing and in vivo transgenic studies collectively suggest that SEMA6D activates Rho through PLXNA1-FARP1 to promote cushion mesenchymal cell formation"]
**PMID:31042497**
[source: PMID:31042497 "All mutant animals showed hypoplastic myocardial walls in neonatal hearts due to reduced cell proliferation."]
Both are conditional mouse knockouts. Neither is used to support a GO row here: the
cardiomyocyte proliferation phenotype is a downstream consequence of losing a guidance and
signalling ligand, which is necessity rather than participation, and GOA carries no
proliferation term for this gene.

## Verdicts, in short

- **Core**: SEMA6D is a plasma-membrane semaphorin that binds Plexin-A1 (and Plexin-A4), acts
  as a repellent guidance cue whose human ectodomain collapses growth cones and inhibits axon
  extension, and acts as a receptor-activating ligand whose best human evidence is
  TREM2-dependent microglial activation. Kept as core: `GO:0005886`, `GO:0007411`,
  `GO:0045499`, `GO:0071526`, `GO:0030215`, `GO:0048018`.
- **Non-core but true**: `GO:0030335` (one half of a context-dependent pair), `GO:0050919`
  (a broader restatement of the repellent activity; not entailed by axon guidance, see the
  ancestry note), `GO:0002291` (mouse-grounded, direction-ambiguous), `GO:0005737`
  (isoform-7-only, and cytoplasm is never core in a eukaryote).
- **Nothing is removed.** No row on this gene is false. The electronic mappings are all
  defensible: IPR027231 is the family-level semaphorin signature and
  [source: file:rules/arba/_interpro2go.txt "InterPro:IPR027231 Semaphorin > GO:semaphorin receptor binding ; GO:0030215"]
  is exactly right for a semaphorin; `GO_REF:0000108` derives negative chemotaxis from
  chemorepellent activity, which follows.
- **Two NEW rows**: `GO:0030517` negative regulation of axon extension (IDA, PMID:12110693)
  and `GO:1903980` positive regulation of microglial cell activation (IDA, PMID:40737431).

### Ancestry checks that decided verdicts (QuickGO, `relations=is_a,part_of`, 2027-01-01)

- `GO:0030517` is **not** in the closure of `GO:0007411` and `GO:0007411` is not in the
  closure of `GO:0030517`; neither is an is_a/part_of ancestor or descendant of the other. The
  closure of `GO:0030517` includes `GO:0050767`, `GO:0030516`, `GO:0048640`, `GO:0045926` and
  `GO:0008150`; QuickGO returns 37 entries there, the 36 ancestors plus the term itself.
- `GO:0050919` negative chemotaxis and `GO:0007411` axon guidance are **unrelated** in the
  is_a/part_of closure, and not parent and child. The closure of `GO:0050919` is the eight
  terms `GO:0006935`, `GO:0008150`, `GO:0009605`, `GO:0040011`, `GO:0042221`, `GO:0042330`,
  `GO:0050896`, `GO:0050919`, and contains neither `GO:0007411` nor any axon term. They are
  not siblings under chemotaxis either, which was checked rather than assumed from the
  definition: `GO:0006935` chemotaxis is **not** in the 31-term is_a/part_of closure of
  `GO:0007411`, and adding `regulates` and `occurs_in` to the query does not bring it in. The
  two closures share only `GO:0008150`. Axon guidance is called a chemotaxis process in its
  definition text, not in its is_a/part_of parentage. So the negative-chemotaxis row is not
  made redundant by the axon-guidance row and is not `TOO_GENERAL`.
- `GO:0045499` chemorepellent activity **is** a descendant of `GO:0048018` receptor ligand
  activity: the closure of `GO:0045499` includes `GO:0048018`, and also reaches into the
  process branch (`GO:0050919`, `GO:0006935`, `GO:0008150`). This is why `core_functions` here
  carries `GO:0045499` and `GO:0030215` but not `GO:0048018`, which would be a parent standing
  beside its own descendant. The `GO:0048018` rows are nonetheless kept, because their human
  evidence (TREM2-dependent microglial activation) is not chemorepellent signalling, so the
  broader term is not uninformative for this gene.
- `GO:0030215` semaphorin receptor binding has the five-term closure `GO:0003674`,
  `GO:0005488`, `GO:0005515`, `GO:0005102`, `GO:0030215`, which contains neither `GO:0045499`
  nor `GO:0048018`; and the closure of `GO:0045499` contains neither `GO:0030215` nor
  `GO:0005102`. The two core molecular functions are therefore unrelated in that closure.
- `GO:0009986` cell surface has the closure `GO:0005575`, `GO:0009986`, `GO:0110165`, and
  `GO:0005886` has `GO:0005575`, `GO:0005886`, `GO:0016020`, `GO:0071944`, `GO:0110165`:
  cell surface is neither an ancestor nor a descendant of plasma membrane.
- Neither `GO:0030517` nor `GO:1903980`, nor any is_a/part_of descendant of either, is on
  this gene under any evidence code (QuickGO annotation search with `goUsage=descendants` and
  `goUsageRelationships=is_a,part_of`, 0 hits each), and none of their ancestors in those
  closures is on the gene, so `NEW` is available for both.
- None of the ten terms in GOA, nor `GO:0030517`, nor `GO:1903980`, is obsolete (QuickGO term
  records, `isObsolete: false` for each). `cache/go/terms.csv` was not used: it is stale in
  this checkout.

### Comparator checks for the two NEW rows

Both were run by term id against QuickGO, not by filtering a term-name field, and both
returned positives, so neither rests on a silent false absence.

- `GO:0030517`, exact-term, `taxonId=9606`: 25 annotations. The cohort includes SEMA3G
  (ISS and IEA), and the membrane-presented outgrowth inhibitors MAG (ISS, IEA) and RTN4
  (IDA from PMID:10667797, plus IEA), together with RTN4R, PTPRS and KIAA0319 (IMP from
  PMID:28334068). A semaphorin and two surface-presented inhibitory cues already carry the
  term, so annotating a repellent semaphorin to it follows an existing convention.
- `GO:1903980`, exact-term, all taxa: 727 annotations; restricted to `taxonId=9606,10090`:
  38 annotations over the gene products TREM2, LRRK2, TTBK1, STAP1, MMP8, TAFA3, CCL3,
  CDKL3, Q5TCX1, mouse Ctsc, Kcnn4, Mmp8, Stap1, Lrrk2, Tafa3, Trem2, Ttbk1 and five
  microRNAs. The receptor TREM2 carries it (IMP, IBA, IEA, ISS in human; IDA, IMP, ISO, IBA,
  IEA in mouse), and so do extracellular ligands acting on microglia from the outside: CCL3
  (TAS) and TAFA3 (IDA in mouse, IBA and ISS in human). The convention for "ligand that
  switches microglia on" therefore exists and is not reserved to the receptor.
- For `GO:0002291`, which is kept rather than proposed, the same query (exact-term,
  `taxonId=9606,10090`, 29 annotations) shows the whole axis annotated together: PLXNA1
  (IDA, IEA, ISS), TREM2 (IDA, IEA), TYROBP (IEA, ISS), mouse Plxna1, Trem2 and Tyrobp (IDA),
  alongside ICAM1 and ITGAL. The human SEMA6D rows are part of a deliberate set made from one
  paper, not an isolated transfer.

## Assessment of the Affinage record

The record is about the right protein: its `uniprot_accession` field names the accession under
review (stated rather than quoted, because the record's front matter is not quotable text).
Its narrative is accurate as far as it goes and its 11 citations all resolve to real papers on
SEMA6D, checked by title at Europe PMC. Three problems are filed as structured source
defects, and one further imprecision is recorded without being filed.

1. **An unsupported molecular-activity grounding.** The mechanism profile lists
   [source: file:human/SEMA6D/SEMA6D-deep-research-affinage.md "GO:0098631 cell adhesion mediator activity"]
   and nothing in the record's own 11 citations shows SEMA6D mediating adhesion of a cell to
   another cell or to a substrate. The one adhesion result among them points the other way:
   SEMA6D *limits* pericyte adhesion (PMID:28453731). Neither human SEMA6D nor mouse Sema6d
   carries that term or any is_a/part_of descendant of it in QuickGO (0 hits). Filed as
   `WRONG_TERM` / `CHECK`.
2. **The principal human paper is missing from the citations.** PMID:12110693, which cloned
   human SEMA6D and is the only study to test the human protein's ectodomain on neurons, is not
   among the 11. Nor is any axon-guidance study (PMID:37344233, PMID:17145500, PMID:23646199).
   The omission has a substantive consequence rather than being a coverage gap: the record's
   narrative assigns SEMA6D no axon-guidance or growth-cone function at all, which is both the
   semaphorin family's defining role, and that growth-cone assay is one of only two published
   experiments in which purified human SEMA6D protein is applied to cells, the other being
   the microglial work in PMID:40737431 that the record does cite; the other human-cell
   studies of this gene manipulate its expression instead.
   Filed as `MISSING_STATEMENT` / `ADD`.
3. **A finding that drops a co-silenced gene.** The record states that
   [source: file:human/SEMA6D/SEMA6D-deep-research-affinage.md "silencing of SEMA6D rescues the reduced pericyte adhesion caused by miR-27 inhibition"]
   where the paper reports that SEMA6A and SEMA6D were silenced together and does not
   separate their contributions. Filed as `WRONG_STATEMENT` / `CHECK`.
4. **Not filed, recorded here and in the reference review.** The record attributes to the
   crystallographic analysis of PMID:36156831 both the affinity ranking (which the paper
   credits to its biophysical binding analysis) and the hotspot residues (which it credits to
   in silico alanine scanning). The biological claim that results is correct, so this is an
   imprecision in method attribution rather than a defect, and it is not filed as one.

`GO:0060089` molecular transducer activity, the record's other grounding, is very general but
is left unfaulted: SEMA6D genuinely acts as a receptor in reverse signalling (PMID:15543137),
so unlike the MMP17 case in this corpus the term is not in the wrong part of the ontology for
this protein.

## Open questions and curation gaps

- The three UniProt-asserted experimental rows missing from GOA, above. The repair proposed
  here restores `GO:0030517` as a `NEW` row on the human gene; `GO:0009986` cell surface is
  **not** proposed, because the only evidence reachable here is the deletion-analysis sentence
  in an abstract that names no localisation assay and no surface marker, and upgrading that
  into an assay is exactly the error this batch was warned about.
- The orphaned mouse row: `GO:0005794` Golgi apparatus ISO on Q76KF0 sourced from Q8NFY4,
  whose human donor row is in neither GOA nor UniProt's current cross-references. That is a
  curation gap on another gene, not on this one, so it is recorded here and in
  `suggested_questions` rather than as a defect on a SEMA6D row.
- GOA carries `GO:0030335` positive regulation of cell migration but not `GO:0030336`
  negative regulation, although the inhibitory arm is documented in chick cardiac explants
  (PMID:14977921), in human endothelial-pericyte co-culture (PMID:28453731) and in mouse
  tumour T cell infiltration (PMID:38329122). `GO:0030336` is a sibling of `GO:0030335`, not
  an ancestor or descendant, so a `NEW` row would not be barred by the redundancy rule. It is
  deliberately not proposed: the chick and mouse arms are not human, and the human arm
  measures adhesion and barrier function rather than migration. The question is raised in
  `suggested_questions` instead.
- No `SEMA6D-phylo.yaml` and no `interpro/panther/PTHR11036/` directory exist here, and
  `data.pantherdb.org` is blocked, so neither PAINT node was inspected directly. No verdict in
  this review depends on having done so: every IBA row is kept.
