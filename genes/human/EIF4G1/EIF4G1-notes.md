# EIF4G1 (Q04637) — curation notes

Human eukaryotic translation initiation factor 4 gamma 1 (eIF4GI, p220), 1599 aa.
Reviewed for the [stress granule](../../../projects/STRESS_GRANULES.md) cohort
(issue 3953), where EIF4G1 is listed under "Translation machinery". The gene is
also the eIF4F scaffold that the
[integrated stress response](../../../projects/INTEGRATED_STRESS_RESPONSE.md)
project's eIF2alpha arm feeds into, so both projects can cite this review.

## Provenance note

No provider deep-research file exists for this gene. `just deep-research human
EIF4G1 --provider perplexity` was attempted during this review and failed:
`Provider 'perplexity' not available. Available: claude_code`. Per CLAUDE.md,
nothing here is named `-deep-research-*.md`; these are my own notes, with
provenance recorded inline. Evidence comes from the cached publications in
`publications/`, the UniProt record `EIF4G1-uniprot.txt`, and QuickGO queries
run on 2026-11-30 (comparator checks, recorded below).

## What the protein is

A long scaffold carrying three ordered modules on a disordered backbone. UniProt
`FT DOMAIN` gives MIF4G 565..792, MI 1241..1363 and W2 1433..1599; six
MobiDB-lite `Disordered` regions cover 1..77, 166..222, 239..319, 332..600,
667..713, 731..757 and 1024..1227, and `FT COMPBIAS` marks 18 low-complexity
stretches. UniProt's own named binding regions lay the partners out along the
chain: PABPC1-binding 172..200, EIF4E-binding 607..618, eIF3/EIF4A-binding
682..1085, EIF4A-binding 1450..1599, and 1585..1599 "Necessary but not
sufficient for MKNK1-binding". Two `FT SITE` entries mark the viral cleavage
points: 674..675 by the foot-and-mouth disease virus leader protease and
681..682 by enterovirus/rhinovirus protease 2A — both inside the
eIF3/eIF4A-binding region and downstream of the eIF4E site, which is why
cleavage splits the cap end from the ribosome end.

- PABP binding maps to the newly extended N-terminus: [source: PMID:9857202 "a 29 amino acid sequence in the new N-terminal region as the PABP-binding site"], and
  [source: PMID:9857202 "Co-immunoprecipitation experiments showed that the extended eIF4GI binds PABP"].
- Two independent eIF4A sites: [source: PMID:9372926 "human eIF4G possesses two separate eIF4A binding domains in the middle third"]; the C-terminal one is absent from
  yeast.
- eIF3 contact resolved to subunits c, d and e, in two sub-domains, both needed:
  [source: PMID:24092755 "eIF4G contains two distinct eIF3-binding subdomains"] and
  [source: PMID:24092755 "both of these subdomains are required for efficient mRNA recruitment to the ribosome and stimulate translation"].
- MKNK1/MKNK2 dock on the C-terminus, which is how eIF4E gets phosphorylated;
  adenovirus 100K protein evicts MNK1 from that same site
  [source: PMID:10880459 "Adenovirus 100k protein is shown to bind the C-terminus of eIF4G in vivo and in vitro, the same region bound by Mnk1"].

UniProt records eight isoforms arising from both alternative initiation (B, C, D,
E from Met-41, Met-88, Met-165, Met-197 of isoform A) and alternative splicing
(7, 8, 9). None of the GOA rows carries an isoform qualifier, and no functional
difference between them is established in the papers reviewed here, so the
review makes no isoform-specific claims.

## Core activity

eIF4G1 is the scaffold subunit of eIF4F. UniProt states the complex's job
directly: [source: file:human/EIF4G1/EIF4G1-uniprot.txt "Component of the protein complex eIF4F, which is involved in the recognition of the mRNA cap, ATP-dependent unwinding of 5'-terminal secondary structure and recruitment of mRNA to the ribosome"]. The textbook account of where it sits is
[source: PMID:19239892 "A preassem-bled 43S PIC containing Met-tRNAi and eIFs 1, 1A, 2, 3, and 5 is recruited to the capped 5' end of mRNA, which is facilitated by the cap-binding factor eIF4E and its partners, eIF4G and eIF4A, in the eIF4F complex"] and [source: PMID:19239892 "At least in mammals, eIF3 also forms a protein bridge to the mRNA by interacting with eIF4G"].

Two activities are worth separating from "is a subunit of eIF4F":

1. **Adaptor/scaffold.** It physically bridges macromolecules that otherwise do
   not touch: the cap (via eIF4E), the poly(A) tail (via PABPC1), the helicase
   (eIF4A) and the 40S-bound eIF3. [source: PMID:25255371 "serving as a scaffolding protein binding several other initiation factors, other proteins, and RNA"].
   This is why the review moves the existing `molecular adaptor activity`
   (GO:0060090) row down to `protein-macromolecule adaptor activity`
   (GO:0030674), whose definition covers bringing a protein together with
   "another macromolecule such as a lipid or a nucleic acid".
2. **Setting the initiation mode.** eIF4G1 does not simply hand mRNA over; which
   partner occupies its common binding site decides how the start codon is
   found. [source: PMID:29987188 "We report that eIF4G1 exists in two complexes, either with eIF4E or with eIF1"], and [source: PMID:29987188 "eIF4G1 also associates with eIF1, and both promote scanning and AUG selection"]. eIF4E-eIF4G1 antagonises
   eIF1-driven scanning and is what TISU-element mRNAs need. This is the reason
   the review keeps `translational initiation` (GO:0006413) as a core claim
   alongside the more specific `cap-dependent translational initiation`
   (GO:0002191): the protein genuinely works in more than the cap-scanning mode.

eIF4G1 also *activates* eIF4A rather than merely binding it — the MIF4G contact
locks the helicase's two lobes in the productive arrangement
[source: PMID:19239892 "Binding to eIF4G helps to hold the two lobes of eIF4A together and align the DEAD-box motifs in the orientation required for ATP-dependent helicase activity"]. No GO row captures this, and no good term exists: a
QuickGO query on 2026-11-30 found `GO:1902280 regulation of RNA helicase
activity` carries exactly one annotation in human (CASC3), so there is no
convention to join and no positive-regulation child at all. Recorded as a
suggested question rather than asserted as a `NEW` row.

## The 2008 knockdown paper and its eleven annotations

Eleven GOA rows trace to one paper, [PMID:18426977], whose full text is cached.
It is a good paper and the experiments are sound; the question for this review is
which of its readouts are things eIF4G1 *does*.

What it actually shows: depletion is only mildly global
[source: PMID:18426977 "protein synthesis rates in eIF4GI-silenced cells were decreased by only 20% compared with control cells"], elongation is untouched
[source: PMID:18426977 "ribosome half-transit times were similar in control and eIF4GI-depleted cells"], but the cap complex does not form
[source: PMID:18426977 "silencing of eIF4GI largely blocked assembly of eIF4F cap-initiation complexes"]. Selectivity runs through uORF-containing, low-
abundance messages, Skp2 being the worked example
[source: PMID:18426977 "eIF4GI depletion blocks Skp2 mRNA translation"]. The
physiological consequences follow from that: [source: PMID:18426977 "eIF4GI depletion impairs cell proliferation, bioenergetics, and mitochondrial activity, thereby promoting autophagy"], and [source: PMID:18426977 "consistent with autophagy induction by eIF4GI depletion"].

So the chain is: lose eIF4G1 -> lose eIF4F -> lose translation of a specific
mRNA class -> lose Skp2/bioenergetic proteins -> G1 arrest, low ATP, autophagy.
The gene is *necessary* for each endpoint; the entity performing the G1/S
transition is SKP2/CDK, and the entity performing autophagy is the autophagy
machinery. Those rows are therefore marked over-annotated, not removed — the
experiments stand, the participation claim does not.

The localisation rows from the same paper rest on a real figure:
[source: PMID:18426977 "in both the nucleus and cytoplasm"] (Fig. S1 C-D,
immunofluorescence with knockdown as the specificity control), which is why the
nucleus row is kept as non-core rather than doubted. `GO:0005840 ribosome
located_in`, by contrast, has no support anywhere in the paper: grepping the
full text for "ribosom" returns the half-transit-time assay (which pellets
ribosomes to measure released nascent protein, not eIF4G1), the S6-phosphorylation
blots and discussion citations. eIF4G1 joins the 48S transiently; it is not a
ribosome resident.

## `positive regulation of eIF4F complex assembly` is the wrong kind of term

`GO:1905537` is annotated to EIF4G1 by IMP ([PMID:18426977]) and IPI
([PMID:23041282]). The IMP rests on the sentence quoted above — silencing eIF4G1
blocks eIF4F assembly — which is true by construction, because eIF4G1 *is* a
subunit of eIF4F. That is already said, correctly, by the four
`part_of GO:0016281` rows.

QuickGO, 2026-11-30, three queries by term id (the id form, because filtering a
`geneProductId` query on the returned term-name field silently returns nothing):

- `GO:1905537` — 86 annotations, **all** of them EIF4G1 orthologs: one human
  IMP+IPI pair, two rodent ISO rows, 83 IEA rows across other vertebrates. The
  whole term is this one human annotation, propagated.
- `GO:1905536` (the negative counterpart) — 16 annotations, and the experimental
  ones are the actual regulators: Drosophila `Thor` (4E-BP), `4E-T` and `cup`,
  all IDA. These are proteins that sequester eIF4E and so prevent assembly.
- `GO:0097010` (the non-regulatory assembly term) — 48 annotations, the
  experimental ones on *S. cerevisiae* TIF3 (eIF4B) by IMP/IGI, plus fungal
  orthologs. TIF3 is an accessory factor, not an eIF4F subunit.

Read together: the eIF4F-assembly terms are for factors that act *on* the
complex from outside it, and no eIF4F subunit anywhere carries one. The comparator
check here returns a positive result for the role it is meant to test (4E-BPs and
eIF4B both show up), so the absence of subunits is informative rather than an
artifact of the query. Both EIF4G1 rows are marked over-annotated. The review
does not propose `GO:0097010` as a replacement, for the same reason.

## Stress granules: a passenger, not a nucleator

eIF4G1 is a canonical stress-granule component, by IDA and by the UniProt
subcellular-location keyword: [source: PMID:17984221 "Most components of the preinitiation complex, such as eIF3, eIF4A, eIF4E, eIF4G, and poly(A)-binding protein, congregate into SGs under stress conditions"]. In that paper the gene
doing the work is DAZAP2/PRTB, which binds eIF4G and drives granule formation
[source: PMID:17984221 "PRTB was recruited to SG under sodium arsenite and heat stress conditions"].

A `NEW GO:0034063 cytoplasmic stress granule assembly` row was considered and
rejected. QuickGO, 2026-11-30, `goId=GO:0034063&taxonId=9606&goUsage=exact`: 87
annotations, 36 distinct symbols. The experimental set is nucleators and
regulators — G3BP1, G3BP2, TIA1, ATXN2, ATXN2L, UBAP2L, PRRC2C, CSDE1, YTHDF1-3,
FMR1, C9orf72, DDX3X, ANG, OGFOD1, HECA, RPS23 — and **DAZAP2 itself, by IMP**,
exactly the gene that PMID:17984221 shows doing the assembling. No eIF4F subunit
carries it: not EIF4E, not EIF4A1, not PABPC1, not any eIF3 subunit. EIF2S1 has
it only by IEA/ISS. So the convention is clear and the query demonstrably returns
positives: initiation factors that are swept into granules when initiation
stalls are not annotated as assembling them. The stress-granule row stays as a
non-core location.

## Nucleus

Two independent IF studies put eIF4G1 in the nucleus ([PMID:17984221],
[PMID:18426977]) and UniProt carries the `Nucleus` location. What it does there
is not established. [PMID:15361857] reports eIF4G is required for the pioneer
round of translation, and [PMID:19648179] describes the CBP80/20-dependent
initiation pathway that the pioneer round uses — [source: PMID:19648179 "After CBP80/20-dependent translation, CBP80/20 is replaced by cytoplasmic cap-binding protein eIF4E, which directs steady-state translation"] — but that pathway is
built around CTIF and CBP80, not eIF4G1. Kept as a non-core location and
recorded as a knowledge gap.

## Viral cleavage and the C-terminal fragment

Enterovirus/rhinovirus 2A and aphthovirus L proteases cut eIF4G1, separating the
cap-binding end from the rest: [source: PMID:8961935 "Cleavage of eIF4G results in the separation of the eIF4E-binding domain from the ribosome- and helicase-binding domains of the factor"]. The cleavage site can be mutated without loss of
function [source: PMID:8961935 "Alteration of the cleavage site had no effect on factor activity"], which is the cleanest demonstration that host shut-off is caused by
the proteolysis itself. The liberated C-terminal fragment still supports
IRES-driven translation; this review does not add a host-virus-interaction row
(no GOA row asserts one and the annotations would belong to the viral protease),
but the UniProt `Translational shunt` keyword and the `(Microbial infection)`
SUBUNIT blocks record the biology.

## Parkinson disease

EIF4G1 was reported as the PARK18 locus (MIM 614251, autosomal dominant
late-onset PD; UniProt cites PubMed:21907011), but the causal role is contested
rather than settled, and the top-level `description` hedges it accordingly:
the PD review cited below opens by saying "its role in the PD-related
neurodegeneration is unclear", the association has had prominent replication
failures, and no mechanism linking the variants to neurodegeneration has been
established. Two GOA rows are IGI with the C. elegans VPS-35
ortholog, from [PMID:25533483], whose abstract states the interaction was
followed "from yeast to an animal model" and that "EIF4G1 upregulation causes
defects associated with protein misfolding". Only the abstract is cached, so the
review does not dispute the curator's reading; the rows are kept as non-core,
since a worm-neuron readout of EIF4G1 overexpression is not a core human
function. The PD review [PMID:25765080] is the source of five TAS rows; it is a
narrative clinical review and its stress statement is explicitly hedged
("functional studies have suggested that these variants *may* impair the ability
of cells to rapidly and dynamically respond to stress"), which is why
`regulation of cellular response to stress` is marked over-annotated.

## ATP binding

`GO:0005524 ATP binding` is an IDA from [PMID:25255371], an NMR study reporting
"a low-affinity ATP binding site facing the ATP-binding cleft of eIF4A". The
authors' own framing is a hypothesis: [source: PMID:25255371 "suggesting that regulation of the local ATP concentration may be an additional"] reason for the activity
enhancement. eIF4G1 has no nucleotide-binding fold, no `FT BINDING` feature for
ATP in UniProt, and nothing downstream requires the site. Real measurement,
unestablished relevance — marked over-annotated per the project's
measured-activity-is-not-function rule.

## Membrane

`GO:0016020 membrane located_in` is HDA from [PMID:19946888], an NK-cell
membrane-proteome survey. eIF4G1 has no transmembrane segment or lipid anchor in
UniProt, and an abundant cytosolic scaffold that rides on ER-associated
polysomes is the expected passenger in a crude membrane fraction. Marked
over-annotated rather than removed: eIF4G1 does translate on
membrane-associated ribosomes, so the claim is not flatly false, just not a
residency.

## Ontology queries re-run on 2026-12-03 (PR review follow-up)

Recording the raw output so these three facts are self-checking next time, rather
than resting on prose.

1. **`GO:0008135` is not an ancestor of `GO:0003743`.** This is the one ontology
   fact four `ACCEPT` rows turn on, so it was re-confirmed from both directions:

   ```
   GET /QuickGO/services/ontology/go/terms/GO:0003743/ancestors?relations=is_a,part_of
     -> GO:0019538, GO:0008150, GO:0008152, GO:0009059, GO:0009058, GO:0006413,
        GO:0044238, GO:0009987, GO:0003674, GO:0006412, GO:0043170, GO:0003743,
        GO:0180051, GO:0160307, GO:0010467
     (GO:0008135 absent)

   GET /QuickGO/services/ontology/go/terms/GO:0008135/descendants?relations=is_a
     -> ['GO:0008135']   (no is_a descendants at all)
   ```

   Both terms now sit under the newer `GO:0180051 translation factor activity`
   ("A molecular function required for translation of a mRNA into a protein
   functioning as part of initiation, elongation or termination of translation"),
   which is what makes them siblings. `GO:0008135` is itself a leaf, so the
   restructuring is complete rather than partial.

2. **`GO:0030674` definition**, quoted in the `GO:0060090` MODIFY `reason` and
   verified verbatim against the live term: "An adaptor activity that brings
   together two or more macromolecules in contact, permitting those molecules to
   function in a coordinated way. The adaptor can bring together two proteins, or
   a protein and another macromolecule such as a lipid or a nucleic acid."

3. **`GO:0031369` has exactly three children** — `GO:0008190` eIF4E binding,
   `GO:0031370` eIF4G binding, `GO:0071074` eIF2 binding. Searching for
   eIF4A-, eIF3- and eIF1-binding terms returns no such class (only those three
   plus the eIF2/eIF2B/eIF3 *complex* terms). This is why the
   `translation initiation factor binding` row is kept rather than refined: see
   the revision note below.

## Review follow-up revisions (2026-12-03)

Three changes made in response to the PR review:

- **`GO:0003723` HDA row (PMID:22658674): `TOO_GENERAL` -> `MODIFY` ->
  `GO:0003729 mRNA binding`.** Interactome capture crosslinks RBPs to RNA in
  living cells and then recovers the poly(A) RNA, so what the atlas defines is
  "the mRNA interactome of proliferating human HeLa cells" — this row's own
  evidence resolves the RNA species, which is the bar CLAUDE.md sets for MODIFY.
  The IEA (InterPro MIF4G-like signature) and TAS siblings stay `TOO_GENERAL`
  because their evidence stops at RNA. This leaves a `MODIFY`/`TOO_GENERAL` split
  on one term, which the legacy `inconsistent_review_actions` check warns about;
  the split is the pattern the cytoplasm policy itself prescribes (a direct row
  whose evidence resolves the location is MODIFY, propagated rows are not) and it
  appears in 35 merged reviews, `GO:0005737` in ME1, ACP1, FXR1, PRDX1/2, ID2 and
  PDE4B among them.
- **`GO:0031369` row: `TOO_GENERAL` -> `ACCEPT`.** The original reason rested on
  `GO:0008190` eIF4E binding entailing the row, but that covers one of four
  partners. The eIF4A (two independent sites), eIF3c/d/e and eIF1 contacts are
  central to this review's own core functions, no other kept row names them as
  initiation factors (`GO:0030674` says eIF4GI joins macromolecules, not which),
  and per query 3 above GO has no child term for any of them. So the parent is as
  precise as the ontology allows for three quarters of what the row records, and
  CLAUDE.md's rule for that case is to keep it — `ACCEPT`, since binding the
  initiation factors *is* the scaffold activity. The ontology gap is raised as a
  `suggested_questions` entry instead of acted on.
- **PARK18 hedged in `description`, and PMID:25765080 re-scored `DISPUTED`.** The
  standalone summary asserted the locus as settled while the review's own verdict
  on its only source was the opposite; the paper's abstract says "its role in the
  PD-related neurodegeneration is unclear". `DISPUTED` ("correctly cited but the
  claim is contested") fits better than `LOW_QUALITY`: the paper is not weak, the
  association is.

## Decisions summary

- Core: eIF4F scaffold/adaptor, cap-dependent initiation, eIF4E binding, mRNA
  binding, cytosol, `part_of` eIF4F.
- Two MODIFYs: `GO:0060090 molecular adaptor activity` -> `GO:0030674
  protein-macromolecule adaptor activity`, and the `GO:0003723` HDA row ->
  `GO:0003729 mRNA binding`.
- Broad ancestors marked `TOO_GENERAL`, each entailed by a specific term
  accepted elsewhere in the review: `RNA binding` (the IEA and TAS rows, whose
  evidence stops at RNA), `translation`, `positive regulation of protein
  metabolic process`. `translation initiation factor binding` is **kept**, not
  marked too general: GO has no child for three of its four partner contacts
  (see the 2026-12-03 queries). `cytoplasm` is
  `TOO_GENERAL` under the project's cytoplasm policy (cytosol and stress granule
  are both asserted; none of the four rows' own evidence separates them, and the
  IF rows distinguish nuclear from cytoplasmic, which the policy says is not
  cytosol).
- 42 bare `GO:0005515` rows removed under the protein-binding policy. Removal
  does not question any interaction; the informative content is on the eIF4E-,
  adaptor- and complex-membership terms.
- Over-annotated: ribosome, membrane, ATP binding, both eIF4F-assembly-regulation
  rows, and the four downstream knockdown phenotypes (autophagy, cell growth,
  energy homeostasis, G1/S).
- `GO:0008135 translation factor activity, RNA binding` (4 rows) is **accepted**,
  not marked too general. It looks like an ancestor of `GO:0003743 translation
  initiation factor activity` and was first reviewed that way, but the ontology
  has been restructured: `GO:0003743` is now `part_of GO:0006413 translational
  initiation` and the two molecular-function terms are siblings, so neither
  entails the other and `GO:0008135` makes the separate claim that eIF4GI is an
  RNA-binding translation factor. This review's own accepted terms support that
  claim twice (direct mRNA binding, initiation factor activity). Checked by
  ancestor query against QuickGO on 2026-11-30 after `just validate` flagged the
  four rows.
- No `NEW` rows. The two candidates considered (stress-granule assembly, RNA
  helicase regulation) both failed a comparator check that was first shown to
  return positives.
