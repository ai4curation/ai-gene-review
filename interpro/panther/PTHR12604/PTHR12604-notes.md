# PANTHER Family PTHR12604 Analysis Notes

Curator research notes supporting `PTHR12604-review.yaml`. Written by hand from the
cached evidence slice and the primary literature; this is **not** the output of a
deep-research provider, and it is deliberately not named `-deep-research-<provider>.md`.

## Family Overview

| Field | Value |
|---|---|
| Family ID | PTHR12604 |
| PANTHER name | KU AUTOANTIGEN DNA HELICASE |
| Preferred name | Ku70/Ku80 DNA end-binding family |
| InterPro parent | none (`integrated: null`) |
| Root node | PANTHER:PTN000288287 |
| Subfamilies | 5 (3 in the reviewed slice) |
| Members / taxa | 9,275 proteins across 9,080 taxa, by InterPro's own counter |
| Reference protein | UniProtKB:P12956 (human XRCC6 / Ku70) |
| Representative structure | 6TYU, Ku80 von Willebrand domain with the MRI Ku-binding motif |
| Functional coherence | MOSTLY_COHERENT |

## 1. Family definition and biochemistry

The family holds the two subunits of the eukaryotic Ku heterodimer, Ku70 (XRCC6) and Ku80
(XRCC5). The two chains preassemble into a ring whose central channel admits
double-stranded DNA; the ring threads onto a free duplex end, so binding is
sequence-independent and end-dependent rather than base-specific. Bound Ku protects the
end from resection, then recruits DNA-PKcs and the downstream ligation machinery, which is
how classical non-homologous end joining is initiated. The same end-binding property puts
Ku at native chromosome ends, where it contributes to telomere maintenance. Ku's own
binding is end-dependent rather than sequence-dependent, but GO:0042162 is not an
end-binding term: GO defines it as any molecular function by which a gene product
interacts selectively and non-covalently with a telomeric DNA repeat sequence, and files
it under sequence-specific DNA binding (QuickGO and OLS, both consulted 2026-12-17; GO's
term history dates both the definition rewrite and the new name to 2026-02-24, replacing
telomeric DNA binding; OLS serves that name under GO release 2026-07-26, which the repo's
committed GO caches predate). That distinction decides the one species the whole PAINT
dispute turns on, because *Drosophila* telomeres are HeT-A and TART retrotransposon arrays
with no telomere repeat, so the term does not follow Ku into the fly on the end-binding
argument alone.

Note the PANTHER family name is misleading. "KU AUTOANTIGEN DNA HELICASE" preserves an
early assignment of helicase activity to the Ku complex; the DNA-dependent ATPase and
helicase activity in those preparations belongs to DNA-PKcs and associated factors, not
to the Ku ring itself. The review therefore carries `preferred_name: Ku70/Ku80 DNA
end-binding family`, and no helicase or ATPase term is asserted anywhere in the PAINT
slice. A curator reading PANTHER's name alone could wrongly expect one.

Beyond DNA, Ku also binds double-stranded RNA. Depleting Ku in human cells induces
interferon and NF-kB signalling through the dsRNA sensors MDA5 and RIG-I and through
MAVS; Ku crosslinking and immunoprecipitation maps that binding predominantly to
stem-loops in primate-specific antisense Alu elements, and Ku expression tracks Alu
expansion across mammals ([PMID:40373806](https://doi.org/10.1038/s41586-025-09104-w),
according to PubMed). This is experimental, not inferred, and it is a molecular function
the PAINT slice asserts no term for.

## 2. PAINT propagation appropriateness

The InterPro API returned no InterPro2GO terms for this entry (`go_terms: null`), so
there is no InterPro2GO mapping to judge. What is under review instead is PANTHER's own
PAINT annotation set: five positive IBD assertions at the family root and five IRD loss
assertions on a single Drosophila leaf below it.

| Term | Node | Assessment | Scope |
|---|---|---|---|
| GO:0043564 Ku70:Ku80 complex | PTN000288287 | SOUND | FAMILY_WIDE |
| GO:0003690 double-stranded DNA binding | PTN000288287 | SOUND | FAMILY_WIDE |
| GO:0042162 telomeric repeat DNA binding | PTN000288287 | SOUND | UNRESOLVED |
| GO:0000723 telomere maintenance | PTN000288287 | SOUND | FAMILY_WIDE |
| GO:0006303 DSB repair via NHEJ | PTN000288287 | SOUND | FAMILY_WIDE |

All five gains sit at the root and all five are judged SOUND; four carry FAMILY_WIDE scope
and GO:0042162 is left UNRESOLVED, because its definition asks for a telomeric repeat and
PANTHER's subfamilies do not separate the one member whose telomeres have none. None is
generic in the unhelpful sense: GO:0043564 names the specific complex, GO:0042162 is a
child of DNA binding specific to telomeric sequence, and GO:0006303 is the specific
end-joining process rather than bare "DNA repair". Nothing here needs demoting to a child
term, and nothing is a whole-protein function hung on a bare domain signature, because
PTHR12604 is a family entry covering both whole subunits.

The problem in this slice is the loss assertions, not the gains. PAINT places five IRDs at
PTN000288402 (NCBITaxon:7227, *Drosophila melanogaster*) that negate the same five root
terms. The tree listing records that node as one leaf in one species and one subfamily,
Irbp (Q23976) in PTHR12604:SF2, so the five rows negate terms on a single gene rather than
on a clade. For three of the five terms that same gene, FB:FBgn0011774, is one of the root
seeds, and for telomere maintenance and NHEJ fly Ku80 (FB:FBgn0041627) is a second root
seed that sits outside the pruned node and keeps the term. Ku80 is a second *Drosophila*
member of the family, not an outsider: the tree listing records the seeds of those two
gains as resolving to leaves of this tree. The 38-protein inventory in
`PTHR12604-entries.csv` covers 3 of the 5 subfamilies against 9,275 members, so absence
from it says nothing about membership. Four are assessed LOSS_CONTRADICTED with
`paint_action: REMOVE_LOSS`. The fifth, GO:0042162, is left UNRESOLVED with no proposed
action: the term asks for binding to a telomeric repeat, *Drosophila* telomeres have none,
no fly gene seeds that particular root gain, and the one fly datum is dosage genetics, so
PAINT's exception there has a biological basis the other four lack.

## 3. Functional divergence across the family

Very little, which is why the family reads MOSTLY_COHERENT rather than HETEROGENEOUS.
The reviewed slice splits into three subfamilies:

| Subfamily | PANTHER label | Content |
|---|---|---|
| PTHR12604:SF4 | X-RAY REPAIR CROSS-COMPLEMENTING PROTEIN 5 | Ku80/XRCC5, human XRCC5 (P13010) |
| PTHR12604:SF5 | X-RAY REPAIR CROSS-COMPLEMENTING PROTEIN 6 | Human XRCC6/Ku70 (P12956) |
| PTHR12604:SF2 | X-RAY REPAIR CROSS-COMPLEMENTING PROTEIN 6 | Ku70 of mouse, budding yeast, *S. pombe*, plants and fungi |

One oddity in that table is PANTHER's own: Ku70 is split across two subfamilies carrying
the same label, with human XRCC6 (P12956) alone in SF5 while chicken (O93257) and mouse
(P23475) Ku70 sit in SF2. Alone there is true of the reviewed slice only;
`PTHR12604-tree-nodes.yaml` gives SF5 four leaves in the 19.0 tree against 103 in SF2.
Nothing in the biology separates them, so the split looks like a tree artefact rather than
a functional boundary, and it is worth knowing about before reading either label as a
clade.

The split that matters is between the two subunits of one obligate complex, not between
divergent activities. Both subunits are needed for the ring, so a term describing the ring
or the end binding it performs is properly family-wide: that is the structural reason the
four FAMILY_WIDE scopes hold. It does not reach GO:0042162, whose scope is left
UNRESOLVED, because that term asks for a telomeric repeat rather than for end binding.
There are no pseudo-enzyme members here, because there is no catalytic activity to lose.

Two caveats worth recording. First, SF5 and SF2 carry the same PANTHER label while
holding different taxonomic slices of Ku70, so a curator matching on label alone will
conflate them. Second, the dsRNA-binding and interferon-restraining arm above is a real
functional divergence in the making: Ku dosage differs about 100-fold between human and
mouse cells, and the Alu substrate is primate-specific. If a future IBD appears here for
an RNA-binding or interferon term, it should not be read as out-of-family noise, but it
must not be propagated family-wide either.

## 4. Taxonomic scope

The signature is broadly eukaryotic, 9,080 taxa by the same count, with reviewed members
spanning animals, fungi (budding and fission yeast) and plants. End-binding, NHEJ and
telomere association are reported across that range, so the family-wide scope survives the
taxonomic test on four of the five root terms rather than leaking into clades where the
pathway is absent; GO:0042162 is the exception, and it is left open rather than granted
family-wide.

*Drosophila* is what PAINT singles out, though on one leaf rather than a clade, and the
fly literature contradicts the loss on four of the five terms:

- **End joining and dsDNA binding.** RNA interference against DmKu70 or DmKu80 changes
  how P element-induced double-strand breaks are repaired, increasing both small (1-49 bp)
  and large (>=50 bp) flanking deletions, and a double knockdown with DmBLM partially
  suppresses the DmKu repair defect. The authors read this as break recognition and/or
  processing carried out by DmKu
  ([PMID:15184650](https://doi.org/10.1073/pnas.0403000101), according to PubMed). That
  both subunits are present and functional also contradicts a loss of the complex term.
- **Telomeres.** Decreasing Ku70 or Ku80 gene dosage sharply raises HeT-A and TART
  retrotransposon attachment to a broken chromosome end and terminal elongation by gene
  conversion; loss of Ku80 has the stronger effect, while lower Ku70 reduces the
  stability of terminally deficient chromosomes
  ([PMID:15781709](https://doi.org/10.1534/genetics.104.034538), according to PubMed).
  That is dosage genetics: it shows fly Ku controlling what happens at chromosome ends
  rather than bound to a telomeric repeat there, which is why the GO:0042162 row is left
  open while telomere maintenance is not.

So four of the five IRDs are not supported exceptions; they are wrong, and REMOVE_LOSS is
the right action on those. The GO:0042162 IRD is the one that may be right, and it is left
UNRESOLVED rather than removed.

## 5. Over-annotation verdict

**Sound.** PAINT's five positive assertions at PTHR12604 are appropriate for the proteins
the family matches, and the recommended action pattern for genes matching this family is
**ACCEPT** on four of them; for GO:0042162 it is ACCEPT in species whose telomeres carry a
repeat and UNDECIDED in *Drosophila*. There is no over-annotation to mark and nothing to
demote to a child entry.

The defect runs the other way: Irbp, the one leaf PAINT prunes, is **under**-annotated by
four spurious loss assertions. Recommendation to PANTHER is to remove those four IRDs at
PTN000288402, to leave the GO:0042162 one standing until the repeat question is settled,
and to touch nothing at the root.

Separately, PANTHER should be asked to retire the "DNA HELICASE" element of the family
name, which asserts an activity the complex does not have and which no annotation in the
slice supports.

## Caveats on the evidence base

- PMID:15184650 is cached under `publications/` and is quoted verbatim in the review's
  `supported_by` entries. PMID:15781709 and PMID:40373806 are **not** cached, so the rows
  and notes resting on them cite them in prose and in `references` but carry no quoted
  `supporting_text`. Caching them needs the repository's own fetcher, which cannot run in
  this environment.
- Metadata for mus309: the gene encodes the *Drosophila* Bloom's syndrome helicase
  homolog (DmBLM), **not** Ku70. Pre-2002 papers linking IRBP / Ku p70 to mus309 carry
  that misassignment, and the human XRCC5 and XRCC6 gene reviews could inherit it.
- No residue-level sites are recorded for this family. The DNA-end contacts are made by
  the composite ring rather than by a short conserved motif in either chain, so there was
  no single catalytic or binding residue to pin.
