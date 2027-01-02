# NLRC4 (Q9NPP4, IPAF / CARD12 / CLAN) — curation journal

Human NLRC4, UniProtKB Q9NPP4, HGNC:16412, 1024 aa. PANTHER PTHR47688 / PTHR47688:SF1.
57 GOA rows reviewed; one `NEW` row proposed. Reviewed against UniProt (entry version 209,
04-NOV-2026), `NLRC4-goa.tsv`, `NLRC4-phylo.yaml` (PANTHER 19.0) and the 14 cached PMIDs.

## 0. Provenance of the evidence base

Cached publications and their full-text state (checked from the `full_text_available:` field of
each `publications/PMID_*.md`):

| PMID | full text cached? |
|---|---|
| 11374873, 11390368, 11472070, 12646168, 15882992, 17418785, 21918512, 25879286 | **no — abstract only** |
| 15107016, 22801494, 22902502, 24803432, 26121197, 33420028 | yes |

Every quote below that is attributed to one of the eight abstract-only papers is taken from the
abstract, and is marked as such where it matters for a verdict.

**Deep-research file.** `genes/human/NLRC4/NLRC4-deep-research-openscientist.md` was still being
generated when this review began. The wait loop prescribed by the task
(`for i in $(seq 1 170); do [ -f ... ] && break; sleep 20; done`) was run. See §10 for the outcome.
No file of my own was written under a `-deep-research-*.md` name (CLAUDE.md forbids it).

## 1. What NLRC4 is, and who does what

The consensus picture, which drives most of the verdicts below, is that NLRC4 is **not the ligand
receptor** of its own inflammasome and **not the protease** of it. It is the piece in the middle.

- The ligand receptors are the NAIP proteins:
  [source: PMID:21918512 "NAIP5 directly and specifically interacted with flagellin, which determined the inflammasome-stimulation activities of different bacterial flagellins."] and, for the single human
  NAIP, [source: PMID:21918512 "Similarly, CprI is specifically recognized by human NAIP, the sole NAIP family member in human."]
- The review literature states the division of labour outright:
  [source: PMID:25879286 "Studies in the past 10 years have established a NAIP-NLRC4 inflammasome, in which NAIPs are cytosolic receptors for bacterial flagellin and T3SS rod/needle proteins, while NLRC4 acts as an adapter for caspase-1 activation."] and
  [source: PMID:26121197 "A major advance in our understanding of the NLRC4 inflammasome is that NLRC4 forms a complex with various NAIP proteins, and NLRC4-activating ligands are bound by these NAIP components rather than by NLRC4 (Figure 2A). This raises the question of whether NLRC4 is a scaffolding protein and not a receptor"].
- The protease is caspase-1, and its activation is by induced proximity, not by NLRC4 cutting
  anything: [source: PMID:26121197 "in general, canonical inflammasomes serve as a scaffold to recruit the inactive zymogen pro-caspase-1"] and [source: PMID:26121197 "Oligomerization of pro-caspase-1 proteins induces their auto-proteolytic cleavage into active"] caspase-1 (our cached copy of the paper runs the reference marker into the name at that point).
- NLRC4's own contribution is a CARD that polymerises and seeds the downstream death-fold filaments.
  This is shown directly on the **human** protein by cryo-EM:
  [source: PMID:33420028 "To unambiguously assign the Type II interface residues of human NLRC4-CARD, we determined its filament structure at 3.3 Å using cryo-EM (Supplementary Fig. 6d, e)."] and
  [source: PMID:33420028 "Overexpressed NLRC4-CARD nucleated the formation of both ASC-GFP and CASP1 C285G-GFP specks, as well as ASC-CARD-GFP and CASP1-CARD-GFP filaments at similar levels (Supplementary Fig. 10c, d)."]
- UniProt's own curated summary agrees, and notably says *indirectly* senses:
  [source: file:human/NLRC4/NLRC4-uniprot.txt "Key component of inflammasomes that indirectly senses specific proteins from pathogenic bacteria and fungi and responds by assembling an inflammasome complex that promotes caspase-1 activation, cytokine production and macrophage pyroptosis"]
- Both routes to caspase-1 exist: [source: file:human/NLRC4/NLRC4-uniprot.txt "Some NLRC4 inflammasomes contain PYCARD/ASC, while some others directly contact and activate CASP1"].

Autoinhibition and nucleotide dependence:
[source: file:human/NLRC4/NLRC4-uniprot.txt "In an autoinhibited form the C-terminal leucine-rich repeat (LRR) domain is positioned to sterically occlude one side of the NBD domain and consequently sequester NLRC4 in a monomeric state."] and
[source: PMID:15882992 "We find that the NBS domain of CARD12 contains a nucleotide-binding pocket with specificity for ATP/dATP. A point mutation in the P-loop (K175R) of the NBS domain abolishes ATP/dATP binding."]

Disease: gain-of-function variants (T337S, V341A, H443P) cause AIFEC and FCAS4 with macrophage
activation syndrome; UniProt records the H443P mechanism as
[source: file:human/NLRC4/NLRC4-uniprot.txt "H -> P (in FCAS4; the mutation increases oligomerization of the NLRC4 protein; results in hyperactivation of caspase-1 with an increase in IL1B protein secretion; dbSNP:rs606231460)"].

## 2. The crux: `enables` vs `contributes_to`, and which entity performs the step

Four rows attribute to NLRC4 a step that could belong to the assembled inflammasome or to caspase-1.
None of them carries `contributes_to` in GOA — all four are `enables` or `involved_in` — so each had
to be graded on the **stronger** claim. My answers:

**(a) `GO:0061133` endopeptidase activator activity, IGI, PMID:15882992, `enables`.**
The term's definition is "Binds to and increases the activity of an endopeptidase" — it names the
*activator*, not the protease. Caspase-1 does every proteolytic step (its own autoprocessing, pro-IL-1β,
pro-IL-18, GSDMD). NLRC4 does the binding-and-activating: its isolated CARD alone nucleates CASP1-CARD
filaments [PMID:33420028], and an LRR-deleted Ipaf alone suffices in cells
[source: PMID:11390368 "A constitutively active Ipaf lacking its COOH-terminal LRR domain can induce autocatalytic processing and activation of procaspase-1 and caspase-1-dependent apoptosis in transfected cells."]. So `enables` holds, and the sibling PYCARD review reaches the same conclusion for
ASC (`GO:0140608` as `molecular_function`, not `contributes_to_molecular_function`). **Verdict: MODIFY
to the specific child `GO:0140608` cysteine-type endopeptidase activator activity** — caspase-1 is a
cysteine-type endopeptidase and this row's own paper is titled for and assays caspase-1 activation, so
the row's own evidence reaches the deeper term (the bar the 2026-11-14 maintainer ruling sets for
MODIFY).

**(b) `GO:0010954` positive regulation of protein processing, IGI, PMID:15882992, `involved_in`.**
The processing is caspase-1's pro-IL-1β cleavage; NLRC4 performs none of it. But this is a
*regulation-of* term, which by construction names the regulator and not the agent of the regulated
process (compare [source: PMID:26121197 "in general, canonical inflammasomes serve as a scaffold to recruit the inactive zymogen pro-caspase-1"]). NLRC4 is the regulator: [source: PMID:15882992 "Furthermore, the P-loop mutation greatly reduced caspase-1 activation-dependent proIL-1beta processing."] **Verdict: ACCEPT.** Said explicitly in
`reason` that the term names the regulator.

**(c) `GO:0032731` positive regulation of interleukin-1 beta production (IEA / IGI / NAS).**
Same shape as (b): a regulation term. The production is caspase-1's maturation plus the cell's
secretion; NLRC4 is the upstream nucleator. **Verdict: ACCEPT** on all three rows. Comparator
confirms this is the convention, not an over-reach: PYCARD, NLRP3, NLRP1, AIM2 and NAIP all carry
`GO:0032731` (query in §4).

**(d) `GO:0089720` caspase binding, IPI, PMID:15882992, `enables`.**
Binding is an activity the protein itself has — there is no "which entity performs the step" problem
here at all. Direct CARD–CARD contact with pro-caspase-1 is reported from the first description of the
protein onward [source: PMID:11390368 "Ipaf associates directly and specifically with the CARD domain of procaspase-1 through CARD-CARD interaction."] and restated in review
[source: PMID:26121197 "NLRC4 can directly associate with caspase-1 through CARD-CARD interactions15."].
**Verdict: ACCEPT**, core.

## 3. Protein binding (`GO:0005515`) — 12 rows

12 bare `GO:0005515` rows (not 13; counted from `NLRC4-goa.tsv`). Policy applied as written in
CLAUDE.md / `protein_binding_policy.py`: never `MARK_AS_OVER_ANNOTATED`; `MODIFY` where the cited
paper supports an evidence-backed informative MF; otherwise `REMOVE` as uninformative, with the
removal explicitly not denying the interaction.

Nine `MODIFY`, three `REMOVE`:

| # | reference | partner | action |
|---|---|---|---|
| 1 | PMID:11374873 | CASP1 P29466 | MODIFY → `GO:0089720` caspase binding |
| 2 | PMID:11390368 | CASP1 P29466 | MODIFY → `GO:0089720` + `GO:0050700` CARD domain binding |
| 3 | PMID:11472070 | BCL10 O95999 | MODIFY → `GO:0050700` |
| 4 | PMID:11472070 | NLRP1 Q9C000 | MODIFY → `GO:0050700` |
| 5 | PMID:11472070 | NOD2 Q9HC29 | MODIFY → `GO:0050700` |
| 6 | PMID:15107016 | CASP1 P29466 | MODIFY → `GO:0089720` |
| 7 | PMID:15107016 | NLRP1 Q9C000 | MODIFY → `GO:0032089` NACHT domain binding |
| 8 | PMID:15107016 | NOD2 Q9HC29 | MODIFY → `GO:0032089` |
| 9 | PMID:15107016 | NOD1 Q9Y239 | MODIFY → `GO:0032089` |
| 10 | PMID:17418785 | CASP1 P29466 | REMOVE |
| 11 | PMID:21918512 | flaA Q48824 (isoform Q9NPP4-1) | REMOVE |
| 12 | PMID:22801494 | EIF2AK2 P19525 | REMOVE |

The two replacement terms were checked live against QuickGO, not written from memory:
- `GO:0050700` CARD domain binding — "Binding to a CARD (N-terminal caspase recruitment) domain…",
  not obsolete. Directly supported by
  [source: PMID:11472070 "The CARD of the CLAN proteins binds a number of other CARD-containing proteins including caspase-1, BCL10, NOD2, and NAC."] — which names exactly the three partners on the three
  PMID:11472070 rows — and by [source: PMID:11390368 "Ipaf associates directly and specifically with the CARD domain of procaspase-1 through CARD-CARD interaction."]
- `GO:0032089` NACHT domain binding — "Binding to a NACHT (NAIP, CIITA, HET-E and TP1) domain…", not
  obsolete. Directly supported by the full text of the row's own paper:
  [source: PMID:15107016 "the NACHT domain of CLAN was found to associate with itself and also with the NACHT domains of Nod1, Nod2, NAC, NAIP, PAN2 and cryopyrin (Figure 2 )."] NAC = NALP1/NLRP1 and Nod1 =
  CARD4, per that paper's own glossary, which is how the three partner accessions map.

The three `REMOVE`s, and why each is a removal of an *uninformative term* and not a denial of the
interaction:

- **PMID:17418785 (Bcl-2/Bcl-XL–NALP1).** Abstract-only in the cache, and its abstract is about NALP1,
  not NLRC4. Per CLAUDE.md I make **no** wrong-gene / mis-attribution claim: the HGNC-UCL curator read
  the full text and I did not. But the term question is independent of what the full text shows — a bare
  protein-binding row carries no functional information whatever the experiment was — and NLRC4–caspase-1
  binding is independently asserted on this review by `GO:0089720`. So `REMOVE` on term grounds, and
  `reference_review.correctness: UNVERIFIED` rather than `WRONG_IDENTIFIER`.
- **PMID:21918512 (flaA).** This is the UniProt/IntAct xenobiotic row
  [source: file:human/NLRC4/NLRC4-uniprot.txt "Q9NPP4-1; Q48824: flaA; Xeno; NbExp=3; IntAct=EBI-15944387, EBI-15944232;"]. The interaction is real as a co-complex but is **bridged by NAIP5**: the same paper
  shows NAIP5, not NLRC4, is what binds flagellin, and that flagellin-loaded NAIP5 then recruits NLRC4
  [source: PMID:21918512 "NAIP5 engagement by flagellin promoted a physical NAIP5-NLRC4 association, rendering full reconstitution of a flagellin-responsive NLRC4 inflammasome in non-macrophage cells."]. A bare
  `protein binding` row here invites exactly the wrong reading (NLRC4 as flagellin receptor), and no
  informative MF for NLRC4 follows from it.
- **PMID:22801494 (PKR).** Co-overexpression co-IP in HEK293A:
  [source: PMID:22801494 "Unexpectedly, PKR also physically interacted with NLRP1, AIM2, and NLRC4 when co-expressed in HEK293A cells (Fig. 4a)."] The paper's mechanistic work (direct complex, truncation
  mapping, Walker-A mutant) is on NLRP3, not NLRC4 — [source: PMID:22801494 "PKR co-immunoprecipitated with truncated forms of NLRP3 containing the PYD, NACHT, and LRR domains (Supplementary Fig. 29)"] — so
  nothing more specific is licensed for NLRC4.

### Self-association rows are judged separately, not under the bare-binding policy

- `GO:0042802` **identical protein binding** (IEA + 3× IPI with Q9NPP4 itself) — **ACCEPT** on all four.
  Self-association is reported in the original cloning papers, is assayed in the row's own paper
  [source: PMID:15882992 "CARD12 self-association and association with procaspase-1 in transfected cells were markedly decreased by the P-loop mutation K175R."], is curated by UniProt
  [source: file:human/NLRC4/NLRC4-uniprot.txt "Homooligomer; homooligomerizes to induce formation of the NLRC4 inflammasome"], and is now structural [PMID:33420028, human NLRC4-CARD filament at 3.3 Å]. The two
  abstract-only IPI rows (11374873, 11390368) do not state homo-oligomerisation in their abstracts;
  per "do not overrule curators from incomplete evidence" these are ACCEPTed, because the claim is
  plainly right for the gene even though I cannot see the figure the curator saw.
- `GO:0042803` **protein homodimerization activity** (IDA, PMID:15107016) — **MODIFY → `GO:0042802`.**
  This is a generalising MODIFY (overly specific / contorted term), and the row's own evidence is what
  argues for it: the assay that supports the row shows self-association into *large multimers*, not a
  dimer — [source: PMID:15107016 "Western blotting demonstrated that the NACHT domain associated with protein complexes of sizes primarily between 156 and 620 kDa (Figure 3 )."] and
  [source: PMID:15107016 "No evidence that CLAN-NACHT exists as a monomer was obtained in these assays"].
  The physiological assembly is a ~10–11-subunit wheel, not a dimer; `GO:0042802` (verified as the
  direct `is_a` parent of `GO:0042803` via QuickGO ancestors) is already ACCEPTed on four other rows.

## 4. `NEW` proposals — participation test and comparator check written out

Only **one** `NEW` row is proposed, and two candidates were **declined** after the checks.

### 4.1 Proposed: `GO:0035591` signaling adaptor activity (MF), IDA, PMID:33420028

**Which entity performs the step?** This is a molecular function, and the function in question — holding
two other molecules together so they can act — is performed by NLRC4 itself, not by a partner. The
isolated human NLRC4 CARD, with no NAIP and no ATP, nucleates both ASC-CARD and CASP1-CARD filaments in
vitro (EMSA) and in cells [PMID:33420028, Supplementary Fig. 6f and 10c,d]. The literature names the
role in those words: [source: PMID:25879286 "NLRC4 acts as an adapter for caspase-1 activation"] and
[source: PMID:26121197 "This raises the question of whether NLRC4 is a scaffolding protein and not a receptor"].
It is neither a catalyst nor a substrate of the step, and it is not merely "required for" it — it is the
physical bridge. NLRC4 adds nothing proteolytic; it adds geometry.

**Comparator check — same role, other inflammasome nucleators/adaptors.** Query actually run
(QuickGO annotation search, term id first, then the cohort):

```
# positive control first: can this query shape return a positive at all?
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0035591&taxonId=9606&limit=5
  -> numberOfHits=569   (e.g. ABI1, ABI2, GPR161 ...)   ✓ query returns positives

# the cohort
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0035591&geneProductId=UniProtKB%3AQ9ULZ3%2CUniProtKB%3AQ96P20%2CUniProtKB%3AQ9C000%2CUniProtKB%3AO14862%2CUniProtKB%3AQ13075%2CUniProtKB%3AQ9NPP4&limit=100
  -> numberOfHits=11
     AIM2   GO:0035591 IDA PMID:23530044, PMID:26197926, PMID:29440442, PMID:33980849; IEA GO_REF:0000120
     NLRP1  GO:0035591 IDA PMID:22665479
     NLRP3  GO:0035591 IDA PMID:27432880, PMID:35114687, PMID:35254907, PMID:35559676; IEA GO_REF:0000117
     NLRC4  — absent
     PYCARD — absent as a GOA row (but `GO:0035591` is its lead core_function in genes/human/PYCARD)
     NAIP   — absent (correctly: NAIP is the receptor, not the adaptor)
```

(Accessions: PYCARD Q9ULZ3, NLRP3 Q96P20, NLRP1 Q9C000, AIM2 O14862, NAIP Q13075, NLRC4 Q9NPP4.)
This is a **partial** comparator result: three sensors carry the term by IDA, but none of them is an
adaptor. PYCARD, the closest in role, carries the parent `GO:0030674` by IDA (PMID:17349957), which its
review refines to `GO:0035591`. The row rests on the participation answer above, not on the comparator.

**Redundancy check.** QuickGO ancestors of `GO:0035591` are `GO:0060090` molecular adaptor activity and
`GO:0030674` protein-macromolecule adaptor activity — it is neither an ancestor nor a descendant of
`GO:0005515`, `GO:0042802`, `GO:0089720`, `GO:0061133`/`GO:0140608`, `GO:0005524` or `GO:0000287`, so it
is not redundant with anything this review keeps or proposes.

### 4.2 Declined: `GO:0032741` positive regulation of interleukin-18 production

The NLRC4 inflammasome matures IL-18 as well as IL-1β, so this looked like an obvious pathway-completeness
gap beside the three accepted `GO:0032731` rows. The comparator check says no.

```
# positive control: the term is annotated in human
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0032741&taxonId=9606&limit=10
  -> numberOfHits=11
     CASP1 IDA PMID:15326478 ; DHX9, GBP5, NLRP9, TLR2, TLR9, TNF (ISS/IEA)   ✓ returns positives

# the cohort
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0032741&geneProductId=UniProtKB%3AQ9ULZ3%2CUniProtKB%3AQ96P20%2CUniProtKB%3AQ9C000%2CUniProtKB%3AO14862%2CUniProtKB%3AQ13075%2CUniProtKB%3AQ9NPP4&limit=100
  -> numberOfHits=0

# contrast, same cohort, same query shape, the IL-1beta sibling term
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0032731&geneProductId=...&goUsage=exact&limit=30
  -> numberOfHits=33  (AIM2, NAIP, NLRC4, NLRP1, NLRP3, PYCARD all present)
```

The absence is total across all six nucleators/adaptors while the IL-1β sibling term is present on all
of them, and the one cohort-adjacent gene that does carry `GO:0032741` is **CASP1**, the protease that
does the cleaving. That is the signature of a curation convention I have not fully identified (IL-18
production is annotated to the protease and to cytokine-axis regulators, not to the platform subunits),
not of a gap on NLRC4 specifically. Per CLAUDE.md, a systematic absence is read as a convention.
Recorded as a `suggested_questions` entry instead of a `NEW` row.

### 4.3 Declined: `GO:0140632` canonical inflammasome complex assembly

Every same-role sensor carries a per-sensor inflammasome-assembly term and NLRC4 carries none
(NLRP1 `GO:1904784` IDA ×5, NLRP3 `GO:0044546` IDA ×17, PYCARD `GO:0044546` IDA + `GO:0140632` IEA;
query: `goId=GO:0140632&geneProductId=<the same six>` → `numberOfHits=30`, NLRC4 absent). GO also has
`GO:0140970` AIM2-, `GO:0140739` NLRP6- and `GO:0140633` CARD8-specific assembly terms but **no
IPAF/NAIP-NLRC4 assembly term**, even though `GO:0072557` IPAF inflammasome complex exists. So both the
participation test and the comparator check pass.

I nevertheless **declined** this one, on CLAUDE.md's explicit redundancy rule: "Reject a term that is an
ancestor or descendant of another you are proposing, or of one the gene already carries." QuickGO
ancestors of `GO:0140632` include `GO:0002218` activation of innate immune response, `GO:0002221`
pattern recognition receptor signaling pathway and `GO:0006954` inflammatory response — all three of
which NLRC4 already carries and this review ACCEPTs. Recorded as a `suggested_questions` entry (the
missing IPAF-specific assembly term) rather than asserted.

## 5. IBA rows — the tree, read before any verdict

Two IBA rows, `GO:0016045` and `GO:0042742`, both from PAINT node **PTN000005175**. From
`NLRC4-phylo.yaml` (PANTHER 19.0, family PTHR47688, 14 leaves, 1024 alignment columns):

- The node is a **speciation** node at **Tetrapoda**, 13 leaves / 12 species / 1 subfamily.
- NLRC4 sits 7 steps below it across **0 duplications**, path length 0.659, inside subfamily
  PTHR47688:SF1 — the same single subfamily that spans the whole node.
- Seeds: `MGI:MGI:3036243` (mouse Nlrc4, Q3UP24) and `UniProtKB:Q9NPP4` (NLRC4 itself). Both resolve
  to leaves. 1 ortholog, **1 one-to-one ortholog**, 0 paralogs, 0 xenologs. 75% identity over 1024
  aligned columns covering 100% of both proteins.
- `self_seed: true` and `target_in_seed_clade: true`.

Two things CLAUDE.md warns are easy to get backwards, and that apply here:
1. The donor list has only two entries. That is **not** weak support — a node seeded by one
   well-characterised MOD gene plus the human gene can be entirely sound, and the claim is about where
   the function arose, which the PAINT curator judged with the whole tree and MSA in view.
2. NLRC4 appearing in its own `WITH/FROM` is **correct and expected**, not circular: its own
   experimental annotation is one of the descendant evidences used to place the IBD. It is a marker
   that experimental grounding exists on the target itself. Not marked `CIRCULAR_OR_REDUNDANT`.

`just paint-losses human NLRC4` was run and confirms the report in the task:

```
# PAINT losses on the NLRC4 (Q9NPP4) lineage

No IRD or IKR loss on this gene's lineage.
```

So there is nothing on this lineage that PAINT has withdrawn, and no `paint_losses` entry is needed on
either row. Both rows **ACCEPT**, each with a `propagation_review` of `root_cause: NO_FAILURE_CORE` and
`PANTHER:PTN000005175` as the source entity (the ancestral node, not the extant member list, as the
skill requires for IBA).

## 6. `GO:0016045` detection of bacterium — argued, not waved through

Three rows (IBA, IDA PMID:15107016, IEA). This is the row where the NAIP/NLRC4 division of labour bites
hardest, so it was decided deliberately rather than accepted because the term "sounds right".

**The case against.** In human the sensing step is NAIP's, not NLRC4's, and the literature says so
flatly ([PMID:26121197] and [PMID:21918512], quoted in §1). If `detection of bacterium` were read as
"binds a bacterial molecule", NLRC4 would not qualify.

**The case for, which I accept.** `GO:0016045` is defined as a *series of events* in which a stimulus
from a bacterium is received and converted into a molecular signal — reception **and** conversion.
NAIP performs the reception; NLRC4 performs the conversion, and it is obligate, not accessory: nothing
downstream happens without it, and the conversion step (relief of LRR autoinhibition → nucleotide-dependent
oligomerisation → CARD filament → caspase-1) is entirely NLRC4 chemistry. On the participation test NLRC4
therefore does some of the work of the process rather than merely being required for it. The phylogeny
agrees at the level the IBA asserts: both seeds are the ligand-responsive NAIP-partner NLRC4 of their
species, one-to-one orthologs, no duplication on the path.

**ACCEPT** all three, with the caveat stated in each `reason`: the term must not be read as NLRC4
binding a bacterial ligand. A reader who wants the receptor should look at NAIP.

One honest wrinkle about the IDA row: PMID:15107016 is a **full-text** paper and its headline result is
that CLAN *inhibits* Nod1/Nod2-driven NF-κB and IL-1β. The part of it that actually supports
`GO:0016045`/`GO:0042742` is the monocyte experiment —
[source: PMID:15107016 "Following exposure to PGN for 30, 60 or 120 min, cells were lysed and myc-tagged CLAN was immunoprecipitated, using anti-myc–agarose."] with the conclusion
[source: PMID:15107016 "Taken together, these data provide evidence that selected NACHT family proteins can associate in response to pathogen-derived stimulatory molecules."] — i.e. an endogenous,
bacterial-product-triggered change in NLRC4's partner occupancy in human monocytes. That is thin but
genuine IDA support, and is noted in `reference_review` rather than used to overturn the row.

## 7. Cytoplasm / cytosol

Policy (`projects/CYTOPLASM.md` via CLAUDE.md): in a eukaryote, never ACCEPT a `GO:0005737` row and
never put cytoplasm in `core_functions.locations`.

- Five `GO:0005829` **cytosol** rows (IDA/HPA, IEA, ISS, 2× Reactome TAS) — all **ACCEPT**. Cytosol is
  the real resting location of this soluble, signal-peptide-free, TM-free sensor:
  [source: file:human/NLRC4/NLRC4-uniprot.txt "Cytoplasm, cytosol"] and, in the literature,
  [source: PMID:24803432 "Inflammasomes are cytosolic multimeric protein complexes formed in the host cell in response to the detection of pathogen-associated molecular patterns (PAMPs) or danger-associated molecular patterns (DAMPs)."] On activation the protein redistributes into the speck
  [source: PMID:24803432 "endogenous NLRC4 or NLRP3 resides in the ASC speck, within which caspase-1 is located to form an inflammasome complex"] — which is the complex terms' business, not a different location.
  `GO:0005829` is the only value in `core_functions.locations`.
- Two `GO:0005737` **cytoplasm** rows — both **TOO_GENERAL**, which is the relationship the policy
  prescribes: the review asserts `located_in GO:0005829` (a location GO places under cytoplasm) with a
  qualifier that entails the cytoplasm rows' own `located_in`, and it additionally asserts
  `part_of GO:0072557`, whose QuickGO ancestors include `GO:0005737`. Neither row is MODIFYed:
  - the IEA row (GO_REF:0000044, from `UniProtKB-SubCell:SL-0086`) is a propagated subcellular-location
    mapping, which stops at cytoplasm by construction — the policy says such a row is *never* MODIFY;
  - the NAS row (PMID:24803432) is kept consistent with it. Its paper would in fact resolve the location
    to cytosol, but cytosol is already asserted on five rows, which is precisely the TOO_GENERAL case.
  TOO_GENERAL judges the term, not the evidence; neither row is being called false.

## 8. `GO:0043065` positive regulation of apoptotic process (IDA, PMID:12646168)

The task asks whether the 2003 "apoptosis" readout is what GO now calls pyroptosis, and whether
`GO:0070269` already covers it. **It is not, and it does not.** The cited paper rules caspase-1 out and
rules caspase-8 in, by name: [source: PMID:12646168 "Apoptosis induced through ASC was inhibited by a mutant form of Caspase-8 but not by that of Caspase-1."] and [source: PMID:12646168 "Caspase-8 deficiency rescued mouse fibroblasts from apoptosis induced by ASC oligomerization."], concluding
[source: PMID:12646168 "These findings suggest that ASC is a mediator of NF-kappa B activation and Caspase-8-dependent apoptosis in an Ipaf signaling pathway."]. `GO:0070269` is defined as a
gasdermin-dependent response downstream of caspase-1/4/11 — a different branch. So the row is not a
pre-pyroptosis synonym for the three `GO:0070269` rows and cannot be folded into them.

It is also not nothing. NLRC4's apoptosis link is reported independently in the two original cloning
papers — [source: PMID:11374873 "A novel human member of this family, called CARD12, was identified that induces apoptosis when expressed in cells."] and an LRR-less Ipaf inducing
[source: PMID:11390368 "caspase-1-dependent apoptosis in transfected cells"] — and UniProt still carries the `Apoptosis`
keyword. CARD-filament-driven caspase-8 recruitment via ASC specks is now an accepted secondary output
of CARD-containing inflammasomes.

Against that: every one of these readouts is a transfection/co-overexpression experiment, and nothing
here is the physiological output of an endogenous, ligand-triggered NLRC4 inflammasome. So the claim is
true but peripheral. **KEEP_AS_NON_CORE** — not REMOVE (CLAUDE.md: do not remove an experimental row
because the vocabulary moved on, and do not overrule a curator whose full text I have not read), and
not MARK_AS_OVER_ANNOTATED (the claim has independent support beyond the one paper).

The parent `GO:0042981` regulation of apoptotic process (IEA, from `InterPro:IPR001315` CARD +
`ARBA:ARBA00027086`) is **TOO_GENERAL**: directionless "regulation of" is uninformative once the
positive child is kept, and the row's own evidence — a generic CARD signature — reaches only the parent,
so it is not a MODIFY candidate either.

## 9. Source defects

Two, both where the cited paper does not reach the term that was asserted from it.

1. **`GO:0000287` magnesium ion binding, TAS, PMID:15882992, assigned_by HGNC-UCL.**
   The cited abstract calls the Mg²⁺ site **putative** and says the properties were unknown before the
   work — [source: PMID:15882992 "The NBS domain of the NBS-LRR proteins contains putative ATP/GTPase-specific P-loop and Mg2+-binding site motifs. However, the nucleotide-binding properties and the function of the NBS domain are unknown."] — and what the paper then demonstrates is ATP/dATP binding, which is
   separately and correctly annotated as `GO:0005524` IDA. UniProt's feature table backs this asymmetry:
   it records `FT BINDING 169..176 /ligand="ATP"` and **no** magnesium binding site at all. So a
   hedged sequence-motif statement was promoted into an asserted annotation
   (`cause: SPECULATION_AS_ASSERTION`). The cache is abstract-only, so the full text could in principle
   contain a Mg²⁺-dependence experiment: filed as `requested_change: CHECK`, `confidence: PROBABLE`, and
   the row is `MARK_AS_OVER_ANNOTATED` rather than `REMOVE`.
2. **`GO:0046456` icosanoid biosynthetic process, NAS, PMID:22902502, assigned_by ComplexPortal.**
   Full text is cached and is unambiguous about which enzyme does the chemistry:
   [source: PMID:22902502 "Inflammasome-dependent biosynthesis of eicosanoids is mediated by the activation of cytosolic phospholipase A(2) in resident peritoneal macrophages, which are specifically primed for the production of eicosanoids by high expression of eicosanoid biosynthetic enzymes."] and
   [source: PMID:22902502 "the calcium-dependent cytosolic phospholipase cPLA2 accounts for nearly all eicosanoid biosynthesis in peritoneal macrophages treated with a calcium ionophore20."] NLRC4 catalyses
   no step, supplies no residue or cofactor to the product, and positions nothing: cPLA2 liberates the
   arachidonate and COX/LOX do the rest. What the paper supports is that the NAIP5/NLRC4/CASP1
   inflammasome *triggers* the eicosanoid storm — [source: PMID:22902502 "This unexpected response depends on the inflammasome components NAIP5, NLRC4 and CASP1, but is independent of the production of IL-1β or IL-18."] — i.e. positive regulation, in mouse, in vivo. **GO has no "regulation of icosanoid
   biosynthetic process" term** (QuickGO search for it returns only `GO:0046456` itself plus the
   icosanoid *secretion* regulation terms `GO:0032303`/`GO:0032304`/`GO:0032305`), so no corrected_value
   can be given; filed as `WRONG_TERM` / `requested_change: CHECK`. Row is `MARK_AS_OVER_ANNOTATED`.

Deliberately **not** filed as defects:
- The `GO:0072557` definition names flagellin sensing from four named species, which is the mouse
  NAIP5/NAIP6 repertoire; the single human NAIP binds the T3SS needle instead
  [source: PMID:26121197 "By contrast to mice, only one human NAIP protein has been characterized, and it was found to bind only the T3SS needle protein40, suggesting a far more restrictive repertoire of ligands for the NLRC4 inflammasome in human cells than NLRP3, which responds to a plethora of stimuli."]. This
  is an ontology-definition matter, not an annotation error, so it goes to `suggested_questions`.
- The three IGI/IPI rows from PMID:15882992 carry `UniProtKB:P10749`, which is **mouse** Il1b, in
  WITH/FROM on a human gene's row. Transfection studies of this period routinely used murine pro-IL-1β
  constructs with a murine IL-1β ELISA (PMID:15107016's methods, from the same era and field, say
  [source: PMID:15107016 "assayed for the presence of mature IL-1β using a murine IL-1β ELISA (R&D Systems)"]), so the mouse
  accession is most likely the reagent actually used rather than a slip. An annotation pattern is a lead,
  never the proof; no defect asserted.
- PMID:17418785: see §3. No wrong-reference claim.

## 10. Deep research

Wait loop result: see the final line of this section, appended after the loop finished.

**Outcome: the file `NLRC4-deep-research-openscientist.md` did not appear within the 170 × 20 s
(≈57 min) window.** The review is therefore based on UniProt Q9NPP4, `NLRC4-goa.tsv`,
`NLRC4-phylo.yaml` (PANTHER 19.0), `just paint-losses human NLRC4`, the 14 cached publications,
live QuickGO term and annotation queries, the cached Reactome entries `R-HSA-6801415` and
`R-HSA-844617`, and the sibling reviews `genes/human/PYCARD` and `genes/human/CASP1`. No
`-deep-research-*.md` file was written by me.

## 11. Action tally

| action | n |
|---|---|
| ACCEPT | 34 |
| MODIFY | 10 |
| REMOVE | 3 |
| TOO_GENERAL | 3 |
| MARK_AS_OVER_ANNOTATED | 2 |
| KEEP_AS_NON_CORE | 1 |
| NEW | 1 |
| **total rows in file** | **58** (57 existing + 1 NEW) |
