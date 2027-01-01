# CTSS (human cathepsin S, UniProtKB:P25774) — curation journal

## 0. Provenance and limits of this pass

Provider deep research was **not available** in this container: no deep-research
provider API key is configured and the attempted runs timed out, so there is no
`CTSS-deep-research-<provider>.md`. Per `CLAUDE.md` ("NEVER write your own content and
name it `-deep-research-{provider}.md`") the synthesis below lives here instead. Every
assertion is tied to one of: the 17 cached PMIDs in `publications/`, the cached Reactome
entries under `reactome/`, `CTSS-uniprot.txt`, or `CTSS-phylo.yaml`. Full text is cached
for only 4 of the 17 PMIDs (22864553, 22952693, 25037231, 30612035); the rest are
abstract-only, which bounds several verdicts below.


> **Correction (2026-12-31): provider deep research was not run, not unavailable.**
>
> The statement above is wrong on its central point and is corrected here rather than quietly
> rewritten, because it is a claim about how this review was produced. A working deep-research
> provider **does** exist in this repository and needs no additional API key:
> `just deep-research-claude-code <organism> <GENE>` (the `deep-research-claude-code` recipe in
> `project.justfile`, which runs `scripts/deep_research_wrapper.py` with the `claude-code` provider
> against the local Claude Code login). The provider is demonstrated by artifact rather than by
> assertion, and by merged artifacts rather than by an unmerged sibling pull request: `main` already
> carries 80 `*-deep-research-claude-code.md` files.
>
> **The accurate statement is that provider deep research was never run for this gene — not that it
> was unavailable.** The distinction matters: as written, the note tells a later curator that the
> tooling was broken, when in fact a documented step of the review workflow was skipped.
>
> **Why it was skipped.** The reviewing session confirmed that no `PERPLEXITY_API_KEY`,
> `FUTUREHOUSE_API_KEY` or `OPENAI_API_KEY` was set and concluded from those absences that no
> provider worked, without ever enumerating the available `just` recipes. That is a clean negative
> obtained from the wrong query — which reads like a finding and is not one, and is the specific
> failure this project's own guidance warns about.
>
> **What is unchanged.** No file was ever fabricated under a `-deep-research-*` provider name, which
> `CLAUDE.md` forbids and which remains correct here. The synthesis in this file is genuinely the
> reviewer's own, assembled from the sources it lists (cached publications, the UniProt flat file, the
> PANTHER extract and, where applicable, cached Reactome entries and live ontology queries), and no
> curation verdict in the review rests on the mistaken availability claim.
>
> **Current state.** The research gap is still open: a later attempt to run the provider for this gene
> was refused by the permission classifier of the session doing the curation, so it has not been
> filled. Backfilling it is a maintainer follow-up, and `CLAUDE.md` asks that missing research be
> generated rather than regenerated over existing output.

Ontology facts (definitions, `is_a` ancestry, EC and Reactome cross-references) were read
from the local GO semsql snapshot at `/root/.data/oaklib/go.db` rather than asserted from
memory.

## 1. What the protein is

Cathepsin S is a 331-residue preproenzyme (signal peptide 1-16, activation peptide 17-114,
mature chain 115-331) and a **papain-family (clan CA, family C1) cysteine endopeptidase**,
EC 3.4.22.27. The catalytic triad read off the UniProt feature table against the sequence
is **Cys139 / His278 / Asn298** — the three `FT ACT_SITE` positions carry PROSITE
ProRules PRU10088/89/90 (THIOL_PROTEASE_CYS / _HIS / _ASN) and the residues at those
positions in the deposited sequence are C, H and N respectively. The record states
[source: file:human/CTSS/CTSS-uniprot.txt "Belongs to the peptidase C1 family."] and the reaction
as [source: file:human/CTSS/CTSS-uniprot.txt "and more activity on the Z-Val-Val-Arg-|-Xaa compound."],
i.e. cathepsin-L-like with a shifted P2 preference. The PANTHER family is
[source: file:human/CTSS/CTSS-phylo.yaml "family_name: CYSTEINE PROTEASE FAMILY C1-RELATED"]
(PTHR12411, subfamily PTHR12411:SF741 CATHEPSIN S).

It is made as a zymogen: [source: PMID:9524075 "Cathepsin S, a lysosomal cysteine protease, is synthesized as inactive precursor."]
and [source: PMID:9524075 "It is activated in the lysosomes by a proteolytic cleavage of the propeptide."].
Anything measured on the proenzyme, or on in vitro autoactivation, is therefore **not**
evidence about the mature enzyme's physiological function, and I did not use such results
to support a function row.

Two properties set it apart from most lysosomal cathepsins and explain much of its
annotation profile: a **restricted, myeloid/lymphoid expression pattern**
[source: PMID:8157683 "only cathepsin S shows a restricted tissue distribution, with highest levels in spleen, heart, and lung"],
and **retention of activity at near-neutral pH** —
[source: PMID:1373132 "The recombinant enzyme was found to be elastinolytic toward 3H-labeled elastin (bovine ligamentum nuchae) at pH 5.5 but with 25% of this activity retained at pH 7.0."].
The second is what lets a secreted or surface-delivered pool act outside the lysosome.

## 2. The core function: MHC class II invariant-chain processing

This is why the gene is in the project, and the evidence is direct and old.
[source: PMID:8612130 "Purified cathepsin S, but not cathepsin B, H, or D, specifically digested li from alpha beta li trimers, generating alpha beta-CLIP complexes capable of binding exogenously added peptide in vitro."]
together with the loss-of-function side,
[source: PMID:8612130 "Specific inhibition of cathepsin S in B lymphoblastoid cells prevented complete proteolysis of li, resulting in accumulation of a class II-associated 13 kDa li fragment in vivo."],
and the authors' conclusion
[source: PMID:8612130 "Thus, cathepsin S is essential in B cells for effective li proteolysis necessary to render class II molecules competent for binding peptides."].
Reinforced twenty years later in primary dendritic cells:
[source: PMID:30612035 "Elevated ROS resulted in reduced activity of cathepsin S and B, but not X, causing a proteolytic defect of MHC class II chaperone invariant chain Ii processing."].

**Participation test.** Cathepsin S *performs* the step: it hydrolyses the invariant
chain (CD74) down to CLIP. It is the catalyst, not the substrate and not merely a
necessary component, so `GO:0019886` is participation in the strict sense CLAUDE.md
requires — unlike a cargo or a substrate (the angiotensinogen case). Reactome models the
same chemistry as two consecutive events,
[source: Reactome:R-HSA-2130504 "Cysteine proteases like cathepsin S (CatS) are capable of degrading lip22 to lip10 (Bania et al. 2003)"]
and [source: Reactome:R-HSA-2130349 "Cat S appears to be the major enzyme involved as demonstrated by the use of specific inhibitors and of knockout experiments (Stumptner-Cuvelette et al. 2002)."],
with the cell-type split spelled out as
[source: Reactome:R-HSA-2130349 "Cathepsin (Cat) S digests Ii in B cells and dendritic cells"].

**Where the cluster resolves.** `GO:0019886` (exogenous peptide antigen via MHC class II)
`is_a` `GO:0048002` (peptide antigen) `is_a` `GO:0019882` (antigen processing and
presentation) — verified in the GO snapshot, not assumed. `GO:0019886` is therefore the
informative member and carries both an IDA (PMID:30612035) and a Reactome TAS. `GO:0019882`
names a definite pathway and is accepted under the 2026-11-14 ruling; `GO:0048002`
is `MODIFY` to `GO:0019886`, because its own reference, PMID:8612130, already shows the class II
step (the abstract settles class II; the exogenous route is from the invariant-chain step and
PMID:30612035). That paper is the strongest evidence in
the file and is cited under `GO:0019886` and `GO:0004197` as well.

`GO:0002577` *regulation of* antigen processing and presentation is a different matter.
Its reference, PMID:22365146, is about **cystatin F regulating cathepsin S**, not the
reverse: [source: PMID:22365146 "We showed that the full-length monomeric cystatin F was a 12-fold stronger inhibitor of cathepsin S than the N-terminally processed cystatin F, whereas no significant difference in inhibition was observed for cathepsins L, H and X."].
The regulator in that experiment is CST7; cathepsin S is the regulated enzyme, and what
cathepsin S itself does is *execute* the step —
[source: PMID:22365146 "Therefore, the role of cystatin F in regulating the main cathepsin S function in DCs, i.e. the processing of Ii, may depend on the form of the monomer present in endosomal/lysosomal vesicles."].
An enzyme that catalyses a step of X is `involved_in` X, not `regulates` X, so I MODIFY
the row to `GO:0019886` and file a **PROBABLE** `WRONG_TERM` query against ARUK-UCL
(`requested_change: CHECK`) — probable rather than confirmed because the full text is not
cached and could contain a genuine regulatory assay.

## 3. THE HEADLINE ISSUE: `GO:0004252` serine-type endopeptidase activity

One row asserts **serine-type** endopeptidase activity, TAS from
`Reactome:R-HSA-1566981` "Fibronectin degradation by MMP1, 3, 7, 12, 13, 19, CTSS".

I verified the catalytic-class relationship rather than assuming it:

- **Definitions.** `GO:0004252` = "Catalysis of the hydrolysis of internal, alpha-peptide
  bonds in a polypeptide chain by a catalytic mechanism that involves a catalytic triad
  consisting of a **serine nucleophile**…"; `GO:0004197` = "…by a mechanism in which the
  **sulfhydryl group of a cysteine residue** at the active center acts as a nucleophile."
  The two name mutually exclusive nucleophiles for the same bond.
- **Ancestry.** `GO:0004252` sits under `GO:0008236` serine-type peptidase activity and
  `GO:0017171` serine hydrolase activity; `GO:0004197` sits under `GO:0008234`
  cysteine-type peptidase activity. Their lowest common ancestor is `GO:0004175`
  endopeptidase activity (under `GO:0008233` peptidase activity). Neither is a descendant
  of the other — they are **disjoint siblings by definition**, though I should record
  that GO asserts **no explicit `owl:disjointWith` axiom** between them in the snapshot
  (`owl_disjoint_class_statement` is empty for all five terms), so the exclusion is
  mechanistic rather than logically enforced. A protein with two unrelated catalytic
  domains could in principle hold both; cathepsin S is a single 331-residue papain domain
  with one triad, so that escape does not apply.
- **EC.** `GO:0004197` is cross-referenced to `EC:3.4.22.-` **and specifically to
  `EC:3.4.22.27`**; `GO:0004252` is cross-referenced to `EC:3.4.21.-` and to ~40
  `EC:3.4.21.x` classes and to none in 3.4.22. UniProt records the reaction under
  `CC CATALYTIC ACTIVITY` with `EC=3.4.22.27` (quoted from the reaction line, not the
  `DE` EC line). So keeping the row would also put the review in conflict with the
  `ec_class_consistency` check.
- **Mechanism of the error, visible in the ontology itself.** `GO:0004252` carries
  `Reactome:R-HSA-1566981` among its dbxrefs — the very event this row cites. So the
  defect is Reactome's **catalyst activity on that event**, exported onto every physical
  entity in the catalyst set. The set is six MMPs plus CTSS: the MMPs are
  metalloendopeptidases and CTSS is a cysteine endopeptidase, so the serine-type term is
  wrong for **every** member, which is what makes an event-level fix the right ask.
  The symmetric check confirms the reading: the four Reactome events behind the gene's
  `GO:0004197` TAS rows (R-HSA-1678981, R-HSA-2130349, R-HSA-2130504,
  R-HSA-2130706) are all cross-referenced from `GO:0004197`, i.e. Reactome gets the class
  right everywhere else on this gene.
- **The event record does not itself claim serine chemistry.** It says only
  [source: Reactome:R-HSA-1566981 "Cathepsin S is able to degrade fibronectin (Taleb et al. 2006)."]

Verdict: **REMOVE**, with a `WRONG_TERM` source defect against **REACTOME**,
`corrected_value: GO:0004197`, `confidence: CONFIRMED`. Confirmed is licensed because
everything that settles it sits in the records themselves — the two terms' own
definitions and graph positions, the EC cross-references on both terms, UniProt's
`FT ACT_SITE` triad and `CC SIMILARITY`, and the event's own summary. Nothing turns on
unread full text. Not stronger than CONFIRMED because that is the top of the scale; what
I did *not* see is Reactome's internal catalystActivity record, so the identification of
*which* event attribute to change is inferred from the ontology's dbxref and stated as
such. This is structurally the same defect confirmed on ERAP1/ERAP2, where Reactome
emitted `GO:0004175` endopeptidase onto two aminopeptidases.

`GO:0004252` is an ancestor of nothing this review keeps, so the REMOVE raises no
action-consistency conflict.

## 4. `GO:0005773` vacuole (IBA) — the TOO_GENERAL paradigm

Verified in the snapshot: `GO:0005764` lysosome `is_a` `GO:0000323` lytic vacuole `is_a`
`GO:0005773` vacuole. So asserting lysosome entails vacuole.

CTSS carries lysosome on three rows, two of them direct:
[source: PMID:1377692 "In the expressing baby hamster kidney cells, human cathepsin S is transported to the lysosomes via the mannose 6-phosphate receptor pathway as shown by density gradient centrifugation, immunofluorescence, and detection of the 37-kDa cathepsin S precursor in the medium in the presence of NH4Cl."],
and UniProt's curated `CC SUBCELLULAR LOCATION` gives Lysosome with `ECO:0000269|PubMed:1377692`.
Its catalytic work demonstrably happens there (Ii → CLIP in the late endocytic/lysosomal
MIIC: [source: Reactome:R-HSA-2130706 "Antigen processing and loading on to MHC class II molecules occurs in late endocytic/lysosomal vesicles"]),
so `is_active_in` the lysosome is warranted and not merely `located_in`.

The vacuole row is an IBA, so by construction it stops at the general term and is **never
MODIFY**; the claim is true, so it is **never REMOVE**. It is `TOO_GENERAL`. The seed set
is informative about *why* the node stops there: nine of the 36 seeds are Arabidopsis
`AGI_LocusCode:` entries and two are *Dictyostelium*/*Entamoeba*, i.e. the node is
generalising over the **plant and fungal/amoebal vacuole** as well as the animal
lysosome, and `GO:0005773` is the only term that covers all of them.

Nothing in the tree argues against the row and I do not overrule it, but for the record
the sentences that would stand against an overruling are
[source: file:human/CTSS/CTSS-phylo.yaml "CTSS is itself a seed: its own experimental annotation is among the evidence for the node."]
and [source: file:human/CTSS/CTSS-phylo.yaml "They all sit in one branch below the node: their common ancestor is PTN000274837, a duplication node after Archaea-Eukaryota before Eukaryota, covering 2807 leaves, 2 steps below the PAINT node; CTSS is inside that clade."].
All four IBA rows (`GO:0004197`, `GO:0005576`, `GO:0005773`, `GO:0030163`) hang off the
same PAINT node PTN000274640 at LUCA, all are self-seeded, all have CTSS inside the seed
clade, and `paint_losses_on_path: []` for every one.

**Root-organelle policy for `GO:0005764` lysosome**: informative, never `TOO_GENERAL`,
never MODIFYed to a sub-compartment. The `GO:0043202` lysosomal lumen and `GO:0036021`
endolysosome lumen rows sit **beside** it, not instead of it, and all three are kept.

## 5. The itch / cation-channel cluster — asking who performs the step

`GO:2001259` positive regulation of cation channel activity and `GO:0010447` response to
acidic pH are both IDA from PMID:22864553 (full text cached). The paper is **not** about
PAR2: it is cathepsin S acting directly on ENaC.

- [source: PMID:22864553 "We demonstrated that Cat-S activates amiloride-sensitive whole-cell currents in ENaC-expressing oocytes."]
- [source: PMID:22864553 "ENaC stimulation by Cat-S was associated with the appearance of a γENaC cleavage fragment at the plasma membrane indicating proteolytic channel activation."]
- [source: PMID:22864553 "Mutating two valine residues (V182 and V193) in the critical region of γENaC prevented proteolytic activation of ENaC by Cat-S."]
- [source: PMID:22864553 "Cat-S also stimulated ENaC in differentiated renal epithelial cells."]

So the entity performing the step **is** cathepsin S: it cleaves the γ subunit of the
channel itself, the fragment is seen at the plasma membrane, and mutating the two target
valines abolishes the effect. That is not an indirect downstream consequence — it is the
activating chemistry. `GO:2001259` therefore passes the participation test. I keep it as
**non-core**, because the authors themselves frame it as pathophysiological
([source: PMID:22864553 "These findings demonstrate that the cysteine protease Cat-S can activate ENaC which may be relevant under pathophysiological conditions."])
and the assay is purified enzyme on a heterologously expressed channel.

`GO:0010447` response to acidic pH is a different judgement. The observation behind it is
[source: PMID:22864553 "The stimulatory effect of Cat-S was preserved at pH 5."] — an enzyme
*property* (activity retained at acidic pH), not a process in which the cell or organism
changes state in response to a pH stimulus, which is what the term's definition asserts.
Real observation, wrong frame: `MARK_AS_OVER_ANNOTATED`.

`GO:0160025` sensory perception of itch is an Ensembl projection (`GO_REF:0000107`) from
mouse Ctss (`UniProtKB:O70370`, CATS_MOUSE, the true one-to-one ortholog by the PANTHER
tree). UniProt records the mechanism as
[source: file:human/CTSS/CTSS-uniprot.txt "Elicits itch by mediating cleavage and activation of MRGPRX1 (By similarity)."]
— receptor cleavage, again chemistry cathepsin S performs itself, so participation holds
in the same way. But the evidence reaches human only by similarity and the role is an
organism-level sensory process far from the gene's core: `KEEP_AS_NON_CORE`. Note that
`GO_REF:0000107` (Ensembl ortholog projection) is a different kind of thing from
`GO_REF:0000117`/`GO_REF:0000120` ARBA predictions and is judged on the claim, not
dismissed as unvetted.

## 6. The matrix cluster — real secreted biology, peripheral to antigen presentation

`GO:0005518` collagen binding, `GO:0043236` laminin binding, `GO:0001968` fibronectin
binding, `GO:0043394` proteoglycan binding, `GO:0030574` collagen catabolic process,
`GO:0022617` ECM disassembly, `GO:0034769` basement membrane disassembly, `GO:0031012`
extracellular matrix and `GO:0005576` extracellular region. Most of the experimental rows
rest on one paper, PMID:22952693 (full text cached), which establishes the substrate set
in one sentence:
[source: PMID:22952693 "catS degraded efficiently, in a dose-dependent manner soluble preparations of major BM constituents: laminin-211/221, type IV collagen, perlecan, fibronectin and the BM matrix extract"]
with the context
[source: PMID:22952693 "Cathepsin S (catS), which is expressed in normal human keratinocytes and localized close to the dermal-epidermal junction (DEJ) degrades some of major basement membrane (BM) constituents."]
and the authors' own hedge
[source: PMID:22952693 "All these results support that catS may participate with other proteases in the hydrolysis of major components of BM."].

Grading: all of this is **non-core**. The four "binding" rows are enzyme–substrate
recognition read off degradation and surface-plasmon assays, which is a legitimate basis
for a binding term but says nothing about antigen presentation; the three disassembly /
catabolic process rows are shared with a dozen MMPs and cathepsin K; the two location
rows put a secreted protease where secreted proteases are. `KEEP_AS_NON_CORE` throughout.

Two specific points:

- `GO:0034769` basement membrane disassembly `is_a` `GO:0022617` extracellular matrix
  disassembly (verified). I nevertheless keep **both** as non-core rather than marking the
  parent `TOO_GENERAL`, because the substrate set is wider than basement membrane:
  fibronectin is ECM but not a basement-membrane constituent, so the parent term is not
  redundant here. (`GO:0030574` collagen catabolic process is *not* under `GO:0030163`
  protein catabolic process — it hangs off `GO:0032963` collagen metabolic process — so
  there is no entailment to exploit there either.)
- The `GO:0043394` IPI row names `UniProtKB:Q05793`, which is **PGBM_MOUSE** (mouse
  perlecan, Hspg2) on a human gene's row. The paper used commercial perlecan preparations
  and cross-species reagents are normal, so this is noted in `reason` and **not** filed as
  a defect.

## 7. `GO:0005515` protein binding ×2 (cystatin-F)

Both IPI rows name `UniProtKB:O76096` = CYTF_HUMAN, **cystatin-F (CST7)**, an endogenous
inhibitor of cathepsin S. The pair is informative biology:
[source: PMID:15752368 "Cystatin F tightly inhibited cathepsins F, K and V with Ki values ranging from 0.17 nM to 0.35 nM, whereas cathepsins S and H were inhibited with 100-fold lower affinities (Ki approximately 30 nM)."]
and [source: PMID:22365146 "In immature DCs cystatin F colocalizes with cathepsin S."].

I checked whether GO has a term for the enzyme side of an enzyme–inhibitor pair. It does
**not**: the snapshot has `GO:0004866` endopeptidase inhibitor activity, `GO:0004869`
cysteine-type endopeptidase inhibitor activity, `GO:0030414` peptidase inhibitor activity
and so on — all of which describe the *inhibitor's* activity, i.e. terms for CST7, not
for CTSS — and the only `*inhibitor binding*` terms in the whole ontology are
`GO:0051021` and `GO:0051022` (GDP-dissociation inhibitor binding). There is no
"endopeptidase inhibitor binding", and I did not invent an id.

So the protein-binding policy applies in its default form: `REMOVE` as uninformative,
explicitly **not** because the interaction is false, and **not**
`MARK_AS_OVER_ANNOTATED`, which the policy forbids for `GO:0005515`. The question of
whether GO should mint a reciprocal term is recorded under `suggested_questions` rather
than asserted as a `proposed_new_terms` entry, because the absence looks like a
deliberate GO convention (the relation is modelled on the inhibitor), not an oversight.

## 8. TLR processing

`GO:0002224` toll-like receptor signaling pathway, TAS from `Reactome:R-HSA-168898`.
I checked the cache: `reactome/R-HSA-168898.md` **is** present, but its summary is the
top-level pathway blurb and does **not** name cathepsin S — it only says
[source: Reactome:R-HSA-168898 "This pathway is organized as trafficking and processing of TLR, various TLR cascades (TLR10,TLR3,TLR5,TLR7/8,TLR9,TLR4,TLR2) and their regulation."].
The cathepsin S step lives in the sub-events, both of which are also cached:
[source: Reactome:R-HSA-1678981 "TLR9 traffics to an endosomal vesicle where it is processed by cathepsin S at neural pH to generate an N-terminal product (TLR9 N-ter, aa 1-723)."]
and [source: Reactome:R-HSA-1678920 "Cathepsins (CTS) B, K, L, and S, and asparagine endopeptidase (AEP, also known as legumain) have been implicated in endolysosomal TLR processing"].
Cathepsin S performs the ectodomain cleavage, so participation holds; the role is
peripheral to the gene's core and Reactome's own text flags the field as contested
("several groups have reported somewhat controversial results"). `KEEP_AS_NON_CORE`, with
the two sub-events cited as additional references so the quote carries the mechanism.

All twelve `Reactome:` ids cited anywhere in this review were confirmed present under
`reactome/` before being cited.

## 9. Weak-evidence and mis-citation leads

- **`GO:0097067` cellular response to thyroid hormone stimulus (IEP, PMID:21217776).**
  The cited paper is about **cathepsin H**, from the title down:
  [source: PMID:21217776 "Previous microarray analysis revealed that cathepsin H (CTSH) is upregulated by T(3) in HepG2-TR cells."]
  and [source: PMID:21217776 "We verified that mRNA and protein expression of CTSH are induced by T(3) in HepG2-TR cells and in thyroidectomized rats following administration of T(3)."].
  CTSH/CTSS is a one-letter symbol slip of exactly the kind that produces this. But
  CLAUDE.md is explicit that "the title or abstract foregrounds a paralog" is the
  *weak* case: the full text is not cached and could contain a panel in which CTSS is
  also induced. So: action `UNDECIDED`, a **PROBABLE** `WRONG_GENE_PRODUCT` defect with
  `requested_change: CHECK` naming CTSH as a candidate (named as a candidate, not read),
  and a `full_text_request`. No REMOVE.
- **PMID:15196205** carries three rows on CTSS (`GO:0002250` IEP, `GO:0005764` IDA,
  `GO:0019882` TAS) while its title and abstract are about the **p41 Ii isoform and
  cathepsins L and H**; cathepsin S is not named in the cached abstract. Same rule: a
  lead, not a finding. The lysosome and antigen-presentation claims are independently and
  strongly true for CTSS, so I keep those rows on the biology and record the citation
  query in the reference's `reference_review` (`UNVERIFIED`) rather than filing a defect
  on three rows from an abstract.
- **PMID:12788072** (lactoferrin/β-casein as cysteine-protease inhibitors, CAFA-assigned)
  names cathepsin L and papain in its abstract, not cathepsin S. `GO:0004197` for CTSS is
  overdetermined by eight other rows, so the row is kept on the claim and the citation
  weakness noted.
- **ARBA rows** (`GO_REF:0000117` on `GO:0001968`, `GO:0022617`, `GO:0030574`,
  `GO:0043394`, `GO:0036021`; `GO_REF:0000120` on `GO:0004197` and `GO:0005764`) are
  unvetted predictions. I never quote ARBA text to support an ARBA row — that is
  circular. Each is judged on independent evidence (the PMID:22952693 substrate sentence,
  the Reactome events, UniProt's curated `CC SUBCELLULAR LOCATION`).
- **`GO:0016020` membrane** (Ensembl projection from mouse Ctss). Cathepsin S has a
  cleaved signal peptide and **no** `FT TRANSMEM` feature, and UniProt records
  [source: file:human/CTSS/CTSS-uniprot.txt "SUBUNIT: Monomer."]. The only membrane observation on
  the gene is for an engineered aglycosyl proenzyme
  ([source: PMID:9524075 "Subcellular fractionation showed non-glycosylated procathepsin S in the membrane fraction."]),
  which is a zymogen result and so excluded by §1. Membrane association of a soluble
  lysosomal hydrolase in a fraction is not a membrane location: `MARK_AS_OVER_ANNOTATED`
  (not REMOVE — the association is not fictitious, and no more specific membrane term is
  asserted anywhere in this review, so `TOO_GENERAL` does not apply either).
- **Proteomics rows I could not verify at the protein level.** `GO:0031012` (HDA,
  PMID:25037231 and PMID:28344315), `GO:0005576` (HDA PMID:16502470, NAS PMID:14718574):
  the protein inventories are in supplementary tables that the cache does not hold
  (searching the cached text of PMID:25037231 for "cathepsin" and "CTSS" returns
  nothing). The *location* claims are independently sound for a secreted protease, so the
  rows are kept as non-core, the method sentences are quoted, and `full_text_request`
  entries ask someone with the tables to confirm the identification.
- **`GO:1904724` tertiary granule lumen and `GO:1904813` ficolin-1-rich granule lumen**
  (Reactome TAS, neutrophil degranulation). Both cached entries are present but neither
  names cathepsin S; the localisation derives from neutrophil granule proteomics I cannot
  reach. Consistent with a myeloid secreted protease —
  [source: Reactome:R-HSA-6798745 "Tertiary granules are primarily a reservoir of extracellular matrix degrading enzymes and membrane receptors that are needed for neutrophil extravasation and diapedesis (Faurschou & Borregaard 2003)."]
  — so `KEEP_AS_NON_CORE` with the limitation stated, not a defect (CLAUDE.md: a Reactome
  summary not naming the gene is a `CHECK` query at most, and the participant list is
  what carries membership).

## 10. Specificity calls on the peptidase terms

Ancestry verified: `GO:0004197` ⊂ `GO:0008234` ⊂ `GO:0008233`.

- `GO:0008233` **peptidase activity** (2 rows) — imprecise on its own ("which
  peptidase?") and entailed by the accepted `GO:0004197`: `TOO_GENERAL`.
- `GO:0008234` **cysteine-type peptidase activity** (3 rows) — *not* `TOO_GENERAL`. Per
  the 2026-11-14 maintainer ruling, a respectably specific term is not too general, and
  this one names the catalytic class, which is precisely the fact the `GO:0004252` defect
  turns on. Nor is it MODIFY: the rows' own evidence (cystatin-F inhibition constants,
  InterPro C1A signatures) establishes the class, and the deeper endo/exo distinction is
  already asserted on its own IDA rows. `ACCEPT`.
- `GO:0006508` **proteolysis** (4 rows) — entailed by `GO:0016485` protein processing
  (verified `is_a`), which is accepted on its own IDA: `TOO_GENERAL`.
- `GO:0030163` **protein catabolic process** (3 rows) — kept (`ACCEPT`). Nothing more
  specific in this review entails it: neither `GO:0030574` nor `GO:0016485` is a
  descendant of it. It is the PAINT family-level call for a lysosomal cathepsin and says
  something real about bulk lysosomal protein turnover.
- `GO:0006955` **immune response** (TAS) — entailed by `GO:0002250` adaptive immune
  response, which is kept as non-core: `TOO_GENERAL`. Worth noting that the author
  statement behind the TAS is itself a hedge
  ([source: PMID:8157683 "The high level of expression in the spleen and in phagocytes suggests that cathepsin S may have a specific function in immunity, perhaps related to antigen processing."]),
  which the `TOO_GENERAL` verdict already neutralises, so no defect is filed.

## 11. What I did not do

- No `NEW` rows. The obvious candidate, something like "MHC class II invariant chain
  processing", is already covered by `GO:0019886` plus `GO:0016485`, and a `NEW` row that
  is an ancestor or descendant of a term the gene already carries is redundancy rather
  than coverage. The elastinolytic activity of PMID:1373132 would be a candidate for
  `GO:0004175`-branch elastase terms, but the result is on recombinant enzyme against
  purified bovine elastin and I have no in vivo elastin substrate evidence, so I left it
  out rather than guess.
- No `proposed_new_terms`. The one ontology gap I found (no term for the enzyme side of
  an enzyme–inhibitor pair) looks like a deliberate GO modelling convention, so it is a
  `suggested_questions` entry.
- No comparator queries were run for a `NEW` proposal, because no `NEW` row is proposed;
  the one place a comparator argument appears (the `GO:0005515` discussion) is an
  ontology-content check run against the local snapshot, where the positive controls
  (`GO:0051021`/`GO:0051022` returned by the same query) confirm the query can return a
  hit, so the negative is trustworthy.

## 12. Final action histogram (77 rows)

| Action | Rows |
|---|---|
| ACCEPT | 32 |
| KEEP_AS_NON_CORE | 29 |
| TOO_GENERAL | 8 |
| REMOVE | 3 |
| MARK_AS_OVER_ANNOTATED | 2 |
| MODIFY | 2 |
| UNDECIDED | 1 |

ACCEPT: `GO:0004197` ×10, `GO:0008234` ×3, `GO:0005764` ×3, `GO:0036021` ×3,
`GO:0043202` ×3, `GO:0030163` ×3, `GO:0045335` ×2, `GO:0019886` ×2, `GO:0005770`,
`GO:0016485`, `GO:0019882`.
KEEP_AS_NON_CORE: `GO:0005576` ×9, `GO:0001968` ×2, `GO:0043394` ×2, `GO:0031012` ×2,
`GO:0022617` ×2, `GO:0030574` ×2, `GO:0034769` ×2, `GO:0005518`, `GO:0043236`,
`GO:1904724`, `GO:1904813`, `GO:0002224`, `GO:0002250`, `GO:0160025`, `GO:2001259`.
TOO_GENERAL: `GO:0006508` ×4, `GO:0008233` ×2, `GO:0005773`, `GO:0006955`.
REMOVE: `GO:0004252` (wrong catalytic class) and `GO:0005515` ×2 (protein-binding policy).
MARK_AS_OVER_ANNOTATED: `GO:0016020`, `GO:0010447`.
MODIFY: `GO:0002577` → `GO:0019886`, `GO:0048002` → `GO:0019886`.
UNDECIDED: `GO:0097067`.

Three `source_defects`: REACTOME / `WRONG_TERM` / CONFIRMED / REPOINT
(`GO:0004252` → `GO:0004197`); ARUK_UCL / `WRONG_TERM` / PROBABLE / CHECK
(`GO:0002577` → `GO:0019886`); UNIPROT / `WRONG_GENE_PRODUCT` / PROBABLE / CHECK
(`UniProtKB:P25774` → candidate `UniProtKB:P09668` on the PMID:21217776 row).

No `NEW` rows and no `proposed_new_terms`; three `suggested_questions` and four
`suggested_experiments`. `just validate human CTSS` passes with no blocking error (only
the `UV_NATIVE_TLS` subprocess noise), and `just backfill-record-sections
genes/human/CTSS` added 45 `record_section` values with none mismatched.
