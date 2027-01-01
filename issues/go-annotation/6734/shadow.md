# Shadow work log — go-annotation 6734

**Kind:** GENE_ANNOTATION. **Blinding:** BLIND (the thread held no comments at the
snapshot, only labelling and assignment events). **Snapshot:** 2026-12-16T04:45:31Z.
**Worker:** claude-opus-5.

## 2026-12-16 — what I read, and in what order

Opening post only, via `show-shadow-issue 6734 --as-of 2026-12-16T04:45:31Z`. The thread
carried three timeline events and no comments, so nothing of the curators' reasoning was
visible beyond the request itself. I deliberately did **not** open the thread of the
earlier, similar issue the post refers to, nor the shadow folder of any other issue, so
that the reasoning here is my own.

The request: move five gene products — TSKU and HAPLN1-4, human and mouse accessions
given — from `GO:0140150` gel phase of interstitial matrix to `GO:0140149` non-collagenous
component of interstitial matrix, on the grounds that no experimental evidence supports
glycosaminoglycan chains on them, and that all five are excluded from a proteoglycan
reference list.

Before changing anything I recorded the repository's existing conclusions on these two
terms as `prior_work` (ASPN, ACAN, ABI3BP — see `issue.yaml`). I read the ASPN conclusion
before forming my own, so `saw_prior_work` is true. ASPN had already been marked
over-annotated on `GO:0140150` for exactly the reason at issue here, which means this
corpus had independently reached the general principle before the issue was filed.

Sources consulted, all cached or fetched live and cited in the gene reviews:

- the five UniProt flat files, plus ACAN and DCN as positive controls for how UniProt
  records a glycosaminoglycan attachment site;
- `PMID:25701227` (Iozzo & Schaefer proteoglycan nomenclature, full text cached);
- `PMID:12663660` (Spicer et al., the HAPLN family paper, abstract only);
- `Reactome:R-HSA-2318623` (Aggrecan binds Hyaluronan and HAPLN1);
- `PMID:30232710`, `PMID:16502470`, `PMID:32296183` and four ECM-proteomics papers;
- term definitions and ancestry for `GO:0140149`, `GO:0140150`, `GO:0005614`,
  `GO:0072534`, `GO:0033268` from OLS and QuickGO on 2026-12-16;
- `ARBA00096892` fetched from `https://rest.uniprot.org/arba/ARBA00096892` on 2026-12-16.

## The biochemical premise: confirmed for all five

All five proteins fail the proteoglycan test, and the evidence is of the kind where
absence is informative rather than merely uncurated.

- **UniProt records no glycosaminoglycan attachment site on any of them.** TSKU has two
  predicted N-glycosylation sites and HAPLN1 two; HAPLN4 has one; HAPLN2 and HAPLN3 have
  no carbohydrate features at all. None carries an `O-linked (Xyl...)` serine, which is
  how UniProt records glycosaminoglycan attachment.
- **The absence is informative** because UniProt does record these sites where they
  exist, with experimental evidence: aggrecan has seven chondroitin-sulfate serines
  (`ECO:0000269|PubMed:36213313`) and decorin the glycosaminoglycan serine of a canonical
  class-I SLRP.
- **For TSKU, the annotation's own cited source says so.** The `GO:0140150` row on Q8WUA8
  is a TAS citing `PMID:25701227`. That review places tsukushi in Class IV, one of the two
  non-canonical SLRP classes, and states plainly that "Although eight non-canonical
  members do not carry glycosaminoglycan side chains, they have been included because they
  share close structural homology and several functional properties with the full-time
  proteoglycans." The paper cited in support of the proteoglycan claim is the paper that
  denies it.
- **For the HAPLNs, Reactome says so.** The reaction that models the cartilage aggregate
  attributes the glycosaminoglycan chains to aggrecan and calls the link protein "the
  small glycoprotein HAPLN1".
- **The names are traps.** PANTHER calls the HAPLN family "AGGRECAN/VERSICAN
  PROTEOGLYCAN", each HAPLN gene sits immediately beside a hyalectan gene, and TSKU's
  FunFam is named "Tsukushi, small leucine rich proteoglycan". Homology, synteny and an
  eponym are not glycanation.

So the upstream diagnosis is right. All five are non-collagenous glycoproteins that act
on proteoglycans without being proteoglycans, and none belongs in a compartment the
ontology defines as composed of proteoglycans.

## Where this review diverges: the destination is wrong for three of the five

`GO:0140149` is not simply "the glycoprotein version" of the same compartment. Its text
is "The non-collagenous component of interstitial extracellular matrices, including
glycoprotein like fibronectin and elastin", and `GO:0005614` interstitial matrix is "A
type of extracellular matrix found in interstitial connective tissue, characterized by the
presence of fibronectins, proteoglycans, and types I, III, V, VI, VII and XII collagens".
Moving a row there therefore asserts two things: the compositional class (glycoprotein,
which is right for all five) **and** residence in interstitial connective-tissue matrix.
The second half does not hold for three of the five.

- **HAPLN2 and HAPLN4 are brain-only.** The family paper reports that "Two of the four
  link protein genes (HAPLN2 and HAPLN4) were restricted in expression to the
  brain/central nervous system", and UniProt has HAPLN2 "Expressed only in adult brain"
  and HAPLN4 "Expressed predominantly in brain". The matrices they build are the nodal
  matrix of white matter (HAPLN2, with versican V2) and the perineuronal net (HAPLN4,
  with brevican). In GO those compartments — `GO:0033268` node of Ranvier and `GO:0072534`
  perineuronal net — sit under `GO:0031012` extracellular matrix but **not** under
  `GO:0005614` interstitial matrix (QuickGO ancestors, 2026-12-16). Both compartments are
  already annotated on these two records. Moving their rows to `GO:0140149` would replace
  one unsupported interstitial-matrix claim with another; removing them loses nothing.
- **TSKU is not a structural matrix component at all.** Its characterised behaviour is
  diffusible ligand and receptor sequestration — BMP4/chordin, nodal/TGF-beta1, Delta,
  FGF8, FZD4, netrin, CCN2 — and the one study on the human protein calls tsukushi and
  CCN2 "extracellular signaling modulators". There is no matrix-proteomics or
  immunostaining evidence placing it in matrix; its only location evidence is "Secreted",
  which `GO:0005576` already carries with its own ISS and IEA rows. `GO:0140149`, whose
  examples are fibronectin and elastin, is not established for it.
- **HAPLN1 and HAPLN3 are the two where `GO:0140149` fits.** HAPLN1 is recovered by
  ECM-enriched proteomics from human aorta, varicose vein wall, endothelial-cell matrix
  and stem-cell-derived matrices — interstitial, non-basement-membrane compartments — so
  both halves of the claim hold. HAPLN3 is the widely expressed, non-neural member, so the
  branch is right, though the matrix half rests on family membership, a by-similarity
  UniProt location and the expression pattern rather than on direct evidence: the only
  human datum is its recovery from the aqueous phase of colostrum, which shows secretion,
  not retention. That caveat is stated on the row.

One caveat in the other direction, recorded in the HAPLN1 review rather than suppressed:
read as a pure location, HAPLN1 *is* inside the hydrogel it stabilises — it is a
constituent of the aggrecan-hyaluronan aggregate whose charge density holds the water. The
move is right because this term pair is used to partition the matrix by what a molecule
is rather than by where it sits, which is a convention the definitions do not state. That
is raised as a suggested question on both HAPLN1 and HAPLN4 rather than as an objection.

## The systemic half the request does not cover

All ten accessions carry a second `GO:0140150` row from an electronic pipeline whose ARBA
contributor is `ARBA00096892`. I fetched the rule on 2026-12-16: **18 condition sets, one
annotation (`GO:0140150`), and not one set tests for a glycosaminoglycan attachment
site.** Every set is a conjunction of fold or family signatures with a taxon. The five
human proteins match as follows, checked against the `DR FunFam` and `DR InterPro` lines
of their own records:

| Protein | Condition set(s) satisfied |
|---|---|
| TSKU Q8WUA8 | 16: `3.80.10.10:FF:000308` AND `3.80.10.10:FF:000609` AND Eutheria |
| HAPLN1 P10915 | 2: `IPR007110` AND `IPR016186` AND Primates (mouse Q9QUP5 matches set 1) |
| HAPLN2 Q9GZV7 | 18: `2.60.40.10:FF:000846`, with no taxon condition at all; and set 2 |
| HAPLN3 Q96S86 | 17: `2.60.40.10:FF:000845` AND Euarchontoglires; and set 2 |
| HAPLN4 Q86UW8 | 10: `2.60.40.10:FF:000536` AND `3.10.100.10:FF:000001` AND Vertebrata; and set 2 |

Set 2 is the instructive one: an Ig-like domain plus a C-type lectin-like/link superfamily
fold in a primate. That conjunction cannot distinguish a glycanated hyalectan from a link
protein, because the link protein is a partial duplication of the hyalectan's N-terminus —
which is precisely what the family paper reports. So the rule is structurally incapable of
making the distinction the issue is asking for. **Correcting the curated rows without
restricting or retiring this rule leaves the IEA rows re-asserting the same claim at the
next release.** This is recorded as a `RESTRICT_MAPPING` proposed action against the rule,
not as a request to the curators who filed the issue.

## What was done

Five full human gene reviews (all 134 GOA rows), each validating clean, plus a notes file
per gene recording the provenance above. Beyond the gel-phase rows the reviews settle the
rest of each record: the `IPR000538`-to-`cell adhesion` mapping is marked over-annotated on
all four HAPLNs (the link module's adhesive role belongs to membrane proteins such as
CD44, not to secreted crosslinkers); HAPLN2's 43 bare protein-binding rows from one
interactome screen are removed under the protein-binding policy, with the note that its
partner list — keratins, keratin-associated proteins, PNMA proteins, zinc-finger
transcription factors — is compartmentally impossible for a signal-peptide-bearing
secreted protein; TSKU's `GO:0097009` energy homeostasis row is left `UNDECIDED` because
UniProt records two mouse studies that contradict each other; and a `NEW` row for
`GO:0005109` frizzled binding is proposed on TSKU, which already carries the Wnt-pathway
process term but not the molecular function behind it. A comparator check on that last
one (QuickGO, 2026-12-16, 143 human annotations to `GO:0005109`) confirms the convention:
the secreted FZD4 ligand norrin carries it by IPI, as do BAMBI, RNF43 and ZNRF3.

## What remains

- **The five mouse orthologs** (Q8CBR6, Q9QUP5, Q9ESM3, Q80WM5, Q80WM4) are not reviewed.
  They carry the same rows from the same ARBA rule and the same GO_Central batch, and the
  reasoning above applies unchanged, which is why proposed actions are recorded for them;
  but no mouse gene review has been written.
- **A rule review of `ARBA00096892`** under `rules/arba/`, with the full receipts the
  rule-review protocol requires, would make the `RESTRICT_MAPPING` action actionable.
  The 18 condition sets are recorded above and in each gene's `GO_REF` reference review,
  but the formal review is not written.
- **A curated rule** under `rules/curated/` separating hyalectans from link proteins is
  the obvious long-term fix — the discriminating condition exists (the hyalectans carry
  the glycosaminoglycan attachment region, the link proteins are the N-terminal fragment
  without it) — but it is not drafted here.
- **The other eleven proteins** the ARBA rule annotates to `GO:0140150` are unexamined.
  The rule's 18 sets include eight leucine-rich-repeat FunFam conjunctions, so other
  non-canonical SLRPs are likely to be in the same position as TSKU.
