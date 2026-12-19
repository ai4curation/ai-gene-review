---
title: "Claude Conjectures: gene-function leads for AIGR"
description: Triage of the Claude Conjectures catalog for candidate discoveries that AIGR can review, test or feed back to GO.
maturity: SCOPING
tags: [PIPELINE]
index_group: CROSS_CUTTING
autolink_exclude: [dnaE]
---

# Claude Conjectures: gene-function leads for AIGR

**Bottom line:** Catalog I of [Claude Conjectures](https://conjectures.claude.com/)
("Genome Gazing", published 2026-12-17) holds 270 entries, of which 4 have been
promoted to *findings*. Roughly 40 make claims about **what a gene product does**
and are therefore reviewable with AIGR's existing machinery; a further ~60 claim
that reference **gene models are wrong** (recoded genetic codes, unspliced
inserts, read-through stops), which matters to AIGR as a systematic
over-annotation risk rather than as per-gene work. The rest concern DNA
chemistry, genome rearrangement, and physical measurements that AIGR has no
mechanism for. This page triages the catalog and names the AIGR artifact each
lead would produce. **No curation has been done yet.**

We are doing this because the catalog is the first large external source of
*candidate* gene functions aimed squarely at the gap AIGR already tracks —
orphan enzymes, pseudoenzymes, dark molecular function, propagated annotations
that overstate what is known. Several conjectures are, in AIGR terms, already
written as `knowledge_gaps` plus a proposed resolution.

## What the catalog is, and how far it can be trusted

Per the site's own description, conjectures are "made by Anthropic's molecular
biology team and teams of Claude agents searching public scientific data", and
each "is well supported by evidence and has been refined by our scientists, but
hasn't been peer reviewed or confirmed by experiment. Some will undoubtedly
prove false; others may already be known to scientists." The lifecycle is
**Lead** → **Conjecture** (at least one Anthropic scientist thinks it worth
testing) → **Finding** (direct experimental support; refuting results also
count). Page text and figures are AI-generated and revised by scientists.
Anthropic offers grants per conjecture to groups that take one up.

**Therefore, a conjecture page is not literature.** The same rule that applies
to our own deep-research files applies here: cite the paper or database record a
conjecture points to, never the conjecture page, in any `supported_by`
`supporting_text`. A conjecture may motivate a `suggested_experiments` entry, a
`knowledge_gaps` entry, or a `suggested_questions` entry; it may not by itself
support an `ACCEPT`, a `NEW` row, or a core function. Where a conjecture is
useful as a *record of what a source says*, the right place for it is a
`reference_review` note or the gene's notes file, with the URL and the catalog
id.

A second caution, specific to the `NEW` action: many conjectures are exactly the
shape that our own rules warn about — "every other participant has this term and
my gene does not". The comparator check in the repo-level instructions still
governs, and a conjecture's confidence is not a substitute for it.

## Tier 1 — a gene review (or a small gene set) each

These name a specific protein and a specific activity. None of the human or
*E. coli* genes below is currently in `genes/`.

| # | Conjecture | AIGR artifact |
|---|---|---|
| **32** (finding) | The natural substrate of *E. coli* Ebg may be galactosyl-hydroxylysine (Gal-Hyl) from collagen; YgjK strips the glucose periplasmically, YgjI imports Gal-Hyl, Ebg releases galactose | 4 gene reviews (`ebgA`, `ebgC`, `ygjK`, `ygjI`) + a module for collagen-glycan catabolism + a likely `proposed_new_terms` entry for the Gal-Hyl β-galactosidase activity |
| **292** | Human ERFAD / **FOXRED2** (Q8IWF2), a flavoprotein known for ER-associated degradation, may selectively brominate tryptophan | **Done** — `genes/human/FOXRED2/`, merged 2026-12-19. No halogenase term and no `proposed_new_terms`: the activity is dark rather than merely unnamed, `GO:0004497` is over-annotated, and a motif scan finds no WxWxIP in FOXRED2 while recovering it in RebH and PrnA controls |
| **281** | A common human frameshift allele reduces and shortens long-form **sarcalumenin** (`SRL`) | Gene review + `functional_isoforms`; the reference allele frameshifting the long form is also a candidate `gene_model_issues` entry |
| **322** | **MITD1**, an ESCRT-III-binding cytokinesis protein, may promote motif-specific mRNA excision | Gene review; the catalog itself rests this on a single knockdown, so `UNDECIDED` plus `suggested_experiments` is the honest action |
| **25** | The "noncoding" RNA **LINC03112** may encode a 42-residue peptide unchanged from fish to human, upstream of `DHRSX` | `projects/MICROPROTEINS.md` (currently SCOPING; this locus is not in its gene list) — needs the accession-folder convention |
| **220** | **cXnorep39**, an 89-codon ORF in an X-linked provirus, open in 158/160 primates and translated by human ribosomes | MICROPROTEINS + `projects/TRANSPOSON_DERIVED_ANNOTATIONS.md` |

Conjecture 32 is the strongest single target: an orphan enzyme acquiring a
substrate, with purified-protein evidence (TLC of EbgAC with Gal-Hyl, Anthropic,
December 2026), a three-step pathway that is a natural module, and a repo that
already carries 606 *E. coli* reviews but none of this locus. It also sits at the
intersection of `ORPHAN_CURATED`, `ENZYME_SPECIFICITY`, `GLYCOBIOLOGY` and
`VALIDATING_ECOLI_PREDICTIONS`.

## Tier 2 — family reviews and propagation audits

AIGR's distinctive tooling is `just phylo` / `just phylo-family` plus family
reviews that can say a PAINT node is `TOO_DEEP` or on the `WRONG_NODE`. These
conjectures are node-placement and wrong-branch-term arguments:

- **271** — Cnidarian relatives of ionotropic glutamate receptors may be
  **ligand-gated potassium channels** (most retain the K⁺ selectivity filter;
  47/50 assignable genes map to neurons or mature nematocytes). If so, the
  molecular-function term propagated across this family is in the wrong branch —
  a cation-channel term where a potassium-channel term belongs. A clean test of
  whether our IBA review catches wrong-branch propagation. `NEMVE` is already in
  `genes/`.
- **279** — Animal immunity-related GTPases (IRGs) may descend from a family in
  ≥15 bacterial phyla (≥317 proteins). A direct question about how deep the IBD
  node should sit; pairs with human `IRGM`/`IRGQ` reviews.
- **22** — Most shark olfactory receptors may be GPR139-like rather than
  classical ORs (*being tested by the University of Chicago*) →
  `projects/GPCR.md`, receptor-family assignment.
- **317** — Some bacterial HET domains may cleave NAD⁺ for Thoeris antiphage
  defense, retaining the TIR catalytic glutamate → family review + an NAD⁺
  hydrolase MF.
- **278** — Zorya defense proteins may use ADAR1-like Zα domains to sense viral
  Z-DNA → left-handed-DNA-binding MF on a bacterial family.
- **223** — An oomycete/diatom deaminase may contain a relative of the CRISPR
  sensor CARF, in organisms without CRISPR.
- **208** — Bacterial membrane proteins and **Orai** are reciprocal best
  profile-profile matches → does the channel function transfer, or not?
- **315** — Some bacteria may encode a homolog of **p52**/`GTF2H4`, the TFIIH
  subunit that anchors XPB.
- **103** — Algae, protists, ferns and conifers may have **SMC7 and SMC8** plus a
  kleisin that closes the pair into a ring → new families and a complex;
  `contributes_to_molecular_function` and `projects/PROTEIN_COMPLEX_FUNCTIONS.md`.
- **76 / 137 / 145 / 188** — repeat proteins that recognise peptides, RNA or each
  other through a per-repeat code → family reviews carrying `residue_claims`.

## Tier 3 — gene loss, taxon constraints, and the ortholog conjecture

This is the most AIGR-native cluster, because each conjecture predicts either a
**PAINT loss** that may not be recorded, or a **GO taxon constraint** that may be
wrong. The phylo extract already reports `paint_losses_on_path`, and validation
already warns `kept_under_paint_loss`, so several of these are checkable without
fetching anything new. Links to `projects/ORTHOLOG_CONJECTURE.md`,
`projects/PAINT.md`, `projects/IRD_EVIDENCE.md`,
`projects/HOMOLOGY_PROPAGATION.md`.

Pathway retained where GO says the clade cannot have it:

- **35** — The common ancestor of sponges and cnidarians may have kept the
  **histidine biosynthesis** pathway (all seven genes in some sponges, corals and
  jellyfish). *Being tested by Anthropic.* Animals are assumed to have lost this
  once, at their origin; if the conjecture holds, the taxon constraint on
  histidine biosynthesis in Metazoa needs revisiting — a feedback-to-resources
  item, not just a gene review.
- **36** — Some bdelloid rotifers may make chorismate through a complete
  **shikimate** pathway encoded in their own genomes (reads linked to flanking
  rotifer DNA).

Gene absent where orthology would propagate an annotation:

- **273** — Five mouse inner-ear hair-cell genes humans lack (including the
  kinesin `KIF28`) may have been lost *together*, repeatedly, in porcupines,
  quolls and two bat lineages — a co-lost set rather than five single losses.
- **252** — `PDCD1` (PD-1) disrupted in all 124 genotyped Sunda pangolins and in
  three jerboa species.
- **14** — Jerboas may lack γδ T cells through loss of the receptor genes.
- **38** — Hummingbirds may have lost MHC class I presentation *and* CD8 T cells.
- **229** — Spadefoots and mustache toads may have lost **`BRCA1`** — already
  reviewed in `genes/human/BRCA1/`, so the propagation question is immediately
  checkable.
- **289** — Lanternfishes and three other fish lineages may lack **`LHB`** —
  already reviewed, *and* `genes/human/LHB/LHB-phylo.yaml` exists, so the PAINT
  node and its losses can be read today.
- **235** — Acariform mites may replicate without **`POLE1`** (absent from 96
  genomes).
- **151** — Some Patescibacteria may replicate with a family A polymerase instead
  of DnaE.
- **146** — The sole *Conidiobolus coronatus* `POL3` may sit on extrachromosomal
  DNA.

Start with 229 and 289: both genes are already in the corpus with GOA in place,
so each is a short check of whether the current annotations assert conservation
the conjecture disputes.

## Tier 4 — recoded genomes as an over-annotation risk register

The `genetic-codes` (44 entries) and much of the `splicing` (43 entries) section
predict that reference gene models are wrong: stop codons read through, apparent
frameshifts that are not, quadruplet and quintuplet codons, inserts bypassed by
the ribosome. Where a lineage has reassigned a codon — **291** (gut Clostridia,
UAG→Glu, with release factor 1 lost), **193** (*Bacteroidota*, UGA→Gly),
**199** (small-genome archaea, CAG→Glu), **132** (lake DNA elements, AUA→Leu),
**86** (*Amoebophrya*-like protists, UAG→Ala) — *every* protein translated from
that genome under the standard code is wrong, so any GO annotation derived from
it, and anything propagated out of it, is suspect.

AIGR has the right slots for this (`gene_model_issues` with
`SUSPECTED`/`CONFIRMED`, and `source_defects` for errors that live in the source
record), but the useful product here is a **risk register**, not 60 gene reviews:
a list of taxa whose reference proteomes may be systematically mistranslated,
cross-referenced against which of our reviews draw IBA/IEA support from them.
See `projects/GENE_MODEL_ERRORS.md` and `projects/OVER_ANNOTATION_PATTERNS.md`.

Individual cases worth a review each: **20** (amphipod testes, 18 genes spanning
internal stops), **74** (Symbiodiniaceae retrotransposon, 105 internal stops),
**222**/**224** (ribosome bypass of unspliced inserts, including translation
initiation factor IF-1), **2** (*Cladophora* chloroplast photosynthesis genes).

## Also mapped, lower priority

- **13** — Bacteria may *import* the [FeFe]-hydrogenase di-iron cofactor rather
  than build it (enzyme kept, maturases absent, a putative importer present) →
  `projects/IRON_SULFUR_CLUSTER_BIOGENESIS.md`; a transporter MF plus a pathway
  hole.
- **275** — A U32-family protein may replace an O₂-requiring step of sterol
  synthesis → `projects/PATHWAY_SATISFIABILITY.md`,
  `projects/REACTOME_GAP_FILLING.md`.
- **219** — The nitroplast may import the algal rRNA methyltransferase RlmH,
  whose gene is missing from all 47 organelle genomes → `projects/ORGANELLES.md`,
  protein targeting.
- **166** — Most mosses and some hornworts may have an inflammasome-like module,
  an NLR-fused caspase cleaving gasdermin → `projects/APOPTOSIS.md`,
  `projects/INNATE_IMMUNITY.md`; `MARPO` is in `genes/`.
- **217** — Microbe-induced land-plant proteins may be related to bacterial SLATT
  antiphage proteins → `ARATH`.
- **136** — Some bacteria may iodinate specific Trp and Phe residues; pairs with
  **292** as a second selective-halogenase MF proposal.
- **163** — YgiC/YjfC-type spermidine ligases may also modify neighbouring
  proteins with Gly-Gly-aromatic-Gly tails → two more *E. coli* reviews.
- **139** — Xylose-extended O-glucosylation of EGF repeats, described only in
  animals, may occur in acidobacteria → `projects/GLYCOBIOLOGY.md` and the
  `cazy2go` mappings.
- **293 / 294 / 295** — Bacterial eukaryote-like tubulin folding without CCT;
  copepod disulfide-ladder β-hairpins; SRP-independent membrane proteins needing
  SRP when expressed heterologously. All *being tested by Johns Hopkins
  University*; closer to protein folding than to GO function, so
  `projects/STRUCTURE_FUNCTION.md` at most.

## Out of scope

Conjectures about DNA chemistry and modified bases, genome rearrangement and
programmed DNA elimination, helical periodicity and GC skew, mutation spectra
(**152**), cell-line provenance (**290**) and physical measurement (**233**) make
no claim about what a gene product does, and AIGR has no artifact for them.

## Progress

- **32, the *E. coli* `ebg` locus** — done. `ebgA`, `ebgC`, `ygjI` and `ygjK`
  reviewed. The substance is the removal of `GO:0005990` lactose catabolic
  process from `ebgA`: the wild-type enzyme is an ineffective lactase, and the
  IBA carries a substrate-specific process term from a LUCA-level family root
  seeded only by LacZ. The beta-galactosidase activity from that same node is
  kept. Nothing rests on the conjecture; its galactosyl-hydroxylysine proposal is
  recorded only as a knowledge gap and a suggested experiment. A `ygjK` PDB
  assembly survey additionally questions ComplexPortal CPX-2947.
- **292, `FOXRED2`** — done, and it was **already in hand**: a concurrent session
  curated it and it merged before this triage was acted on. Tier 1 should have
  been checked against the corpus before being written; see the caveat below.
- **229 and 289, `BRCA1` and `LHB`** — audited, **no annotation change
  warranted**, neither review edited. The decisive point is the PANTHER family's
  *leaf set*, not node depth: `PTHR13763` has no pelobatoid leaf and `PTHR11515`
  no myctophid, muraenolepidid, regalecid, bathysaurid or ipnopid leaf. A clade
  that lost the gene contributes no leaf, so a lineage-specific loss cannot
  produce a spurious IBA — and PAINT has no node for those clades on which to
  record an IRD or IKR, so this is not even a PAINT change request, which is
  sharper than the triage anticipated. The `LHB` claim is moreover **untestable
  this way**: Myctophidae has 180,902 annotated genes but no `lhb`, `fshb`,
  `tshb` or `lhcgr` symbol, while the conjecture reports *TSHB* reads present, so
  the query measures annotation coverage rather than gene loss.

**Caveat this page earned.** Tier 1 was assembled from the catalog without first
checking which genes the corpus already holds. `FOXRED2` and `TXNDC16` were
already reviewed, and `BRCA1` and `LHB` were correctly flagged only because the
conjectures named them. Any future tier should be filtered against
`genes/*/<SYMBOL>/` before it is written down.

## Plan

1. Review the remaining Tier 1 genes: `SRL`, `MITD1`, `LINC03112` and
   `cXnorep39` — none is in the corpus. One PR per gene slice. (`SRL` and the
   Tier 2 cnidarian iGluR family review, **271**, are in progress.)
2. Decide whether Tier 3 warrants its own page under
   `projects/CLAUDE_CONJECTURES/` as a loss/taxon-constraint worklist feeding
   `ORTHOLOG_CONJECTURE` and `PAINT`.
3. Build the Tier 4 risk register as a YAML sidecar listing recoded taxa against
   our reviews that draw support from them.

## Provenance

Catalog read 2026-12-18 from `https://conjectures.claude.com/` via its
`data/index.json` (270 conjectures, 1 collection, revision 1797526935) and the
per-conjecture `data/c/<id>/v<n>/page.json`. Conjecture ids in this page are the
catalog's own ids; each resolves as
`https://conjectures.claude.com/genome-gazing/<id>` (the shorter
`https://conjectures.claude.com/c/<id>` redirects there). `FOXRED2` (Q8IWF2) was confirmed against
UniProt rather than taken from the conjecture text. All other gene symbols here
are as the catalog states them and have **not** yet been resolved against
UniProt or HGNC.
