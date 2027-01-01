# RAD3 (*Saccharomyces cerevisiae*, P06839 / YER171W) — curation notes

Curation journal for the GO annotation review. Provenance is recorded inline as
`[SOURCE "verbatim supporting text"]`. No provider deep-research file was available for
this gene: `just deep-research yeast RAD3 --provider perplexity` failed in this
environment (`ERROR - Provider 'perplexity' not available. Available: claude_code`), so
the literature below was read directly from the cached `publications/PMID_*.md` records
and from the UniProt flat file. The one provider file present is
`RAD3-deep-research-sgd.md`, SGD's hand-written gene description, assessed under
`reference_review` in the review YAML.

## 1. Identity and the paralogue trap

P06839 is the budding-yeast **XPD orthologue**: a 778-residue DEAH-family helicase that
is a subunit of TFIIH. `RAD3` carries the synonym **`REM1`** in UniProt
[source: file:yeast/RAD3/RAD3-uniprot.txt "Name=RAD3 {ECO:0000303|PubMed:2987851}; Synonyms=REM1;"],
which matters for the recombination annotations in section 6.

Two name collisions to keep straight while reading the literature:

- ***S. pombe* `rad3`+ is a different gene** — the ATR/Mec1 checkpoint kinase, not the
  TFIIH helicase. The pombe TFIIH helicase is `rad15`/`SPAC1D4.12` (P26659), which is the
  PomBase seed in RAD3's IBA rows. A merged PR (#2877, "Review SCHPO rad3 evidence")
  concerns that other gene.
- **`RAD25`/`SSL2`** is the *other* TFIIH helicase (XPB), opposite polarity and a
  dsDNA translocase. Several papers that assay Rad3 foreground Ssl2 in the title.

PANTHER places RAD3 in `PTHR11472` subfamily `SF1` (`GENERAL TRANSCRIPTION AND DNA
REPAIR FACTOR IIH HELICASE SUBUNIT XPD`); the family also holds RTEL1, DDX11/ChlR1,
FANCJ and bacterial DinG, all DNA helicases of the same superfamily
[`file:yeast/RAD3/RAD3-phylo.yaml`].

## 2. Catalytic activities

**ssDNA-dependent ATPase.** [source: PMID:2957691 "The purified RAD3 protein shows a single-stranded DNA-dependent ATPase activity that catalyzes hydrolysis of ATP to ADP and Pi."] Mg²⁺ is required, Mn²⁺ partially substitutes
[source: file:yeast/RAD3/RAD3-uniprot.txt "ssDNA-dependent ATPase activity requires Mg(2+); Mn(2+) can"].

**5'→3' DNA helicase.** [source: PMID:2827162 "We now show that the RAD3 protein also possesses a helicase activity that unwinds duplex regions in DNA substrates"] and [source: PMID:2827162 "The RAD3 helicase translocates along single-stranded DNA in the 5'----3' direction."] It will
unwind long duplexes [source: file:yeast/RAD3/RAD3-uniprot.txt "will unwind over 800 bp dsDNA"].
UniProt assigns EC 5.6.2.3 on PubMed:25775526 and PubMed:2827162.

The 1987 paper read its own 5'→3' polarity as a replication-fork activity
[source: PMID:2827162 "it unwinds DNA duplexes in advance of the replication fork during DNA replication"]. That reading did not survive: Rad3 is a TFIIH subunit, not a replicative
helicase, and the polarity is now understood as the lesion-scanning direction on the
damaged strand. The EC 5.6.2.3 reaction text UniProt inherited still says "at the
replication fork"; this is an EC-level wording issue, not a claim about Rad3, and is
noted rather than reported.

**ATPase and helicase are one coupled activity**, not two: the Walker A lysine mutant
loses both and keeps ATP binding [source: PMID:2846277 "the point mutation of Lys-48 to arginine abolishes the RAD3 ATPase and DNA helicase activities but not the ability to bind ATP"],
and the two activities share a pH optimum
[source: file:yeast/RAD3/RAD3-uniprot.txt "Optimum pH is 5.6 for both helicase and ATPase activities, suggesting"].

**[4Fe-4S] cluster, and it is not decorative.** [source: PMID:16973432 "Three absolutely conserved cysteine residues provide ligands for the Fe-S cluster, which is essential for the helicase activity of XPD."] with the yeast experiment in the same paper
[source: PMID:16973432 "Yeast strains harboring mutations in the Fe-S domain of Rad3 (yeast XPD) are defective in excision repair of UV photoproducts."]. UniProt records Cys115→Ser as
"Extremely UV-sensitive". The cluster is delivered by the cytosolic iron-sulfur assembly
(CIA) targeting complex via Mms19/Met18 [source: PMID:22678362 "facilitates iron-sulfur cluster insertion into apoproteins involved in methionine biosynthesis, DNA replication, DNA repair, and telomere maintenance"] — this is the basis of the Reactome row in section 7.

**RNA:DNA hybrid unwinding** is also reported
[source: file:yeast/RAD3/RAD3-uniprot.txt "Able to unwind an RNA:DNA hybrid (PubMed:1719538)."],
from PMID:1719538. No GO row covers it and I did not find a GO molecular function for
hybrid unwinding that is better than the 5'→3' DNA helicase term already asserted, so it
is raised as a question rather than as a `NEW` row.

## 3. Damaged-DNA binding is a separable function

[source: PMID:8132553 "we show that RAD3 binds preferentially to UV-damaged DNA over nondamaged DNA"], with an apparent preference for (6-4) photoproducts, and — the part that matters
for the review — [source: PMID:8132553 "The rad3 Arg-48 mutant protein, which lacks the DNA helicase activity, also binds UV-damaged DNA preferentially, indicating that DNA helicase and damage binding are two distinct and separable functional entities in RAD3."] So
`GO:0003684` is not a restatement of the helicase; it is its own claim.

## 4. Complex membership

- **TFIIH core, 7 subunits**: Rad3, Ssl2, Tfb1, Tfb2, Ssl1, Tfb4, Tfb5
  [source: PMID:26340423 "TFIIH can be resolved biochemically into a seven subunit core complex containing XPD/Rad3, XPB/Ssl2, p62/Tfb1, p52/Tfb2, p44/Ssl1, p34/Tfb4, and p8/Tfb5"].
  Tfb4 was added and Tfb3 moved to the kinase module in PMID:14500720.
- **holo-TFIIH, 10 subunits**: core plus TFIIK (Ccl1, Kin28, Tfb3)
  [source: PMID:19818408 "The S. cerevisiae holo-TFIIH complex contains ten polypeptide subunits that include Ssl2, the core TFIIH sub-complex comprising Rad3, Tfb1, Tfb2, Ssl1, Tfb4 and Tfb5, and the TFIIK sub-complex, which contains Ccl1, Tfb3 and Kin28"].
  Rad3 is the physical bridge between the two modules: it contacts TFIIK through Tfb3
  [source: PMID:26340423 "XPD/Rad3 also interacts directly with the CAK via its MAT1/Tfb3 subunit inhibiting the helicase activity of XPD (Busso et al."], and the Tfb3-binding surface was
  mapped to the Rad3 Arch domain [source: PMID:27381459 "we used site-specific cross-linking to localize the Tfb3-binding surface on the Rad3 Arch domain"].
- **NEF3 = TFIIH + Rad2**, the repair-specific subassembly that targets the Rad2
  3′ endonuclease to the lesion [source: PMID:8855246 "These results identify a novel subassembly consisting of TFIIH and Rad2, which we have designated as nucleotide excision repair factor 3."]. GO's definition of `GO:0000112` names Rad3 explicitly.

## 5. The two pathways, and which one needs the helicase

**NER needs the helicase.** The reconstitution experiment is decisive:
[source: PMID:8631896 "we show that neither TFIIHi nor a mixture of purified Rad3 and Rad25 proteins is active in NER but that the combination of TFIIHi with Rad3 and Rad25 promotes the incision of UV-damaged DNA"] and
[source: PMID:8631896 "The NER efficacy of TFIIH is greatly diminished or abolished upon substitution of Rad3 with the rad3 Arg-48 mutant protein"]. Genetically, UV-sensitive
`rad3` alleles cluster in the helicase motifs
[source: PMID:2174856 "Most of these alleles were found to carry mutations located in consensus motifs for DNA helicases."]. The mutant is also required for cross-link removal, not only
pyrimidine dimers [source: PMID:7026973 "the excision-repair system, represented by the rad3 mutations, is required both for the removal of monoadducts, causing single-strand break formation, and for the removal of cross-links"].

**Transcription does not need the helicase.** The E236Q active-site substitution separates
the two roles cleanly [source: file:yeast/RAD3/RAD3-uniprot.txt "E->Q: Loss of 5'-3' helicase activity of TFIIH,"],
the note continuing "transcription still occurs, has no effect on DNA translocase
activity." Rad3's transcription role is therefore **structural** — holding TFIIK onto core
TFIIH — while Ssl2 supplies the translocase that opens the promoter
[source: PMID:25775526 "Here we show that yeast TFIIH contains an Ssl2-dependent double-stranded DNA translocase activity."].

**Reading note on PMID:25775526.** Its title and abstract are about Ssl2, and nothing in
the abstract assays Rad3. It is nevertheless the paper UniProt cites with `ECO:0000269`
for both the 5'→3' helicase activity of Rad3 and the Glu236→Gln mutagenesis, i.e. the
full text contains the Rad3 experiment. This is exactly the "title foregrounds a paralogue"
case, and the `GO:0043139` EXP row keyed to it is **not** mis-attributed.

## 6. The recombination annotations, and a sign error

Three GOA rows annotate RAD3 to mitotic recombination. All three rest on *hyper-rec*
mutant phenotypes, i.e. on loss of a **suppressing** function:

| row | reference | what the paper reports |
|---|---|---|
| `GO:0000019` regulation of mitotic recombination, IMP | PMID:10713167 | RAD3 and SSL2 **inhibit** short-sequence recombination |
| `GO:0000019` regulation of mitotic recombination, IMP | PMID:9799251 | novel `rad3` alleles **stimulate** recombination between short repeats |
| `GO:0045951` **positive** regulation of mitotic recombination, IMP | PMID:24189665 | `rem1-1` (= a `rad3` allele) is a **hyper-rec** mutation |

"Nucleotide excision repair/TFIIH helicases RAD3 and SSL2 inhibit short-sequence recombination and Ty1 retrotransposition by similar mechanisms." (PMID:10713167) —
the title is the finding. [source: PMID:9799251 "Novel alleles of the RAD3 and SSL1 genes, which code for components of a basal transcription and UV-damage-repair complex in Saccharomyces cerevisiae, have been found to stimulate recombination between short, repeated sequences."], and the function is separable from repair
[source: PMID:9799251 "Genetic analysis indicates that this function is independent of UV-damage repair and mutation avoidance"]. A third, independent allele survey agrees
[source: PMID:2174856 "Several rad3 mutator alleles also resulted in increased levels of mitotic recombination."].

So the wild-type gene product **decreases** mitotic recombination, and the two
`GO:0000019` rows should be the negative child `GO:0045950`.

`GO:0045951` (**positive** regulation) is the wrong sign. PMID:24189665 is Malone, Golin &
Esposito 1980, and its abstract names the allele's direction outright
[source: PMID:24189665 "reml-l, a mitosis-specific hyper-rec mutation"]. A hyper-rec mutant means
the wild-type product suppresses; `REM1` is RAD3's own synonym, so the gene attribution is
right and only the direction is wrong. Recorded as a `WRONG_TERM` source defect against
SGD at `PROBABLE` confidence — the direction is stated in the abstract and corroborated by
two other papers, but the full text was not read, so it goes upstream as a query.

Mechanism, for what it is worth: the effect runs through DNA degradation rather than
through recombination enzymes [source: PMID:10713167 "these mutations cause an increase in the physical stability of broken DNA molecules and unincorporated Ty1 cDNA, which leads to higher levels of short-sequence recombination"]. That is a real regulatory role but a
peripheral one next to NER and transcription, so the rows are kept non-core.

## 7. The Reactome cytosol row

`GO:0005829` cytosol, TAS, Reactome:R-SCE-2564817. The event is
[source: Reactome:R-SCE-2564817 "A complex of four proteins termed CIA targeting complex is involved in the delivery of the Cfd1-Nbp35-bound Fe/S cluster to specific target apoproteins."], and Rad3 appears in it as a **client apoprotein**
[source: Reactome:R-SCE-2564817 "helicases of the DNA repair pathway (Rad3) or of telomere maintenance, and primases"]. The row is therefore the compartment Reactome assigns to the
cluster-insertion reaction, not a localisation finding about Rad3. Every localisation
statement for the protein itself is nuclear
[source: file:yeast/RAD3/RAD3-uniprot.txt "SUBCELLULAR LOCATION: Nucleus {ECO:0000305}."], and
maturation en route to a compartment is not residence in it. Marked over-annotated rather
than removed: a cytosolic apo-Rad3 pool is a reasonable inference from the CIA biology,
it is just not a place Rad3 acts.

## 8. Phylogeny of the IBA rows

`just phylo yeast RAD3` (PANTHER 19.0) returns five IBA rows, and RAD3 is **itself a seed
in all five** [source: file:yeast/RAD3/RAD3-phylo.yaml "RAD3 is itself a seed: its own experimental annotation is among the evidence for the node."]. Node placements:

- `GO:0006289`, `GO:0005634`, `GO:0006366`, `GO:0003684` → `PTN000158239`, the Eukaryota
  speciation node, 108 leaves, **one subfamily** (SF1). A single-subfamily node is as tight
  as a PAINT node gets; RAD3 sits 10 steps below it with no duplication and no PAINT loss
  on the path, and the other seeds are one-to-one orthologues.
- `GO:0003678` DNA helicase activity → `PTN000158192`, the family root at LUCA, 443 leaves
  across 10 subfamilies. Deep, but apt: every subfamily under it (XPD, RTEL1, DDX11, FANCJ,
  DinG) is a DNA helicase, and 8 of the 11 seeds share RAD3's own branch.

Nothing here is challenged, so no tree-evidence quote is needed in the review.

## 9. Term-granularity decisions

Four molecular-function rows stop at terms that say nothing once the specific ones are
asserted, and are marked `TOO_GENERAL`: `GO:0003676` nucleic acid binding (which nucleic
acid?), `GO:0004386` helicase activity (on what?), `GO:0016818` hydrolase acting on acid
anhydrides (a grouping term over `GO:0016887`), and `GO:0008094` ATP-dependent activity
acting on DNA (which activity?).

`GO:0003677` DNA binding, `GO:0003678` DNA helicase activity, `GO:0016887` ATP hydrolysis
activity, `GO:0006289` NER and `GO:0006366` transcription by RNA polymerase II are kept as
asserted. They are informative claims in their own right, and in each case the more
specific term is **already a separate GOA row on this gene** (`GO:0003684`, `GO:0043139`,
`GO:0006367`), so a MODIFY asking the resource to deepen the general row would ask for
something the annotation set already has.

I considered and rejected `GO:0000717` "nucleotide-excision repair, DNA duplex unwinding"
as a refinement of the NER rows: it is **obsolete** (OLS: "The reason for obsoletion is
that the term represents a molecular function"), which is also why no `NEW` row proposes it.
`GO:0006283` transcription-coupled NER was considered and not proposed: UniProt describes
TFIIH as acting in both global and transcription-coupled NER, but the TC-NER-specific
factor in yeast is Rad26, and no row or paper read here places Rad3 specifically in the
coupled sub-pathway. Raised as a question instead.

**The transcription core function does carry a molecular function.** An earlier draft of
this review left `molecular_function` empty on core function 3 and said GO had no term for
holding one module of a complex onto another. That claim was too strong. `GO:0005198`
structural molecule activity is live and its definition is almost the role as stated -
"the action of a molecule that contributes to the structural integrity of a complex" - and
`GO:0140223` general transcription initiation factor activity is live and already used in
this corpus (`genes/human/TBPL1`). The schema's own shape for an accessory or structural
subunit is exactly these two together: the subunit-specific activity in
`molecular_function` and the complex-level activity in `contributes_to_molecular_function`.
The review now records `GO:0005198` for Rad3 and a contribution to `GO:0140223` for
assembled TFIIH. What remains genuinely open, and is the narrowed question, is only whether
GO wants a *more specific* child of `GO:0005198` for module tethering; that is an editors'
call and is not a gap this review should assert.

## 10. Open questions carried into the review

- Does the Rad3 RNA:DNA hybrid helicase activity (PMID:1719538) have a biological role, and
  is a GO molecular function needed for hybrid unwinding?
- Is Rad3 required for transcription-coupled NER specifically, separably from global NER?
- Does GO want a term more specific than `GO:0005198` for holding one module of a complex
  onto another, as Rad3 holds TFIIK on core TFIIH with its helicase dispensable?

## 11. Reconciling the two readings of where the helicase is required

The 1988 and 1996 results on the Arg-48 (Lys48Arg) helicase-dead protein read in opposite
directions, and the review now says so explicitly rather than carrying both unflagged.
[source: PMID:2846277 "it can incise UV damaged DNA, but does not remove pyrimidine dimers"] puts
the helicase requirement *after* incision; [source: PMID:8631896 "The NER efficacy of TFIIH is greatly diminished or abolished upon substitution of Rad3 with the rad3 Arg-48 mutant protein"] puts it *at* incision. The tiebreaker is the intervening paper, which measures
incision in the same mutant directly: [source: PMID:1719538 "confers a substantial reduction in the incision of UV-damaged DNA"]. So the incision that the 1988 study detected was reduced
rather than intact, and the post-incision placement does not follow from it. The PMID:2846277
finding is marked `DISPUTED` with `superseded_by` both later papers; the observation itself
is not withdrawn.
