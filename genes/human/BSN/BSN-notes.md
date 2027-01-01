# BSN (Q9UPA5, protein bassoon) — review notes

Human BSN has **no positive experimental GO annotation**: 41 GOA rows comprising 7 IBA,
22 IEA, 9 ISS and 3 TAS. Every functional claim on the gene is either an orthology
transfer from mouse `Bsn` (UniProtKB:O88737) or rat `Bsn` (UniProtKB:O88778), a PANTHER
tree inference, a UniProt keyword mapping, an InterPro signature mapping, or an author
statement in a human-sequence paper. The review therefore turns almost entirely on
**rodent** evidence, and every reason says so explicitly.

## Orthology and family context

PANTHER family PTHR14113 (Bassoon/Piccolo). The local InterPro member inventory
[source: file:interpro/panther/PTHR14113/PTHR14113-entries.csv "Q9UPA5,Protein bassoon,protein,9606,Homo sapiens,Homo sapiens (Human),BSN,3926,PTHR14113:SF1,PROTEIN BASSOON,False"]
places human BSN, mouse O88737 (3942 aa) and rat O88778 (3938 aa) in the **same subfamily**
PTHR14113:SF1 "PROTEIN BASSOON", with the piccolo proteins (human PCLO Q9Y6V0, mouse
Q9QYX7, rat Q9JKS6) in a separate subfamily SF6. This is a representative-entry subset, so
it is a lead and not proof, but it is consistent with the IBA seeds (mouse/rat bassoon
gene ids) and human BSN being one-to-one orthologs. `just phylo` could not be run:
data.pantherdb.org is unreachable in this environment, so no `BSN-phylo.yaml` exists and no
IBA row was overruled.

Donor accessions were verified against QuickGO rather than guessed: O88737 = mouse Bsn
(taxon 10090), O88778 = rat Bsn (taxon 10116), O35078 = rat Dao (taxon 10116). The
WITH/FROM gene ids on the IBA rows (MGI:MGI:1277955, MGI:MGI:1349390, RGD:2223, RGD:69406)
were copied verbatim from the GOA file; the Alliance API is blocked here, so their symbols
are **not** asserted anywhere in the review.

## What rodent bassoon does (primary literature)

- **Discovery / CAZ cytoskeleton.** [source: PMID:9679147 "Here we show that Bassoon, a novel protein of >400,000 Mr, is a new component of the presynaptic cytoskeleton."] and
  [source: PMID:9679147 "At the ultrastructural level, Bassoon is detected in axon terminals of hippocampal neurons where it is highly concentrated in the vicinity of the active zone."] Immunogold
  of synaptosomes put it [source: PMID:9679147 "associated with material interspersed between clear synaptic vesicles, and biochemical studies suggest a tight association with cytoskeletal structures"] — i.e. cytomatrix, not vesicle membrane.
- **Both synapse classes (rat brain).** [source: PMID:10340516 "Immunoelectron microscopy showed that Bassoon immunoreactivity is found in both asymmetric type 1 and symmetric type 2 synapses."] and, decisively for the postsynaptic-density question, [source: PMID:10340516 "Within synaptic terminals, Bassoon appears highly concentrated at sites opposite to postsynaptic densities."]
- **Retina (rat, rabbit).** [source: PMID:10564375 "bassoon was localized in the outer plexiform layer at ribbon synapses formed by rods and cones but was absent from basal synaptic contacts formed by cones"] and [source: PMID:10564375 "As in the brain, bassoon was found at conventional inhibitory GABAergic synapses, made by amacrine cells, but it was absent from the bipolar cell ribbon synapses."] Amacrine cells make presynaptic terminals on dendritic
  processes, which is the one honest route to a "dendrite" annotation (see below).
- **Release-site organisation (mouse hair cells).** [source: PMID:21092861 "we studied structure and function of hair cell ribbon synapses following genetic disruption of the presynaptic scaffold protein Bassoon"]; Ca2+ channels fewer and mis-clustered, fast and
  sustained exocytosis reduced, replenishment slightly impaired.
- **Vesicle reloading (mouse cerebellum).** [source: PMID:21092860 "our data show that the cytomatrix protein Bassoon speeds the reloading of vesicles to release sites at a central excitatory synapse"]. Note [source: PMID:21092860 "short-term synaptic depression is enhanced in Bassoon knockout mice during sustained high-frequency trains but basal synaptic transmission is unaffected"] — basal transmission is normal.
- **Vesicle clustering, not release (mouse).** [source: PMID:20332206 "we propose that piccolo and bassoon play a redundant role in synaptic vesicle clustering in nerve terminals without directly participating in neurotransmitter release"], from EM of double-deficient
  synapses.
- **Active-zone precursor vesicles (rat).** [source: PMID:22875941 "Our studies show that Piccolo, Bassoon, and ELKS2/CAST exit the trans-Golgi network on a common vesicle that requires Piccolo and Bassoon for its proper assembly"], in [source: PMID:22875941 "dissociated hippocampal neurons of Rattus norvegicus"].
- **Cargo adapter for PTV transport (rat).** [source: PMID:19380881 "we report the direct interaction of Bassoon with dynein light chains (DLCs) DLC1 and DLC2"] and [source: PMID:19380881 "Bassoon functions as a cargo adapter for retrograde transport"].
- **Domain dissection (rat constructs).** [source: PMID:12812759 "An N-terminal region harbors a distinct capacity for N-myristoylation-dependent targeting to synaptic vesicle clusters, but is not incorporated into the CAZ."] This separates the vesicle-cluster association
  from CAZ incorporation and is the reason the synaptic-vesicle row is kept non-core.
- **E3 ligase restraint (rat).** [source: PMID:23403927 "This phenotype is mediated in part by the E3 ubiquitin ligase Siah1, an interacting partner of Bassoon and Piccolo whose activity is negatively regulated by their conserved zinc finger domains."] This also shows the
  zinc fingers are functional modules, not just signature matches.
- **Presynaptic autophagy restraint (mouse).** [source: PMID:32364493 "Bassoon knockout neurons show an accumulation of autophagic vacuoles in presynaptic terminals and an autophagy-dependent decrease in SV numbers"]; rescue by re-expressing the N-terminal
  zinc-finger fragment [source: PMID:32364493 "In Bsn KO neurons, the introduction of FU-Bsn609-eGFP reduces the number of RFP-LC3 puncta per axon unit length back to WT levels"] and by Parkin
  knockdown. Strain: [not found word for word in our copies: Strain, strain background Mus musculus both sexes)Bassoon knockout mice]. The Affinage file cites the 2020 *Autophagy* commentary (PMID:32718208) on this
  study; the primary paper is PMID:32364493 and is what the review quotes.
- **Synapse-to-nucleus signalling (rat).** [source: PMID:25652077 "we show that CtBP1 is targeted and/or anchored to presynapses by direct interaction with the active zone scaffolding proteins Bassoon and Piccolo"], which [source: PMID:25652077 "restrains the size of the CtBP1 pool available for nuclear import"]. Bassoon stays presynaptic in this model; it is CtBP1 that moves.
- **D-amino acid oxidase inhibition (rat).** [source: PMID:21700703 "DAO enzymatic activity was significantly inhibited as a result of its interaction with BSN"], co-localised [source: PMID:21700703 "in cultured cerebellar granule cells and in synaptic junction membrane protein fractions derived from rat cerebellum"]. This is the sole basis of the human `GO:0004857` and
  `GO:0050804` ISS rows.

## Human evidence

- **Sequence and locus only.** [PMID:10329005] cloned and mapped human *BSN* to 3p21 and
  describes bassoon as [source: PMID:10329005 "a novel 420-kDa protein recently identified as a component of the cytoskeleton at presynaptic neurotransmitter release sites"] — a statement about the
  (rodent) protein carried over to the human gene paper. [PMID:9806829] cloned the same
  cDNA as *ZNF231* and reported brain- and neuron-restricted expression.
- **Human genetics.** Heterozygous protein-truncating / predicted loss-of-function
  variants cause adult-onset, non-syndromic obesity [source: PMID:37865656 "rare heterozygous predicted loss of function (pLoF) variants in BSN are associated with higher BMI"] (PMID:38575728). The *Nature Genetics* study also [source: PMID:38575728 "explored the plasma proteomic signatures of BSN PTV carriers as well as the functional consequences of BSN deletion in human induced pluripotent stem cell-derived hypothalamic neurons"] and concludes that
  [source: PMID:38575728 "findings implicate degenerative processes in synaptic function in the etiology of adult-onset obesity"]. The abstract does not say what the iPSC-neuron experiment
  measured and the full text is not cached, so a `full_text_request` is attached to that
  quote: this is the one place where a human cell-based synaptic phenotype could ground an
  experimental annotation.
- **Human iPSC astrocytes.** [PMID:40962686] CRISPR-edited patient BSN mutations in human
  iPSC-derived astrocytes cause lipid accumulation and Kir4.1 dysfunction. This conflicts
  with bassoon's neuron-restricted expression ([PMID:9806829]; UniProt "Exclusively
  expressed in brain"), the phenotypes are several steps downstream, and nothing in it is
  GO-annotatable for BSN. Recorded as `relevance: LOW, correctness: DISPUTED` and raised
  as a `suggested_questions` item.

## Row-by-row problems found

1. **`GO:0005634` nucleus (TAS, PMID:9806829)** — the cited paper only *predicted*
   [source: PMID:9806829 "two nuclear targeting signals (aa 1011-1028 and aa 1071-1091)"] and concluded
   [source: PMID:9806829 "These features suggest that the new gene encodes a nuclear protein or transcription regulator."] That is a hedged prediction promoted to an assertion, and the next
   twenty-five years of work put bassoon in the presynaptic cytomatrix. REMOVE, with a
   `SPECULATION_AS_ASSERTION` defect against PINC. The genuine nuclear connection runs the
   other way: bassoon sequesters CtBP1 *away* from the nucleus [PMID:25652077].
2. **`GO:0009986` cell surface (IEA, Ensembl from mouse)** — traces to CACAO's row from
   [PMID:21940441], an IL1RAPL1 synaptogenesis study in which bassoon is only the marker:
   [source: PMID:21940441 "knockdown of endogenous IL1RAPL1 in cultured cortical neurons suppressed the accumulation of punctate staining signals for active zone protein Bassoon and decreased the number of dendritic protrusions"]. Bassoon has no signal peptide, no transmembrane
   segment and no extracellular region; a cell-surface location is biologically wrong for
   it. REMOVE.
3. **`GO:0014069` postsynaptic density (IEA, Ensembl from mouse)** — traces to
   [PMID:17114649], a synaptosomal phosphoproteomics survey. A synaptosome fraction cannot
   separate the presynaptic cytomatrix from the PSD, and immuno-EM puts bassoon
   [source: PMID:10340516 "highly concentrated at sites opposite to postsynaptic densities"] [PMID:10340516].
   MARK_AS_OVER_ANNOTATED with an `OTHER`-cause defect naming the fractionation mechanism.
4. **`GO:0030425` dendrite (IEA + ISS)** — both trace to the same marker-based mouse paper
   ([PMID:21940441]; the mouse dendrite row is BHF-UCL's, the cell-surface row CACAO's).
   Not flatly false (amacrine-cell presynapses sit on dendritic
   processes [PMID:10564375]), but the rows' own evidence scores bassoon puncta at
   presynaptic contacts *onto* dendrites. MARK_AS_OVER_ANNOTATED on both, kept consistent.
5. **`GO:0030672` synaptic vesicle membrane (IEA, UniProt SubCell SL-0260)** — rests on
   UniProt's [source: file:human/BSN/BSN-uniprot.txt "Cytoplasmic vesicle, secretory vesicle, synaptic vesicle membrane"] with
   [source: file:human/BSN/BSN-uniprot.txt "Peripheral membrane protein"], itself `By similarity` from rat, and on an
   N-myristoylation that UniProt records as ECO:0000250 and explicitly as
   [source: file:human/BSN/BSN-uniprot.txt "not sufficient for presynaptic localization"]. No assay resolves bassoon to the
   vesicle membrane leaflet; the supported claim is the vesicle-cluster association
   already carried by `GO:0008021`. MARK_AS_OVER_ANNOTATED (child too specific; parent
   kept).
6. **`GO:0098685` / `GO:0098982` / `GO:0098882` / `GO:0098978` mouse IDA+IMP rows citing
   PMID:26793095** — that reference is a **review** (`publication_type: REVIEW`;
   [source: PMID:26793095 "Here, we survey our present knowledge..."]), so experimental codes do not fit it; the
   primary data are in the papers it surveys. Raised once, as a `WRONG_EVIDENCE_CODE`
   query (CHECK) against **SynGO** on the Schaffer-collateral row — SynGO, not MGI, assigned
   all 48 mouse Bsn annotations citing that reference (QuickGO). The claims themselves are
   independently supported, so no row is removed over it.
7. **Duplicate pair** — GOA carries `GO:0048786` ISS/located_in twice from the same donor
   (UniProtKB:O88778, GO_REF:0000024), assigned by UniProt (2025-01-30) and by
   ParkinsonsUK-UCL (2014-09-08). The stub collapses them to one row; because the assigners
   and dates differ and the rat donor carries several independent `GO:0048786` experimental
   rows, this reads as two independent transfers rather than a curation error, so no
   `DUPLICATE_ASSERTION` defect is filed. Recorded here and in the row's reason.
7b. **Marker-usage donors generally** — three further rows inherit rodent annotations whose cited
   papers used bassoon as a presynaptic marker rather than studying it: `GO:0060076` excitatory
   synapse (rat IDA from [PMID:19730411], a neuroligin-1 synapse-validation study) and the two
   dendrite rows. The excitatory-synapse claim is independently established by rat immuno-EM, so
   that row is accepted and cites the immuno-EM instead of its donor's reference; the dendrite rows
   are not independently established for the dendritic compartment and are marked over-annotated.
   [PMID:32718208] is the authors' own *Autophagy* commentary on [PMID:32364493]; it is cached and
   was read, but the review cites the primary paper.
8. **General-term cascade** — `GO:0043226` organelle (ARBA), `GO:0005737` cytoplasm (x2),
   `GO:0005856` cytoskeleton and `GO:0045202` synapse are all entailed, with a matching
   `located_in` qualifier, by locations the review keeps: `GO:0008021` synaptic vesicle and
   `GO:0048788` cytoskeleton of presynaptic active zone (QuickGO ancestry: `GO:0048788`
   has `GO:0005856`, `GO:0048786`, `GO:0098793`, `GO:0045202`, `GO:0005737` and
   `GO:0043226` among its is_a/part_of ancestors). All five are TOO_GENERAL.
   `GO:0098793` presynapse is deliberately **not** called too general: unlike "synapse" it
   says which side of the synapse, which is exactly the distinction rows 2-4 got wrong.

## New annotations proposed

All three are ISS transfers from rodent orthologs; none is in GOA for human BSN under any
evidence code, and none is an ancestor or descendant of a term already on the gene
(checked in QuickGO).

- `GO:0016242` negative regulation of macroautophagy (ISS, donor UniProtKB:O88737,
  PMID:32364493). Comparator check: the term has **58 annotations (231 including
  descendants)** across human/mouse/rat, so the query returns positives; neither `Bsn` nor
  `Pclo` carries any autophagy term in any species, which reflects the recency of the finding
  (2017-2020) rather than a convention — and GO has no presynaptic- or synapse-specific
  autophagy term (searched QuickGO and OLS), which is noted as an ontology gap.
  **Curation gap on the donor.** The ISS code is kept rather than recoded, per the batch-5
  cross-batch ruling: the donor mouse Bsn (O88737) carries no `GO:0016242` row of its own
  (QuickGO, exact match), so this is a curator's inference from the donor's experimental data
  — the Bassoon-knockout autophagy phenotype — and not a transfer of a donor annotation,
  which is what ISO would record. The absence of the term on mouse and rat Bsn is itself a
  curation gap in those records, not evidence against the claim.
- `GO:1904667` negative regulation of ubiquitin protein ligase activity (ISS, donor
  UniProtKB:O88778, PMID:23403927). Rat Bsn carries the parent `GO:1904666` by IDA and
  mouse Pclo by ISO, so the branch is conventional for the family; the sign is stated by
  both the paper and UniProt. `GO:0055105` ubiquitin-protein transferase inhibitor activity
  would be the molecular-function alternative, but it is a child of the `GO:0004857` row
  that already carries the unrelated DAO claim, and only the abstract of PMID:23403927 is
  cached, so the regulation branch is the conservative choice.
  **Curation gap on the donor.** ISS is kept here too, per the same ruling: rat Bsn (O88778)
  carries only the parent `GO:1904666` (IDA, PMID:23403927) and no `GO:1904667` row of its
  own, and mouse Bsn carries `GO:1904666` by ISO (QuickGO, exact match). The child term's
  absence on both rodent records is a curation gap there; the human ISS records an inference
  from the rat experimental data rather than a transfer of a rat annotation.
- `GO:0001222` transcription corepressor binding (ISS, donor UniProtKB:O88778,
  PMID:25652077). Rat Bsn carries it by IPI and rat Pclo by IPI; human BSN and human PCLO
  carry nothing. A clean curation gap, and the one informative molecular function for the
  synapse-to-nucleus arm.

## Open questions

- Does human BSN deletion in iPSC-derived hypothalamic neurons produce a measurable
  presynaptic phenotype? ([PMID:38575728] full text needed.)
- Is bassoon expressed in human astrocytes at all, given its neuron-restricted expression?
  ([PMID:40962686] assumes so.)
- Is the DAO-inhibitory interaction conserved in human, and is it stoichiometric enough to
  matter for synaptic D-serine?
- GO lacks a term for autophagy at the presynapse (and for the regulation of it); worth
  raising with the ontology.

## Environment notes

- `reactome.org` is blocked and no Reactome reference appears on this gene's GOA rows, so
  no cached `reactome/R-*.md` entry was relevant; nothing was quoted from Reactome.
- `data.pantherdb.org` is blocked, so `just phylo` was not run; no IBA row is overruled,
  so no tree extract is required.
- `rest.uniprot.org` and `current.geneontology.org` are blocked; term labels, obsoletion
  status and ancestry were checked with QuickGO and the OLS MCP, not `cache/go/terms.csv`
  (which is stale in this checkout). No term on the gene is obsolete.
- The EBI proteins API (`www.ebi.ac.uk/proteins/api`) returned 503 throughout; donor
  identities were resolved through QuickGO instead.

## Independent review fixes

Applied after an independent review of the batch-5 files (2026-12-19). Where this
section and an earlier note disagree, this section stands. Every assigner below was
read from QuickGO on the mouse or rat donor accession, per term, not from the human
GOA file.

- **The PMID:26793095 evidence-code defect was filed against the wrong resource.**
  All 48 mouse Bsn (O88737) annotations citing that reference are assigned by
  **SynGO**, not MGI — 8 for GO:0098685, 24 for GO:0098882, 8 for GO:0098978 and 8
  for GO:0098982, all IDA or IMP. The defect's `resource` is now `SYNGO`, and the
  prose in the GO:0098685 summary, reason, `asserted_value` and explanation, and in
  the PMID:26793095 `reference_review`, now says SynGO. This matters mechanically:
  `just export-source-defects` routes by `resource`, so the report would have gone to
  MGI, which never made these rows. The review-publication-type observation itself is
  unchanged and still stands.
- **Five donor rows were credited to MGI that other groups assigned.** Verified per
  term on O88737 in QuickGO (`goUsage=exact`):
  - GO:0009986, IDA, PMID:21940441 — **CACAO**
  - GO:0030425, IDA, PMID:21940441 — **BHF-UCL**
  - GO:0097091, IDA + IMP, PMID:20332206 — **SynGO**
  - GO:0098683, IDA + IMP, PMID:21092861 — **SynGO**
  - GO:0098693, IDA + IMP, PMID:21092860 — **SynGO**
  Note that the two PMID:21940441 rows have *different* assigners, so the old shorthand
  that both the cell-surface and dendrite rows came from "MGI's row" conflated two
  groups' annotations of one paper.
  Two rows really are MGI and were left alone: GO:0014069 IDA PMID:17114649 and
  GO:0044306 IDA PMID:12115694.
- **A sixth mis-attribution found on the same check, not in the review findings.**
  GO:0035418 protein localization to synapse, IGI, PMID:25652077 on O88737 is assigned
  by **ParkinsonsUK-UCL**, not MGI. Corrected in that row's summary. The reference and
  the IGI code are as described; only the assigner was wrong.
- **GO:0016242 and GO:1904667 keep ISS.** Per the batch-5 cross-batch ruling, a NEW row
  coded ISS whose WITH/FROM donor does not itself carry the term stays ISS: ISS
  (ECO:0000250) is a curator's inference from a similar protein's experimental data,
  while ISO (ECO:0000266) is the code that requires the donor to carry the annotation.
  Confirmed in QuickGO that neither donor carries its term: O88737 has no GO:0016242 row
  and O88778 has no GO:1904667 row; O88778 carries the parent GO:1904666 by IDA on
  PMID:23403927 and O88737 carries GO:1904666 by ISO. Both rows now state this in their
  reason, and the resulting gaps on the mouse and rat records are recorded above as
  curation gaps.
- **GO:0016242 annotation count corrected.** The old "231 annotations across human,
  mouse and rat" was the descendant-inclusive figure. Both numbers re-verified in
  QuickGO over taxa 9606, 10090 and 10116: **58 exact-term**, 231 including
  descendants. Now written as "58 annotations (231 including descendants)", matching
  how the other two NEW rows quote exact counts.
- **The GO:0005634 nucleus defect was over-confident.** It asked PINC for a DELETE_ROW
  at CONFIRMED while resting on an abstract-only paper (PMID:9806829,
  `full_text_available: false`), and its argument that the unread body could not hold a
  firmer author statement was asserted, not shown. Lowered to **PROBABLE / CHECK**, with
  the depth stated and the earlier assertion withdrawn: a 1998 cloning-and-mapping paper
  whose abstract lists screening, motif analysis, Northern, RT-PCR and mapping, and no
  antibody or tagged construct, probably has no localisation figure — but that is a
  judgement, not a demonstration. The row's REMOVE verdict is unaffected, because it
  rests on the contradicting experimental literature (immuno-EM placing bassoon in the
  presynaptic cytomatrix; no nuclear compartment in UniProt's subcellular-location
  block) rather than on this defect.
