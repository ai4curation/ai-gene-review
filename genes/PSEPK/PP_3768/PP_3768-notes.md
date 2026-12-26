# PP_3768 (Q88GF6) — curation notes

## Why this file exists

Created during the 2026-12-25 re-review of the four PTHR21089 *P. putida* gene reviews
that had no history record. This is the review that changed most, so the reasoning is
recorded in full.

## Sources used

1. `genes/PSEPK/PP_3768/PP_3768-goa.tsv` — 6 annotations, all IEA; no experimental GO
   annotation and **no IBA rows**, so `just phylo PSEPK PP_3768` writes nothing
   ("no IBA rows; nothing written") and there is no `-phylo.yaml` to cite. Family-level
   tree evidence is cited from `interpro/panther/PTHR21089/PTHR21089-tree-nodes.yaml`.
2. `genes/PSEPK/PP_3768/PP_3768-uniprot.txt`.
3. `interpro/panther/PTHR21089/` — review, PAINT slice, tree nodes, member inventory.
4. `publications/PMID_15735308.md` — **full text available** (PMC2792007). This is the
   paper the whole re-review turns on.
5. `publications/PMID_21846128.md`, `PMID_25524738.md` (abstract-only).

`PP_3768-deep-research-asta.md` is retrieval-only; its nineteen papers are about
genome-annotation and bioinformatics methodology and none concerns this protein, the
shikimate dehydrogenase family or *P. putida*. Listed in `references` with
`relevance: NONE`, cited by no annotation. The route to the real literature was not the
deep-research file but the UniProt PANTHER subfamily cross-reference.

## The finding: PP_3768 is the KT2440 SDH-L protein

The entry's one informative line is

```
DR   PANTHER; PTHR21089:SF9; SHIKIMATE DEHYDROGENASE-LIKE PROTEIN HI_0607; 1.
```

Everything else on the record is thin: a submitter `SubName: Full=Shikimate 5-dehydrogenase`
with `EC=1.1.1.-`, `PE 4: Predicted`, one `FT DOMAIN` and no `CC FUNCTION`, no
`CC CATALYTIC ACTIVITY`, no `ACT_SITE`, no `BINDING`. PP_0074, PP_2406 and PP_3002 all
carry HAMAP's AroE rule; this one carries nothing.

SF9 is the **shikimate-dehydrogenase-like (SDH-L)** class, and it is characterised. From
`PTHR21089-tree-nodes.yaml` and the PANTHER 19.0 tree, the subfamily is the four-leaf
Eubacteria node `PTN001843603`, whose leaves are:

| accession | protein |
|---|---|
| P44774 | *H. influenzae* HI0607 / SdhL — the characterised archetype |
| Q8ZKX3 | *S. typhimurium* STM3859 |
| Q7CJ16 | *Y. pestis* YPO1610 |
| Q9RY73 | *D. radiodurans* DR_0077 |

That is almost exactly the organism set [PMID:15735308] reports for the class: "The SDH-L
protein was identified only in a small group of organisms, including species of Pseudomonas
, Corynebacterium, Salmonella , Yersinia , and Haemophilus." — *Pseudomonas* included.

What the class does, from the full text:

- It oxidises shikimate with NADP(+), k_cat 0.2 s⁻¹, Km 234 µM shikimate / 37 µM NADP(+).
- That is ~1000-fold below *E. coli* AroE (236.7 s⁻¹) and comparable to YdiB (0.117 s⁻¹).
- It does **not** accept quinate with either cofactor, so it is not YdiB-class either.
- It is strictly NADP(+)-dependent: [PMID:15735308 "HI0607 was very specific for NADP + and
  did not utilize NAD + as a cofactor."] The structural basis in HI0607 is Arg-151 contacting
  the 2'-phosphate; note the paper's wording is [PMID:15735308 "Arg-151 of HI0607 is conserved
  among AroE and some SDH-L proteins from different organisms."] — *some*, not all. Whether
  PP_3768 retains it was not checked, and the review makes no residue claim about it.
- The authors' own reading: [PMID:15735308 "This low turnover rate can be attributed to
  substrate specificity, indicating that shikimate may not be the biological substrate for
  the SDH-L enzyme."] and [PMID:15735308 "These observations indicate that the SDH-L protein
  shares kinetic and structural properties with both AroE and YdiB shikimate dehydrogenases
  but may have an unrelated biological function."]
- Their conclusion on role: [PMID:15735308 "Because SDH-L catalyzes the oxidation of
  shikimate and is only present in distinct classes of pathogenic organisms, it is likely
  that this enzyme is involved in a novel branch from the shikimate pathway."]
- And the paralog context that makes it decisive: [PMID:15735308 "Aside from HI0607, the
  AroE (HI0655) enzyme was also identified in H. influenzae"] — the archetype is *not* its
  own organism's biosynthetic enzyme, exactly as PP_3768 is not KT2440's (PP_0074 is).
- Not a metalloenzyme: Zn²⁺, Ca²⁺, Mg²⁺ and Mn²⁺ gave no rate enhancement, and
  [PMID:15735308 "EDTA did not affect the reaction rate, indicating that there is no
  divalent metal dependence on the reaction mechanism."]
- Soluble dimer by gel filtration, consistent with the cytosol row.

## Changes made

| row | before | after |
|---|---|---|
| `GO:0004764` | ACCEPT ("plausible … InterPro/PANTHER/TreeGrafter-style evidence") | ACCEPT, now on the class archetype's measured NADP(+)-linked shikimate oxidation |
| `GO:0005829` cytosol | ACCEPT | ACCEPT (prokaryote exception stated; dimer evidence added) |
| `GO:0009423` | **ACCEPT** (core) | **MARK_AS_OVER_ANNOTATED** |
| `GO:0016491` | MARK_AS_OVER_ANNOTATED | **TOO_GENERAL** |
| `GO:0019632` | KEEP_AS_NON_CORE, "broad pathway context" | KEEP_AS_NON_CORE, reason corrected |
| `GO:0050661` | ACCEPT, "consistent with the NAD(P)-binding fold" | ACCEPT, now on the class's measured strict NADP(+) dependence |
| `core_functions` | `directly_involved_in: GO:0009423` | removed; plus a BP_DARK knowledge gap |

### Why `GO:0009423` is over-annotated and not accepted

Three independent lines, none of which the previous revision weighed:

1. **Phylogeny.** The PAINT IBD behind the row sits at the family root `PTN000472519`, but
   its two seeds (*E. coli* AroE P15770, *A. aeolicus* AroE O67049) have their MRCA at
   `PTN000472536`, two steps below. `PTN001843603` (SF9) and `PTN000472536` are the **two
   sister branches** below `PTN001464795`, so PP_3768 is outside the clade the seeds span.
   The row exists only because of the over-deep placement. Contrast PP_2608, which *is*
   inside that clade — there the removal had to rest on direct characterisation instead.
2. **Class biochemistry**, above: ~1000-fold below AroE, no quinate, and the characterisers'
   own view that shikimate is probably not the biological substrate and the class works in a
   branch off the pathway rather than its main trunk.
3. **Paralog context**: KT2440 has PP_0074 (TIGR00507, PDB 4OMU), exactly as *H. influenzae*
   has HI0655 beside HI0607.

This is the promiscuous-activity situation the project policy covers: a dedicated enzyme for
the reaction exists in the organism, and the activity measured in the class is at the low end.
**MARK_AS_OVER_ANNOTATED rather than REMOVE**, because no *Pseudomonas* SDH-L has actually
been assayed — the argument is class-level and tree-level, not a measurement on this protein —
and a residual contribution cannot be excluded. REMOVE would overstate a negative.

### Why `GO:0004764` is still ACCEPT

Identifying the class **strengthens** this row. The archetype demonstrably catalyses exactly
this reaction — shikimate oxidation, with NADP(+) and not NAD(+) — and the catalytic
lysine-aspartate dyad is invariant across the family [PMID:21846128]. Low turnover is a
question about biological relevance, which belongs on the process rows. The family review's
`GO:0004764` term assessment is `FAMILY_WIDE` for the same reason, naming HI0607 explicitly
as a low-rate but genuine case. No better-fitting MF term exists.

### Why `GO:0019632` is treated differently from `GO:0009423`

`GO:0019632` is defined as "The chemical reactions and pathways involving shikimate" — no
direction, no pathway commitment — and the class **does** oxidise shikimate, so it carries
none of the biosynthetic claim the chorismate row overstates. Also checked: `GO:0019632` is
not on the `rdfs:subClassOf` ancestor path of `GO:0009423`, so the previous "broad pathway
context" framing misread the relation; they are not a general/specific pair. Kept non-core
because the activity is low-turnover and the physiological substrate is unknown.

### `GO:0016491` → TOO_GENERAL

Verified ancestor of `GO:0004764` in the GO snapshot; the row's own evidence is a generic
ARBA oxidoreductase association (`ARBA:ARBA00028747`), which under the 2026-11-14 ruling
supports only the general term, so not MODIFY. `MARK_AS_OVER_ANNOTATED` said the annotation
claims too much when it claims too little.

## Knock-on changes outside this file

- `modules/bacterial_shikimate_chorismate_biosynthesis.yaml`: PP_3768 removed from the
  `aroe_shikimate_dehydrogenase` annoton's `representative_members`, on the same principle
  that already excludes PP_2608. It is still caught by the `PANTHER:PTHR21089` family
  selector, which the family review records as not scopable by subfamily.
- `interpro/panther/PTHR21089/PTHR21089-review.yaml`: SF9 recorded as an
  `affected_subfamilies` entry on the `GO:0009423` `NEEDS_PRUNING` node assessment, and a
  `proposed_action` of `ADD_IRD` at `PTN001843603` added. The previous revision's stated
  reason for omitting SF9 did not follow from its own evidence — HI0607 is in the PAINT
  UniProt GAF, does receive the term, and is an SF9 member — and SF9 is in fact the one
  affected subfamily that is safe to name, being homogeneously SDH-L.

## Open questions

- The class's real substrate. Nothing beyond shikimate and quinate has been tested on any
  SDH-L protein, so the gap is recorded as a `BIOLOGY` / `BP_DARK` knowledge gap rather than
  left as prose.
- Whether the shared genomic context of the SDH-L genes across *Pseudomonas*,
  *Corynebacterium*, *Salmonella*, *Yersinia* and *Haemophilus* would point at the branch the
  class serves. Not attempted here.
