# NOD2 (Q9HC29) — curation journal

Reviewer: AI annotation-reviewer. Target: human NOD2 / CARD15, UniProt Q9HC29.
Inputs used: `NOD2-uniprot.txt`, `NOD2-goa.tsv`, `NOD2-phylo.yaml`,
`NOD2-deep-research-claude-code.md`, the cached publications for all 60 cited
PMIDs, the three production GO-CAM models that contain NOD2, and
`just paint-losses human NOD2`.

## 1. Row accounting: 232 GOA rows vs 218 review blocks

This was checked rather than assumed. Joining `NOD2-goa.tsv` to the review on
(GO TERM, GO EVIDENCE CODE, REFERENCE, WITH/FROM) gives:

- 232 GOA data rows → **218 distinct claim tuples**
- 218 review blocks, 218 distinct keys, **no duplicates**
- GOA keys missing from the review: **none**
- Review keys not in GOA: **none**

So every one of the 232 GOA rows is represented; nothing was dropped or never
seeded. The 14 extra GOA rows are 14 pairs that are identical on the claim and
differ **only** in `ASSIGNED BY` and/or `DATE`:

- 13 pairs are the same bare protein-binding assertion submitted independently
  by **IntAct** and by **UniProt** (12 of them on `PMID:27812135`, one on
  `PMID:16203728`).
- 1 pair is the same `GO:0140367` assertion from **UniProt** on two dates
  (20230526 and 20231123).

218 is therefore the correct number of claims to review. Two `NEW` rows were
added on top, giving 220 blocks in the finished file.

## 2. What NOD2 is, as the evidence actually reads

NOD2 is the cytosolic receptor for muramyl dipeptide, the minimal peptidoglycan
motif shared by essentially all bacteria
[source: PMID:12527755 "We show here that Nod2 is a general sensor of peptidoglycan through the recognition of muramyl dipeptide (MDP), the minimal bioactive peptidoglycan motif common to all bacteria."].
Recognition is stereoselective
[source: PMID:12514169 "Biochemical and functional analyses identified muramyl dipeptide (MurNAc-L-Ala-D-isoGln) derived from peptidoglycan as the essential structure in bacteria recognized by NOD2."]
and is distinct from NOD1's
[source: PMID:12871942 "Whereas Nod2 detects GlcNAc-MurNAc dipeptide (GM-Di), Nod1 senses a unique diaminopimelate-containing GlcNAc-MurNAc tripeptide muropeptide (GM-TriDAP) found mostly in Gram-negative bacterial PGs."].

The binding is direct, not inferred from cellular responsiveness
[source: PMID:22857257 "we provide the first biochemical evidence for a direct, high-affinity interaction between Nod2 and MDP"],
and it happens in the LRR solenoid
[source: PMID:27748583 "The LRR domain binds to MDP with high affinity, with a KD of 212 ± 24 nM."],
with the recognition residues mapped by mutagenesis
[source: PMID:15044951 "Within the C-terminal LRRs, variable residues predicted to form the beta-strand/betaturn structure were found to be essential for the response to MDP."].

Output runs through a homotypic CARD–CARD contact with RIPK2
[source: PMID:11087742 "Nod2 interacted with the serine-threonine kinase RICK via a homophilic CARD-CARD interaction."],
which requires both of NOD2's CARDs
[source: PMID:19337385 "A RIPK2 interaction could only be observed with a construct comprising both N-terminal CARD domains of NOD2."],
to canonical NF-kappaB
[source: PMID:11087742 "Nod2 induced nuclear factor kappaB (NF-kappaB) activation, which required IKKgamma and was inhibited by dominant negative mutants of IkappaBalpha, IKKalpha, IKKbeta, and IKKgamma."]
and to p38/JNK
[source: PMID:17187069 "Our data demonstrate that CARD9 has a critical function in Nod2-mediated activation of p38 and Jnk in innate immune responses to intracellular pathogens."].

The resting receptor is ADP-bound and closed
[source: PMID:27283905 "The structure reveals an inactive closed conformation in which the subdomains in the NOD domain are closely packed by ADP-mediated and inter-domain interactions."],
which is why ADP binding is kept as a real (but regulatory, hence non-core)
molecular function.

### Where it acts

This gene has a genuine membrane story and I judged it on its own evidence
rather than deferring to the "cytosolic receptor" shorthand. Membrane targeting
is required for function
[source: PMID:15998797 "The membrane targeting of NOD2 is required for NF-kappaB activation after the recognition of bacterial muramyl dipeptide in intestinal epithelial cells."],
signalling happens from there
[source: PMID:17355968 "we demonstrate that membrane-bound versions of NOD2 and Crohn disease-associated mutants R702W and G908R are capable of responding to MDP and activating the NF-kappaB pathway from this location"],
the mechanism of attachment is a lipid anchor
[source: PMID:31649195 "We found that NOD1/2 S-palmitoylation is required for membrane recruitment and immune signaling."],
and gain-of-function variants relocate there more readily
[source: PMID:25093298 "the polymorphisms show an increased propensity for NOD2 to relocate to the plasma membrane"].
In polarized intestinal epithelium the pool is basolateral, recorded in UniProt
from two experimental publications
[source: file:human/NOD2/NOD2-uniprot.txt "Basolateral cell membrane {ECO:0000269|PubMed:16203728, ECO:0000269|PubMed:17355968}."].
The topologically exact term is `GO:0019897` extrinsic component of plasma
membrane — NOD2 is cytosolically translated, has no signal peptide and no
transmembrane segment, and sits on the inner leaflet.

That topology is what drove the one lateral location correction in this review:
`GO:0009986` **cell surface** (IDA, PMID:16714539) is defined as the *external*
face, which a palmitoylated cytosolic protein cannot occupy, so the row was
MODIFYed to `GO:0019897` rather than removed — the imaging is real, the term was
on the wrong side of the membrane.

The mitochondrial pool is real but minor and stimulus-dependent
[source: PMID:19701189 "Immunofluorescence analysis also revealed co-localization of endogenous NOD2 with mitochondria in RSV-infected A549 cells"].
Under the root-organelle policy the organelle term stays and is not refined to a
membrane sub-compartment: only ~6–7% of NOD2 is recovered in that fraction, only
after infection, and the paper reports no ER-marker control, so the crude
fraction cannot separate mitochondria from mitochondria-associated ER
membranes. Transient recruitment to an organelle surface during innate-immune
signalling is explicitly not an outer-membrane location.

**Cytoplasm.** All nine `GO:0005737` rows are `TOO_GENERAL`, never ACCEPT, and
cytoplasm appears nowhere in `core_functions.locations`. The review asserts
`located_in` cytosol on multiple IDA rows, which entails the cytoplasm rows'
own qualifier. Note that the Paneth-cell paper's own wording is cytosolic
[source: PMID:14570728 "In Paneth cells, NOD2 was located in the cytosol in close proximity to the granules that contain antimicrobial peptides."],
and that the same paper separately carries an IDA cytosol row, which is where
the informative claim lives.

## 3. The IBA rows — read on the tree, not the donor count

All seven IBA rows hang off the **same** PAINT node, `PTN004670420`, a speciation
node at Euteleostomi whose 14 leaves all sit in `PTHR24106:SF64`, the NOD2
orthologue subfamily. For every row: NOD2 is 8 steps below, **0 duplications, 0
transfers, 0 PAINT losses on the path**, and NOD2 is **inside** the clade the
seeds span. NOD2 appears in its own `WITH/FROM` in all seven — which is the
expected marker that experimental grounding exists on the target itself, and is
never circular. No source was marked `CIRCULAR_OR_REDUNDANT`, and no row was
discounted for a short donor list.

| IBA term | seeds | verdict |
|---|---|---|
| GO:0038187 PRR activity | human, mouse | ACCEPT (core MF) |
| GO:0032495 response to MDP | human, mouse, rat, bovine | ACCEPT |
| GO:0042742 defense response to bacterium | human, mouse, zebrafish | ACCEPT |
| GO:0043123 pos reg canonical NF-kB | human, mouse | ACCEPT |
| GO:0005829 cytosol | human (self only) | ACCEPT |
| GO:0002221 PRR signaling pathway | human, mouse | TOO_GENERAL (entailed by GO:0070431) |
| GO:0035556 intracellular signal transduction | human, mouse | TOO_GENERAL (entailed by GO:0070431) |

The two `TOO_GENERAL` verdicts judge the **term**, not the row's evidence or the
node placement, so no tree citation is required and none of the seven is
REMOVEd or MARK_AS_OVER_ANNOTATEDed.

**Fly Toll-pathway leakage** — checked explicitly, because it is a known failure
mode of this project. No `GO:0008063` or related *Drosophila* Toll-pathway term
appears on any of the 232 GOA rows or in `NOD2-phylo.yaml`. The PANTHER family
here is `PTHR24106` (NACHT, LRR AND CARD DOMAINS-CONTAINING) and the IBD node is
Euteleostomi-restricted, so there is no route for such a transfer. Nothing to
handle.

**PAINT losses.** `just paint-losses human NOD2` reports exactly one: an IRD at
`PTN004670420` on `GO:0140678` (molecular function inhibitor activity), dated
20260507, blocking the IBD at `PTN009081784`, not re-annotated below. I checked
whether any review row sits on that term: the tool's own "Review rows" column
reads `-`, and grepping the 218 blocks confirms **no row carries GO:0140678**.
So there is nothing to act on and no row was invented for it. The loss is
biologically sensible — some NLRs in this family inhibit, NOD2 activates.

## 4. The 50 protein-binding rows

Applied the protein-binding policy exactly: never `MARK_AS_OVER_ANNOTATED`;
`MODIFY` where the **cited paper itself** supports an informative term;
otherwise `REMOVE` as uninformative, stating each time that removal does not
mean the interaction is false; `UNDECIDED` where it cannot be adjudicated.

**6 MODIFY**, and only where the cited paper maps the contact surface itself.
Two go to `GO:0050700` CARD domain binding:

- PMID:18511561 (CASP1) [source: PMID:18511561 "We found that NOD2 through its N-terminal caspase recruitment domain directly binds and activates caspase-1 to trigger IL-1beta processing and secretion in MDP-stimulated macrophages"]
- PMID:19337385 (RIPK2) [source: PMID:19337385 "A RIPK2 interaction could only be observed with a construct comprising both N-terminal CARD domains of NOD2."]

The other four go to the domain the partner actually presents: two to
`GO:0032089` NACHT domain binding (NLRC4/CLAN), one to `GO:0030275` LRR domain
binding (ERBIN), one to `GO:0071987` WD40-repeat domain binding (ATG16L1). Those
three cases are set out in the bullets below, because an earlier pass of this
review removed them on the mistaken ground that GO had no term for the domain
engaged.

**44 REMOVE.** Every one is a bare `GO:0005515` row — confirmed by counting:
the REMOVE set contains no other term. Several rows deserved a specific reason,
either for the domain term they were upgraded to or for *not* being upgraded:

- **ERBIN** (4 rows): `GO:0050700` CARD domain binding is tempting but wrong,
  because the contact runs the other way — NOD2 supplies the CARD and ERBIN
  supplies the LRR
  [source: PMID:16714539 "the LRR of Erbin and the caspase activating and recruiting domains of Nod2 were necessary for this interaction"],
  and GO:0050700 means binding *to* a CARD. The domain NOD2 binds here is an
  LRR, so the PMID:16714539 row, which maps the contact, is MODIFY →
  `GO:0030275` LRR domain binding. The two PMID:16203728 rows and the
  PMID:30833792 interactome row map no interface of their own and stay REMOVE.
- **NLRC4/CLAN**: the abstract of PMID:11472070 reads as CARD–CARD, but the
  fuller follow-up attributes the contact to NACHT–NACHT
  [source: PMID:15107016 "Through heterotypic NACHT-domain interactions, CLAN was found to associate with Nod1, Nod2 and NAC"],
  and GO does have a term for that, so both NLRC4/CLAN rows are MODIFY →
  `GO:0032089` NACHT domain binding. The second PMID:15107016 row, whose partner
  is CASP1, stays REMOVE: in that paper the NOD2–pro-caspase-1 complexes are
  bridged by CLAN rather than shown as a direct contact.
- **NLRP3 / NLRP12**: NOD2 contributes its CARDs, but those partners carry pyrin
  domains, so GO:0050700 would misdescribe the contact.
- **Four further RIPK2 rows** (PMIDs 21931826, 22829933, 27812135, 35273242):
  the interaction is correct and is retained at the informative level
  elsewhere, but these papers co-precipitate without mapping the interface, so
  per the policy's "do not invent a specific function from interaction evidence
  alone" they are removed rather than modified.
- **ATG16L1** (PMID:23376921): functionally the most important interaction in
  the set — UniProt records a dedicated binding motif on its strength
  [source: file:human/NOD2/NOD2-uniprot.txt "DOMAIN: The ATG16L1-binding motif mediates interaction with ATG16L1."]
  — and while GO mints no per-protein "ATG16L1 binding" term, it does have one
  for the domain engaged, so the row is MODIFY → `GO:0071987` WD40-repeat domain
  binding rather than removed. The broader question of how to annotate the
  autophagy role is still raised as a suggested question.
- **VCP** (PMID:35273242): CARD1-dependent and variant-sensitive
  [source: PMID:35273242 "Immunoprecipitation-coupled mass spectrometry unveiled the ATPase valosin-containing protein (VCP) as novel interaction partner of wildtype NOD2, while the binding to the NOD2 variant p.E54K was abrogated."],
  but VCP contributes an AAA-ATPase domain, not a CARD.

The informative binding terms that already exist were kept rather than
flattened: `GO:0050700` (ACCEPT, core), `GO:0030544` Hsp70 ×2, `GO:0051879`
Hsp90, `GO:0019901` protein kinase binding ×3, `GO:0043130` ubiquitin binding
(all KEEP_AS_NON_CORE), and `GO:0019899` enzyme binding (TOO_GENERAL, entailed
by the kept protein-kinase-binding rows).

## 5. Disease and phenotype rows — required ≠ participates

NOD2 attracts a lot of organism-level annotation, and a knockout or variant
phenotype shows the gene is **required**, which is not the same as doing the
work. I downgraded rather than accepted wherever the readout was organism- or
cell-population-level:

`KEEP_AS_NON_CORE` for temperature homeostasis, regulation of appetite, DC
antigen processing and presentation, DC cytokine production, type 2 immune
response, IL-10/IL-17/IL-1beta/IL-6/IL-8/TNF production, gamma-delta T cell
activation, B cell activation, intestinal stem cell homeostasis, host-mediated
modulation of intestinal microbiota composition, epithelial cell proliferation,
ERK1/2 cascade, mitophagy, macrophage apoptosis — 35 rows in all.

Two were pushed further to `MARK_AS_OVER_ANNOTATED`:

- **`GO:0045747` positive regulation of Notch signaling pathway** (ISS from
  mouse). The furthest of all the transferred rows from anything NOD2 does
  molecularly; nothing in the human literature, UniProt FUNCTION or the three
  GO-CAM models connects NOD2 to Notch. The plausible route is indirect through
  crypt stem-cell behaviour, which is already annotated as `GO:0036335`.
- **`GO:0007584` response to nutrient** (IEA from rat). NOD2's ligand is a
  bacterial cell-wall fragment, not a nutrient. The nearest real findings are
  about microbiota-derived muropeptides and are annotated as regulation of
  appetite.

Note the direction of the T-cell rows: IL-17 is produced by the T cell, not by
the NOD2-expressing dendritic cell
[source: PMID:17919942 "The role of NOD2 in this IL-23-IL-1-IL-17 axis could be confirmed in NOD2-deficient DCs, such as DCs from selected Crohn's disease patients."],
which is cell-extrinsic and so non-core by construction. The B-cell row is the
one adaptive row that is cell-intrinsic — the B cells themselves express
functional NOD2 — but it is still only costimulatory
[source: PMID:20844241 "We show that NOD1 and NOD2 have the ability to augment the BCR-induced activation independently of physical T cell help."].

Both `GO:0045944` positive regulation of transcription by RNA polymerase II rows
are `MARK_AS_OVER_ANNOTATED`: the transcription is done by NFKB1 and RELA, which
is exactly how GO-CAM `641ce4dc00000050` models it (those two get
DNA-binding transcription factor activity on chromatin; NOD2 gets only the
receptor activity at the membrane). NOD2 has no DNA-binding domain.

## 6. The LPS row — the one I was asked to look at hardest

`GO:0071222` cellular response to lipopolysaccharide, IMP, PMID:27812135.

NOD2 is **not** an LPS sensor, and the human genetics says so outright:
[source: PMID:12514169 "Notably, peripheral blood mononuclear cells from individuals homozygous for the major disease-associated L1007fsinsC NOD2 mutation responded to lipopolysaccharide but not to synthetic muramyl dipeptide."]
— i.e. the cellular LPS response survives complete loss of NOD2 function while
the MDP response is abolished. The early reports of NOD2 conferring LPS
responsiveness were later traced to MDP in the preparations.

So what does the cited paper actually show? I searched its cached full text for
every occurrence of "LPS" and "lipopolysaccharide". There is **no LPS
perturbation experiment on NOD2**. The only LPS data are a qRT-PCR expression
array
[source: PMID:27812135 "The expression of Nod2 and 10 NIP genes was studied by qRT-PCR arrays upon MDP, LPS or LPS + MDP stimulation"],
whose Table 2 shows NOD2 mRNA up 4.05-fold after LPS (against 17.8-fold after
MDP). That is the *converse* direction — LPS induces NOD2 expression — and it
matches UniProt's INDUCTION line rather than any claim of participation.

Verdict: `MARK_AS_OVER_ANNOTATED`, not REMOVE, because a gene whose
transcription an agonist induces is conventionally given a "response to" term;
plus a `WRONG_EVIDENCE_CODE` source defect proposing **IMP → IEP** at PROBABLE
confidence (full text cached and exhaustively searched for the relevant strings).

By contrast the `GO:0071225` MDP row from the *same paper* is ACCEPTed: MDP is
the cognate ligand, the induction is far stronger, and the paper tests all three
Crohn variants
[source: PMID:27812135 "we show that the interaction of 8 NIPs is compromised with the 3 main CD associated NOD2 mutants (R702W, G908R and 1007fs)"].

## 7. Other corrections worth recording

- **`GO:1901224` positive regulation of non-canonical NF-kappaB signal
  transduction** (IMP, PMID:25093298) → MODIFY to `GO:0043123`. The cached full
  text contains none of "non-canonical", "p100", "p52" or "RelB"; its assays are
  NF-kappaB reporter readouts, and GO-CAM `641ce4dc00000050` routes NOD2 through
  RIPK2/TAK1/IKK-beta to NFKB1 and RELA. Recorded as a `WRONG_TERM` defect,
  PROBABLE.
- **`GO:0007249` canonical NF-kappaB signal transduction** → MODIFY to
  `GO:0043123`. NOD2 triggers the cascade rather than executing it; the GO-CAM
  makes the same regulator/process split.
- **`GO:0050727` regulation of inflammatory response** → MODIFY to `GO:0050729`
  (sign correction, and also a descendant). The direction is not in doubt
  [source: PMID:11385577 "Wild-type NOD2 activates nuclear factor NF-kappaB, making it responsive to bacterial lipopolysaccharides; however, this induction was deficient in mutant NOD2."].
- **Two `UNDECIDED` rows, both reference problems I could not settle.**
  `GO:0030277` cites PMID:17058067, whose abstract-only cached record never
  mentions NOD2 or CARD15 and is about mucin genes
  [source: PMID:17058067 "These data suggest that the disturbed expression of mucin genes and the connection to the NFkappaB pathway may influence the integrity of the intestine and therefore contribute to the pathophysiology of IBD."].
  `GO:0044877` cites PMID:17337451, whose abstract reports the interaction for
  **Nod1**
  [source: PMID:17337451 "we performed a yeast two-hybrid screening and discovered that Nod1 interacts with several components of the COP9 signalosome through its CARD domain"].
  Per the project rule, an abstract that foregrounds a paralog or omits the gene
  is a *query*, not a correction: both are SUSPECTED, `requested_change: CHECK`,
  with open full-text requests, and neither is REMOVEd.
- **`GO:0003779` actin binding** (IDA, PMID:24790089) →
  `MARK_AS_OVER_ANNOTATED` with a `CHECK_FIGURES_TABLES` full-text request.
  Actin appears nowhere in UniProt's 30-plus curated interactor list nor in any
  GO-CAM; the paper is an interactor screen. Not removed, because the full text
  is not cached and the curator saw the figure.
- **`GO:0005856` cytoskeleton** → `MARK_AS_OVER_ANNOTATED`. Binding GEF-H1 (a
  microtubule-associated RhoGEF) and vimentin is partner binding, not residence;
  cytoskeleton is explicitly outside the set GO places under cytoplasm, so the
  granularity route is unavailable.

## 8. Precomposed "X involved in Y" terms

Two rows carry them: `GO:0002720` positive regulation of cytokine production
involved in immune response, and `GO:1900017` the inflammatory-response
equivalent. Both describe a downstream transcriptional output rather than a core
activity, so following the precomposition policy both are kept
`KEEP_AS_NON_CORE` **on the precomposed term** rather than MODIFYed to the
genus — decomposing them would require a replacement I would ACCEPT, and I would
not. No `decomposed_into` is therefore needed for either.

## 9. The two NEW rows, and what I declined to propose

GOA has nothing at all for NOD2's antiviral branch, although UniProt records it
with experimental evidence. I propose two rows, both non-core:

- **`GO:0003727` single-stranded RNA binding** (IDA, PMID:19701189).
  *Participation*: NOD2 itself does the binding, and selectively
  [source: PMID:19701189 "we detected interaction of NOD2 with RSV ssRNA (Fig. 4e). In contrast, GAPDH mRNA (which is enriched in total cellular mRNA) did not associate with NOD2"];
  NOD1 tested in parallel does not bind.
  *Comparator check, run by term id*: RIGI (IMP, IBA, IEA), IFIH1 (IDA, IBA) and
  TLR7 (IMP, ISS, IEA) all carry it — **the query returns positives**, so the
  absence on NOD2 is informative rather than a malformed-query artefact.
- **`GO:0032728` positive regulation of interferon-beta production** (IDA,
  PMID:19701189 + PMID:24671169). A regulation term, so regulatory participation
  suffices, and NOD2 performs the upstream sensing step
  [source: PMID:19701189 "Thus our results obtained with cell lines and primary cells demonstrated that activation of NOD2 by ssRNA results in IFN-β production."],
  with an independent human gain-of-function line
  [source: PMID:24671169 "Stable overexpression of NOD2 in HFFs restricts HCMV replication in association with increased levels of IFN-β and IL8."].
  *Comparator check*: RIGI, IFIH1 and TLR7 all carry it; query returns
  positives.

Caveat recorded on both: the antiviral role is much less replicated than the
peptidoglycan role, PMID:19701189 carries a 2010 erratum, and the deep-research
report classes viral ssRNA sensing as secondary. Neither row is in
`core_functions`.

**Declined, deliberately:**

- `GO:0051607` defense response to virus — its strongest support is mouse
  knockout susceptibility (necessity, not participation) plus human
  overexpression. Raised as a question instead.
- `GO:0010508` positive regulation of autophagy — **barred**: the gene already
  carries its descendant `GO:1901526` positive regulation of mitophagy, and
  CLAUDE.md rejects proposing an ancestor of a term the gene already has.
- `GO:0098792` xenophagy — not barred, and biologically the best fit for
  ATG16L1 recruitment to the bacterial entry site, but the primary paper
  (Travassos 2010) is not in the cache and UniProt's own wording is hedged
  [source: file:human/NOD2/NOD2-uniprot.txt "possibly by recruiting ATG16L1 at the site of bacterial entry"]. Question,
  not assertion.
- `GO:0005524` ATP binding — the Walker A motif is annotated at 299–306 and the
  deep research cites a 2012 JBC study showing purified NOD2 binds and
  hydrolyses ATP, but that paper is not cached and the report gives only a PMC
  link, so I could not cite a PMID without guessing one. The comparator result
  is also mixed: NLRP3 and NLRC4 carry it by IDA, but NOD1 is absent too.
  Question, not assertion.

## 10. GO-CAM cross-check

Required reading before proposing anything NEW, and it paid off. All three
production models containing NOD2 (`641ce4dc00000050`, `641ce4dc00000430`,
`646ff70100000049`) give it the **same** activity — `GO:0038187` pattern
recognition receptor activity — with process `GO:0032495`/`GO:0071225` and
location plasma membrane or cytosol. That is exactly the core-function shape I
settled on independently, and it is why:

- `GO:0038187` and `GO:0050700` are the two `core_functions.molecular_function`
  entries;
- the plasma-membrane rows are ACCEPTed rather than treated as overexpression
  artefacts;
- `GO:0045944` and `GO:0007249` are corrected — the models give those to the
  NF-kappaB transcription factors, not to NOD2;
- no NEW row duplicates something a curator already modelled differently.

The model's own review notes the same membrane/cytosol duality I landed on
("Although NOD2 is usually described as a cytosolic receptor for MDP, the
protein is also localized at the plasma membrane").

## 11. Quote-support audit

Ran a verbatim check of all 113 `supporting_text` values against the cached
sources (handling UniProt flat-file line-wrap continuations). Three were
near-miss non-verbatim and were fixed: a stray double hyphen in a PMID:20534456
quote, a lower-cased sentence opening in PMID:27812135, and "we found that" for
"and found that" in PMID:17187069.

Then re-read every quote against the claim it sits under, looking for the
verbatim-but-unsupporting failure. Seven were repointed or strengthened:

1. `GO:0001659` temperature homeostasis cited a UniProt line about **appetite**
   only. Replaced with the longer sentence that actually reaches body
   temperature.
2. `GO:0005886` IEA row claimed "four independent experimental publications" but
   the quote was truncated at the line wrap and showed one PubMed id. Extended
   to show all four.
3. `GO:0016323` claimed "two independent publications"; same truncation.
   Extended to show both.
4. `GO:0009986` had a two-word quote, "S-palmitoyl cysteine", supporting a claim
   about inner-leaflet tethering. Replaced with the UniProt PTM sentence naming
   ZDHHC5 and the recruitment requirement.
5. `GO:0005886` IMP row cited only the disease-variant clause; added the direct
   membrane-recruitment sentence.
6. `GO:0050727` MODIFY asserted a **sign** that its quote did not establish;
   added the NF-kappaB activation sentence.
7. `GO:0032760` TNF row's quote was about the CARD9 interaction; added the
   cytokine-production sentence.

One quote was left deliberately mismatched-but-declared: `GO:0046645`
gamma-delta T cell activation cites a UniProt line about helper and regulatory T
cells, and the `reason` says so in those words rather than implying the line
covers gamma-delta cells.

All cited PMIDs, Reactome ids and `file:` paths resolve to files present in the
working tree; the resolution check reported no unresolvable references.

## 12. Final counts

218 GOA-derived rows + 2 NEW = 220 blocks.

| action | n |
|---|---|
| ACCEPT | 95 |
| REMOVE | 44 (all bare `GO:0005515`) |
| KEEP_AS_NON_CORE | 35 |
| TOO_GENERAL | 25 |
| MARK_AS_OVER_ANNOTATED | 7 |
| MODIFY | 10 |
| UNDECIDED | 2 |
| NEW | 2 |

Source defects raised: 4 — `WRONG_REFERENCE` on PMID:17058067 (SUSPECTED,
CHECK), `WRONG_GENE_PRODUCT` on PMID:17337451 (SUSPECTED, CHECK),
`WRONG_EVIDENCE_CODE` IMP→IEP on the LPS row (PROBABLE, REPOINT), `WRONG_TERM`
GO:1901224→GO:0043123 (PROBABLE, REPOINT).
