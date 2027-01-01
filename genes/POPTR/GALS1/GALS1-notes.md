# GALS1 (Potri.005G258900, A0A2K2AMS7) — curation notes

## Why this gene

GOA holds four rows for this protein, all propagated: `GO:0005737` cytoplasm (IBA),
`GO:0016020` membrane (IEA), and `GO:0016757` glycosyltransferase activity twice (IBA and
IEA). None of them mentions galactan. Yet this is the protein whose crystal structure and
enzymology were published in *Nature Plants* in 2023 — the first structure of any CAZy GT92
member, solved on the *Populus* enzyme itself, not on an ortholog
[source: PMID:36849618 "This study is focused on GalS1 from Populus trichocarpa (Potri.005G258900; Extended Data Fig. 1)."].
So the curation gap here is not a judgement call about an over-annotation; it is a
three-year-old primary paper on this exact accession that GOA has not picked up.

## What the protein is

A Golgi-localised, single-pass membrane glycosyltransferase that elongates the
β-1,4-galactan side chains of the pectic polysaccharide rhamnogalacturonan I (RG-I).
Architecture, from the poplar structure (PDB 8D3T, 8D3Z):
[source: PMID:36849618 "Each GalS1 monomer contained a stem region (residues 97–107) and two globular domains: a CBM95 (residues 108–221) connected by a linker region (residues 222–228) to a GT-A fold glycosyltransferase domain (residues 229–495)"].

- **GT-A catalytic domain** (229–495): inverting, metal-dependent. The DxD motif is
  D331/D333, extended to DxDE by E334
  [source: PMID:36849618 "We also determined that E334 is essential for UDP-Gal binding, extending the DxD motif to a DxDE motif in GT92."];
  H435 coordinates the Mn²⁺ seen in the 2.56 Å structure
  [source: PMID:36849618 "Investigation of the Mn2+-bound GalS1 structure shows that the conserved His435 is directly involved in coordination of Mn2+"];
  H414 is the catalytic base, which is unusual — most inverting GT-A enzymes use Asp or Glu
  [source: PMID:36849618 "As hypothesized, H414 acts as a catalytic base since no other residues closer to the donor seem possible and mutating this residue to alanine leads to a complete loss of activity."].
  All of these residue positions were checked against the cached sequence (495 aa) and match.
- **CBM95** (108–221): the founding member of a new CAZy carbohydrate-binding module family,
  which binds the RG-I **backbone** and not the galactan product
  [source: PMID:36849618 "We showed that GalS1-CBM95 specifically binds unbranched pectic RGI29,30 isolated from non-adherent Arabidopsis thaliana mucilage."],
  [source: PMID:36849618 "In contrast, GalS1-CBM95 did not interact with galactotetraose, polygalacturonic acid or xylohexaose on the basis of a signal-to-noise ratio cut-off below 5"].
  Deleting it abolishes activity, so it is not a bolt-on: the proposed role is to tether the
  enzyme to the polymer it decorates
  [source: PMID:36849618 "the CBM95 functions to bring the GalS1 enzyme in proximity to the RGI backbone to enable chain elongation"].
- **Stem region** (97–107): forms an antiparallel "handshake" homodimer, and is required for
  activity
  [source: PMID:36849618 "Despite the presence of the GT92 catalytic domain, the GalS1-ΔSTEM variant was inactive"].

## Bifunctionality: elongate, then cap

The poplar enzyme, like *Arabidopsis* GALS1, uses two donors
[source: PMID:36849618 "Analysis of the P. trichocarpa GalS1 activity confirms that it is also a bifunctional enzyme and is able to catalyse the synthesis of long β-1,4-galactan chains using galactotetraose an an acceptor as well as the termination of extension by addition of two Arap residues"]
(the "an an" is a typo in the published text, quoted verbatim). Donor screening against eight
UDP-sugars gave only two hits
[source: PMID:36849618 "WT GalS1 displayed specific hydrolysis activity for both UDP-Gal and UDP-Arap"].
In *Arabidopsis* the capping reaction is what sets chain length
[source: PMID:29418030 "Transfer of Arap to galactan prevents further addition of galactose residues, resulting in a lower degree of polymerization."].
This is why the review carries two core functions rather than one.

## What it does *not* do

GALS enzymes extend existing galactosyl stubs; they do not attach the first Gal to the RG-I
backbone. The *Arabidopsis* triple mutant settles this
[source: PMID:30184190 "RG-I in the triple mutants retained branching indicating that the initial Gal substitutions on the RG-I backbone are added by enzymes different from GALS."],
and the poplar paper states the consequence plainly
[source: PMID:36849618 "all available genetic and biochemical evidence supports that GalS1 catalyses galactan chain extension but is not involved in attaching the initial Gal residue(s) to the RGI backbone. Thus, the GalT that adds the initial Gal residues to the RGI backbone is still unknown."].
That bounds the molecular-function claim: elongation, not initiation. It is recorded as a
knowledge gap because nobody has tested whether GalS1 can initiate on an unsubstituted
backbone — the triple-mutant result shows only that *something else* can.

## The missing GO term

GO has no molecular-function term for galactan synthase activity. Searching QuickGO and OLS
for "galactan" returns `GO:0033943` galactan 1,3-beta-galactosidase activity (a hydrolase),
`GO:2001081` (1->4)-beta-D-galactan binding, `GO:0031218` arabinogalactan endo-1,4-beta-
galactosidase activity, the process term `GO:0010401`, and one obsolete process; searches for
"galactan synthase activity" and "galactan galactosyltransferase activity" return no matching
term at all. The consequence is visible upstream: TAIR annotates *Arabidopsis* GALS1
(AT2G33570) to `GO:0003831` beta-N-acetylglucosaminylglycopeptide beta-1,4-galactosyltransferase
activity by IDA from PMID:23243126 — but that term's definition is the mammalian reaction on a
GlcNAc-glycopeptide acceptor, whereas the paper assayed transfer onto β-1,4-galactopentaose
[source: PMID:23243126 "Heterologously expressed and affinity-purified GALS1 could transfer Gal residues from UDP-Gal onto β-1,4-galactopentaose. GALS1 specifically formed β-1,4-galactosyl linkages and could add successive β-1,4-galactosyl residues to the acceptor."].
That looks like the nearest available child of `GO:0035250` being used for want of the right
one, so it is filed as a `WRONG_TERM` source defect against TAIR at `PROBABLE`/`CHECK`: the
cached entry for PMID:23243126 is abstract-only, so a GlcNAc-acceptor assay in the full text
cannot be ruled out from here, and the real fix is the new term rather than a repointing.

A second, smaller ontology gap: the process side has `GO:0010401` pectic galactan metabolic
process but no biosynthetic child, so a synthase has to be annotated to the metabolic parent.
Not proposed here (one term per review keeps the proposal reviewable), but worth raising.

## Localisation: why IC and why the membrane term

The poplar protein was expressed in HEK293S cells as a secreted fusion, so the paper says
nothing about where it sits in a plant. Two independent lines support Golgi membrane:
the RuleBase-predicted transmembrane helix at 26–46 in the cached UniProt record, and the
ortholog's established Golgi targeting
[source: PMID:32742297 "YFP-AtGALS1 is known to be efficiently targeted to Golgi"],
with the UDP-Gal donor being imported into the Golgi lumen for this enzyme
[source: PMID:25492673 "UDP-Gal formed by UGE2 must be transported into the Golgi lumen to be used by GalS1"].
Per `projects/ORGANELLES.md` that is enough for the sub-compartment term, so the review adds
`GO:0000139` Golgi membrane rather than the root `GO:0005794`, and does not add both, since
the membrane term entails the organelle and a `NEW` row that is an ancestor of another adds
no coverage.

The evidence code is `IC`, not `ISS`. A `GO_REF:0000024` transfer carries an
experimentally-verified row across to the ortholog, and when O22807's own GOA is inspected the
experimental location is `GO:0005794` Golgi apparatus (IDA, PMID:23243126) while its
`GO:0000139` row is an `IEA` keyword mapping (`GO_REF:0000044`) — so there is no
experimentally-verified membrane row to transfer. What the review asserts is an inference it
authors: the ortholog's organelle location plus this protein's own single transmembrane helix
plus a reaction that happens in the lumen. Rule 4 of `projects/ORGANELLES.md` names that code
for exactly this situation (add the sub-compartment as a `NEW` row, usually IC, and record the
lines of evidence in `review.reason`), and the project's own worked list carries the identical
correction for SFT2D3: a `NEW` row re-based from ISS to IC once it turned out that what was
being transferred was not an experimentally-verified row.

## The IBA rows, read against the tree

`just phylo POPTR GALS1` puts both IBA rows' IBD at `PTN000485605`, the root of PTHR21461 at
Eukaryota: 477 leaves, 61 species, 43 subfamilies. The gene is 18 steps below it. The seeds
bracket the node rather than sitting under one branch, and they are biologically
heterogeneous — AT2G33570 is *Arabidopsis* GALS1 (a one-to-one ortholog at 72% identity) while
WBGene00019763 is *C. elegans* galt-1, which galactosylates the α1,6-core fucose of N-glycans.
A node spanning both can only assert the generic activity, which is exactly what it asserts.
So the IBA rows are **sound but uninformative**, not wrong: `TOO_GENERAL`, with the precise
activities asserted from this protein's own assays. No IRD or IKR loss lies on this lineage
(`just paint-losses` reports none); the one IKR in the family, at `PTN008576767`, is on the
insect branch.

## Poplar biology: where this enzyme acts, and where it probably doesn't

β-1,4-galactan is a secondary-wall and tension-wood polymer
[source: PMID:23243126 "β-1,4-galactan is relatively abundant in secondary walls, especially in tension wood that forms in response to mechanical stress."],
and in aspen tension wood it is one of the matrix polymers trapped by cellulose microfibrils in
the gelatinous layer
[source: PMID:26378099 "β-(1→4)-Galactan and type II arabinogalactan were the main large matrix polymers retained by cellulose microfibrils that were specifically found in tension wood."].
It is tempting to read PtGalS1 as *the* G-layer galactan synthase. High-resolution tension-wood
transcriptomics says otherwise: it is the paralogs, not this gene, that track G-layer formation
[source: PMID:42846099 "Populus GALS genes showed two diverged expression patterns during G-layer formation: downregulation (PtGALS1) or upregulation peaking at T5 (PtGALS2-A, PtGALS2-B) similar to G-layer RG-I backbone biosynthetic genes"],
[source: PMID:42846099 "RG-I galactan synthesized by RG-I galactan synthase (GALS; GT92) (Prabhakar et al., 2023) is the most abundant insoluble matrix polysaccharide of G-layer (Gorshkova et al., 2015), and PtGALS2-A is a G-layer marker."].
PtGALS1 is *downregulated* during G-layer formation. So no tension-wood process term is
proposed for this gene; the review stops at the polymer-level process it demonstrably
catalyses. Which poplar paralog makes G-layer galactan is recorded as the second knowledge gap.

UniProt's *P. trichocarpa* reference proteome (UP000006729) lists 15 entries carrying
PANTHER PTHR21461, spread over subfamilies SF12, SF16, SF55, SF56 and SF69. That is not 15
loci: several are duplicate gene models of the same locus across assembly versions, which show
up as same-length pairs in the same subfamily (612/612, 601/601, 594/594, and this gene's own
495/495 pair), so the real family size is nearer 11. What matters here is that this gene, with
its v4 twin `A0A2K2ALW1`, is the only SF56 entry — the subfamily PANTHER names GALACTAN
BETA-1,4-GALACTOSYLTRANSFERASE GALS1 — while the paralogs that track G-layer formation sit
elsewhere in the family.

## Housekeeping

- `A0A2K2ALW1` is the v4 gene-model entry for the same locus (`POPTR_005G258900v4`), 495 aa,
  differing from `A0A2K2AMS7` at a single position (T211M). Not a gene-model issue; noted so a
  later reviewer does not treat it as a paralog.
- No `-deep-research-*.md` file exists for this gene. Falcon/Edison is not installed in this
  environment and the repository forbids writing one's own content under that name, so the
  literature was assembled by hand (Europe PMC, QuickGO, OLS) and recorded here instead.
  Consensus search was unavailable (the account's included usage was exhausted).
- Papers cached while researching this gene but not cited in the review, kept because they are
  on-topic for poplar GT92 and a later reviewer of a sibling paralog will want them (no claim
  in the review rests on any of them):
  - PMID:31111606 — whole-genome annotation of poplar carbohydrate-active enzymes. Its Table 1
    tabulates GT92 among the families compared between *Populus* and *Arabidopsis*, but the
    table's columns are mangled in our cached text extraction, so no count is quoted from it
    here; the family membership used above comes from UniProt and PANTHER instead.
  - PMID:41068574 — genome-wide ascertainment and expression of a plant glycosyltransferase
    family.
  - PMID:33276159 — the BPC1/BPC2–GALS1 regulatory module controlling cell wall β-1,4-galactan
    in Arabidopsis; regulation of the ortholog, not of this gene.
  - PMID:39942912 — multiprotein complexes of plant glycosyltransferases; considered and not
    used, since nothing places GalS1 in a complex (its only demonstrated oligomer is the
    homodimer, which the review annotates).
  - PMID:40709820 — combined arabinan and galactan deficiency and pollen meiosis in
    Arabidopsis; a *gals* triple-mutant phenotype in another organ, not transferable to poplar.
