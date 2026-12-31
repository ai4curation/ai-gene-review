---
title: "Draft recommendations for complex assembly annotation"
---

# Draft recommendations

[Project page](../PROTEIN_COMPLEX_ASSEMBLY.md) · [Mining report](REPORT.md)

These are proposals for discussion. No GO group has agreed them. "PC-n" refers to the draft [GO Consortium Decision Records](https://github.com/geneontology/go-cdr/tree/main/records/PC), which are AI-drafted and not reviewed by curators. Tracker issues are cited by number.

## Proposed rule

**Annotate a gene product to complex assembly when the evidence shows what it does to other parts of the complex.** Requirement for the finished complex is not enough.

| Situation | Annotate | Do not annotate | Basis |
|---|---|---|---|
| **1. Assembly factor or assembly chaperone**, absent from the finished complex | The specific assembly term, or `GO:0051131` for a chaperone, with `has_output` naming the complex; its own molecular function | `part_of` the finished complex; the complex's activity | PC-10; definition of `GO:0051131` |
| **2. Subunit; the complex is lost, reduced or unstable without it** | `part_of` the complex; `GO:0140378` protein complex scaffold activity if it is shown to hold the complex together | Assembly of its own complex | PC-11; go-annotation 2149 and 2213 |
| **3. Subunit shown to recruit, load, nucleate or position identified parts** | The assembly term as well as membership | | PC-11 |
| **4. Chaperone that folds or stabilises one subunit before it joins** | Folding or stabilization, with the client as `has_input`; its chaperone or adaptor function | Assembly of every complex the client later enters | Not covered by the CDRs |
| **5. Material supplied**, such as a histone in a deposition assay | Membership | Assembly on evidence of deposition alone | PC-11 by extension |
| **6. Oligomerization**, protein is itself the oligomer | The complex term if it is a physiological unit; otherwise nothing | `GO:0051259` and its descendants | PC-12; go-annotation 2521 |
| **7. Oligomerization**, protein assembles others | As row 1 | | PC-10; PC-12 |

Row 5 depends on the assay. A labelled histone deposited by a chaperone identifies the cargo. A histone-fold interface that positions other histones during tetramer or octamer formation is a candidate for row 3. The distinction also applies to thyroglobulin, whose scaffold positions the reacting residues. Assess each nucleosome paper for evidence of partner positioning before changing any of the 37 experimental rows.

### Evidence that separates rows 2 and 3

Supports row 3:

- Partial complexes form without the protein, and a named part is missing.
- New protein enters first and the named part follows.
- A separation-of-function mutant stays in the complex and fails to bring in the part.
- Purified protein drives assembly of the other parts.

Does not support row 3 alone:

- Knockout, knockdown or patient variants with less complex.
- Reduced co-purification of all subunits.
- A structure showing that the protein contacts many subunits.

Direct contact matters when claiming recruitment. If loss of A reduces B but A does not touch B, the effect may pass through a third subunit, and the claim should stay open. Tra1 and the SAGA deubiquitinase module are an example.

### Examples

| Example | Verdict |
|---|---|
| NDUFAF2, complex I assembly, IMP (PMID:16200211): binds an 830 kDa intermediate and is absent from the holoenzyme | Row 1, annotate |
| AP180 (Snap91), clathrin coat assembly (PMID:11102472): cross-links triskelia and assembles clathrin in vitro | Row 3, annotate |
| Atxn7, SAGA complex assembly, IMP (PMID:24493646): SAGA loses modules in the mutant | Row 2, do not annotate |
| tti2 and SAGA or NuA4 assembly (PMID:31748520): TTT matures Tra1 and Tra2 | Row 4, annotate folding |
| tra2 and NuA4 assembly (PMID:31748520): every NuA4 subunit drops | Row 2, annotate scaffold activity |
| tra1 and SAGA complex assembly (PMID:31748520): the deubiquitinase module follows Tra1 | Between rows 2 and 3, leave unannotated and ask |

## Where the CDRs are silent or conflict

1. **Folding compared with assembly.** PC-10 sends "chaperones of complexes" to assembly terms and does not say what to do when the chaperone acts on a single client. Row 4 fills this gap. The proposed guideline in go-ontology 33154 uses Hsp90 and TTT as its positive example for SAGA assembly. That example should be replaced, because PomBase considered it and chose folding.
2. **Choice of term.** PC-10 and PC-12 recommend `GO:0065003` or a specific child with `has_output`, and do not mention `GO:0051131`. That term's definition already excludes subunits.
3. **Definitions that describe self-assembly.** PC-11 reconciles go-annotation 2149 and 3002 with one test. The preinitiation complex terms were redefined in 2023 as complexes that self-assemble by "sequential recruitment of the general initiation factors". Under that definition the recruited factors qualify, so the answer depends on the term as well as on the evidence.
4. **Propagated rows.** PC-11 lists only IMP. There are 1,450 own-complex rows from IBA, electronic, and sequence or ortholog evidence. They need a stated treatment: review the source row first, then the PAINT node or mapping.
5. **Fallback qualifier.** PC-11 allows a knockout result to be kept as `acts_upstream_of_or_within`. This repository ignores that qualifier when judging a term, so the fallback cannot justify keeping a row here.
6. **Nucleating platforms and ordered RNA binding.** Inflammasome sensors and primary ribosomal proteins act on later parts and are also permanent members. They fit row 3 when the evidence is specific. The CDRs give no example of either.
7. **Meaning of `has_output`.** PC-10 expects it on assemblers. In practice 27 of 52 uses are on members of the complex. It records what is built and says nothing about the role of the gene.

## Proposals

### For the CDRs

- Add row 4 to PC-10, with TTT and Tra1 as the worked example, and mention `GO:0051131`.
- Add the two evidence lists to PC-11, with one example of each kind.
- Extend PC-11 to propagated rows.

### For the ontology

- **`GO:0036285` SAGA complex assembly.** Whether SAGA assembly is a real process does not settle whether the term is needed. The questions are who would carry it, and whether `GO:0065003` with `has_output(GO:0000124)` would say the same. Under the proposed rule Atxn7 leaves. PMID:31748520 adds nobody. Taf10 stays only on partner-directed evidence from other papers. If Taf10 is not accepted, the term has no supported annotation and merging it into `GO:0065003` is reasonable. If it is kept, its definition needs correcting, because it requires Spt8 or a homolog, which animals lack.
- **`GO:0065003`.** Add a comment stating the rule, so that curators and agents can cite it from the term.
- **Precomposed assembly terms.** Before creating or retaining one, name at least one gene product that fits row 1 or row 3.

### For annotation groups

- Start with own-complex rows by IMP or IGI: 316 rows, listed in `data/own_complex_experimental.tsv`. Expect to keep about a third or more.
- Reopen the review begun in go-annotation 2213, or open a successor.

### For this repository

- **Tighten the participation test.** "Contributing the structure" should not by itself admit a subunit to the assembly of its own complex. This needs a maintainer decision, because it would change reviews already merged.
- After that decision, revisit the four complex I `NEW` rows first, then the kept complex I and dynein arm rows. Row 3 may still justify some of them.
- Consider a validation warning when a `NEW` assembly row names a complex the gene is `part_of`.

## Questions for the maintainers

1. Is row 2 the rule GO wants, given that core complex I subunits, yeast SGF73 and the TAFs carry assembly terms today?
2. Should row 3 require direct contact with the recruited part?
3. Should row 4 allow an assembly term when the chaperone stays bound until the client is handed to its partners?
