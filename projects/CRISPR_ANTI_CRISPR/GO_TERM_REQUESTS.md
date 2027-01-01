---
title: "Draft GO term requests from the CRISPR-Cas and anti-CRISPR reviews"
autolink_gene_symbols: false
---

# Draft GO term requests from the CRISPR-Cas and anti-CRISPR reviews

Part of the [CRISPR-Cas immunity and anti-CRISPR counter-defence project](../CRISPR_ANTI_CRISPR.md) and the
[Anti-CRISPR project](../ANTI_CRISPR.md). The paired host and suppression modules validate and all of their
UniProt groundings now have gene reviews, but the reviews had to draft ontology terms for mechanistic
activities GO does not represent. This page consolidates those drafts into one request per concept, filling
the go-ontology new-term-request template. **None has been filed.** Tracking issue: ai-gene-review#3966.

## Why consolidation was needed

`export_proposed_terms.py` finds **30 `proposed_new_terms` entries across 28 reviews** in this cohort,
covering **12 distinct concepts**. Most of the duplication is benign — nine subunit reviews ask for the same
complex term — but filing 30 drafts would have put three kinds of defect in front of GO curators:

| Defect | Where | Resolved by |
|---|---|---|
| Two drafts of the same term with **contradictory definitions** | `CRISPR-Cas surveillance complex inhibitor activity` (one includes inhibitors of the recruited nuclease, one excludes them) | adopting the narrow scope, with reasons |
| **No proposed parent at all** | 4 drafts: surveillance complex inhibitor (one of two), CRISPR RNA binding anti-CRISPR activity, protospacer integrase, protospacer length determination | parent supplied, or the choice named as unsettled |
| A **justification that does not survive checking** | `protospacer integrase activity` rejects `GO:0008907` as superfamily-scoped; the term is defined fold-agnostically and is usable for Cas1 today | request reframed as a refinement, correction recorded |

Every GO id, ChEBI id, Rhea id and Complex Portal accession on these pages was checked against QuickGO, OLS,
the UniProt REST API or the Complex Portal web service on **2026-12-22**. Nothing is cited from memory.

## The requests

| Proposed GO term | Aspect | Parent | External hooks | Drafts | State |
|---|---|---|---|---:|---|
| [CRISPR RNA-guided surveillance complex](go_term_requests/crispr-rna-guided-surveillance-complex.md) | CC | GO:1990904 | ComplexPortal:CPX-1005; CHEBI:134528 | 9 | ready |
| [guide RNA-directed nucleic acid target recognition activity](go_term_requests/guide-rna-directed-target-recognition.md) | MF | GO:0003676 | — | 2 | ready, label to harmonise |
| [guide RNA-dependent nucleic acid endonuclease activity](go_term_requests/guide-rna-dependent-endonuclease.md) | MF | GO:0004519 | — | 4 | ready, label to harmonise |
| [cyclic oligoadenylate synthase activity](go_term_requests/cyclic-oligoadenylate-synthase.md) | MF | GO:0016779 | RHEA:58276, RHEA:58280; EC:2.7.7.-; CHEBI:142456/142457 | 2 | ready |
| [cyclic oligoadenylate binding](go_term_requests/cyclic-oligoadenylate-binding.md) | MF | GO:0030551 | CHEBI:142456/142457 | 2 | ready, + ChEBI request |
| [cyclic oligoadenylate ring nuclease activity](go_term_requests/cyclic-oligoadenylate-ring-nuclease.md) | MF | GO:0004521 (branch unsettled) | RHEA:58012; CHEBI:142457/142458 | 1 | ready, + UniProt request |
| [CRISPR-Cas surveillance complex inhibitor activity](go_term_requests/crispr-cas-surveillance-complex-inhibitor.md) | MF | GO:0140678 | — | 2 | ready, definitions reconciled |
| [nucleic acid mimicry-based competitive inhibitor activity](go_term_requests/nucleic-acid-mimicry-competitive-inhibitor.md) | MF | GO:0140678 | — | 3 | ready |
| [CRISPR RNA binding](go_term_requests/crispr-rna-binding.md) | MF | GO:0003723 | CHEBI:134528 | 1 | restructured from the AcrF8 draft |
| [defense response to virus by growth arrest](go_term_requests/defense-response-to-virus-by-growth-arrest.md) | BP | GO:0051607 | — | 2 | ready, relabelled |
| [protospacer integrase activity](go_term_requests/protospacer-integrase.md) | MF | GO:0008907 | — | 1 | reframed as a refinement |
| [protospacer length determination activity](go_term_requests/protospacer-length-determination.md) | MF | unsettled | — | 1 | needs reframing |

Ten of the twelve are ready to file as written. Two are not, and saying so is the point of the page: the
length-determination request may not be a molecular function at all, and the integrase request is a
refinement of an existing usable term rather than a gap.

## Changes made in review

Six corrections, two of which would have cost something if the pages had reached GO as written.

- **The surveillance-complex definition was scoped to type I** while the request asks to group Cascade, Csy,
  Csm and Cmr. Type III effectors read no PAM and recruit no *trans*-acting nuclease, so as written the new
  class would have been scoped to type I and the Csm/Cmr subunits would still have had nowhere to go —
  defeating the point of filing one grouping term instead of nine. The subtype mechanics moved to a
  definition comment, with PMID:27105119 for the type III side.
- **The `ygbT` GOA enumeration was incomplete.** `GO:0008821` crossover junction DNA endonuclease activity
  and `GO:0017108` 5'-flap endonuclease activity, both IDA, were omitted from a list presented as the
  checked set, and restoring them dropped `GO:0046872` metal ion binding (IEA) from the same sentence. All
  three are now listed — the list is checked line by line against `ygbT-goa.tsv`, which is the premise the
  page rests on — and the argument is rebuilt on what the `genes/ECOLI/ygbT` review already established
  about the two IDA rows: they are the integrase active site assayed on surrogate branch-point substrates,
  not separate chemistries, which makes the case for a dedicated term stronger rather than weaker.
  `GO:0046872` is a cofactor term and is mildly favourable, since the transesterification is
  metal-dependent. The follow-up is restated as a `NEW` row added alongside the nuclease rows, not a term
  swap.
- **The dormancy label was written from the phage's point of view** and is now
  `defense response to virus by growth arrest`, with the dormancy wording kept as an EXACT synonym.
- **The ring-nuclease definition described one cleavage** where RHEA:58012 gives two di-adenylates from one
  cA4 ring, i.e. two transesterifications; and whether cA4 counts as "RNA" for `GO:0004521` is now named as
  the weakest link in that parentage, since the companion cOA binding request puts the same molecule in the
  cyclic-nucleotide branch.
- **The class 1 subunit claim understated itself.** Two of the five subunits (Q02MM1, Q02MM2) carry no
  RNA-binding term at all and `GO:0003727` is on none of them, which is a stronger argument than the one
  originally made.
- **"Cyclic oligoadenylate synthase" is an `AltName`,** not the `RecName` (which is the ssDNase), and the
  Rhea evidence differs between the carrying entries — `ECO:0000269` on A0A0A7HFE1 and E6LHV7,
  `ECO:0000305` on Q53W19. Both are now stated rather than glossed.

## Decisions taken while consolidating

**One term, not nine, for the surveillance complex.** The five *E. coli* type I-E drafts and the four
*P. aeruginosa* type I-F drafts are identical except for a closing sentence giving their own system's
stoichiometry. That sentence moves to a composition table on the request page, which is what the Csy drafts
already said they intended ("so that the two systems ask for one term rather than two"). Subtype children
(Cascade, Csy, Csm, Cmr) are deliberately deferred.

**The recognition/cleavage pair stays a pair.** `guide RNA-directed nucleic acid target recognition activity`
and `guide RNA-dependent nucleic acid endonuclease activity` are not merged, because the two dissociate in
both directions — dCas9 and Cas13a HEPN mutants retain recognition and lose cleavage, and AcrIIC1 does the
same thing pharmacologically. They do, however, need **one modifier**: the drafts use "directed" for one and
"dependent" for the other, and their proposed children disagree with each other in the same way. GO's
nomenclature preference should settle it; this project has no basis for choosing.

**The anti-CRISPR requests are mechanism terms, not an "anti-CRISPR activity" grouping term.** `GO:0098672`
already groups these proteins as a process. On the function side the useful distinctions are *what* is
inhibited (the surveillance complex, versus a recruited Cas3, which `GO:0140311` and `GO:0140721` already
serve) and *how* (nucleic acid mimicry, crRNA occlusion, ring nuclease). So the AcrF8 draft, whose label
bundled a ligand with an activity, is split: the inhibition is the surveillance-complex term, and the
mechanism becomes a plain `CRISPR RNA binding` ligand term that also serves every Cas5/Cas7/Cas6 subunit.

**`GO:0030551`'s definition should be fixed alongside the cOA binding request.** The drafts argue correctly
that a cyclic oligoadenylate does not satisfy "a nucleotide in which the phosphate group is in diester
linkage to two positions on the sugar residue", since each phosphate bridges two different riboses. But
`GO:0035438` cyclic-di-GMP binding is *already* a descendant of `GO:0030551` with exactly the same mismatch
(verified against QuickGO). So the parent is right and the parent's definition text is what is wrong; the
request should carry that as a definition change rather than argue for a different placement.

## Requests to other resources

These are not GO requests and should go to the resource named.

- **ChEBI — no grouping class for cyclic oligoadenylate.** ChEBI has CHEBI:142457 cyclic tetraadenylate(4-)
  and CHEBI:142456 cyclic hexaadenylate(6-) but nothing covering cA3–cA6, so the binding, synthase and ring
  nuclease terms cannot carry a single clean `has_primary_input` xref of the kind `GO:0035438` has.
- **UniProt — Q8QL27 is still "Uncharacterized protein 114".** PMID:31942067 establishes SIRV1 gp29 ring
  nuclease activity; the entry carries no name, EC number or Rhea reaction, so rhea2go cannot reach the viral
  AcrIII-1 case even once the GO term exists.
- **UniProt — Cas2's endoribonuclease name (P45956).** It rests on archaeal homologues with no assay on the
  *E. coli* protein and, by UniProt's own account, is not required for acquisition. GOA carries no nuclease
  row for P45956 today, so nothing propagates yet.

## Rhea and rhea2go: where a term would pay for itself immediately

Three reactions in this set already exist in Rhea, are curated on reviewed UniProt entries, and have **no GO
term**, so each sits in the `E_noec` tier of this repository's Rhea completeness analysis
(`projects/RHEA/completeness/unmapped_candidates.tsv`). Creating the GO terms with these xrefs delivers the
annotations through rhea2go with no further work at UniProt.

| Rhea | Equation (from UniProt `CC CATALYTIC ACTIVITY`) | Entries | Would gain |
|---|---|---:|---|
| RHEA:58276 | 6 ATP = cyclic hexaadenylate + 6 diphosphate | 2 | cyclic oligoadenylate synthase activity |
| RHEA:58280 | 4 ATP = cyclic tetraadenylate + 4 diphosphate | 1 | cyclic oligoadenylate synthase activity |
| RHEA:58012 | cyclic tetraadenylate = 2 5'-hydroxy-diadenylate 2',3'-cyclic phosphate | 2 | cyclic oligoadenylate ring nuclease activity |

The carrying entries are A0A0A7HFE1 and E6LHV7 (Cas10, RHEA:58276), Q53W19 (Cas10, RHEA:58280), and Q97YD2
and Q7LYJ6 (ring nucleases Crn1/Crn2, RHEA:58012). A0A0A7HFE1 and Q53W19 are two of the genes reviewed here.
The Rhea website was unreachable at the time of checking (Cloudflare challenge), so the equations above come
from UniProt and from the local completeness table, not from Rhea directly.

## Open questions carried forward from the reviews and modules

The host module records four `ONTOLOGY` knowledge gaps, all of which are now answered by a request on this
page (guide-dependent recognition; cOA synthesis and binding; the surveillance complex; spacer-length
determination). The remaining open items are not ontology gaps and stay where they are:

- **Biological** (from `modules/anti_crispr_suppression.yaml`, all `BIOLOGY`/`OPEN`): when native SIRV1 gp29
  ring-nuclease expression actually provides a selective counter-defence benefit; how broadly characterised
  Acrs inhibit natural effector orthologues across their mobile-element host ranges; how local
  transcriptional and translational controls tune inhibitor production. These need experiments, not terms.
- **Structural asymmetries read as biology, not gaps** (from the project page): nothing characterised attacks
  adaptation, and Cas3 sequestration has no class 2 counterpart because recognition and destruction share a
  protein there. Both are predictions the modules make deliberately.
- **Curation follow-ups in this repository** (not knowledge gaps, per `CLAUDE.md`):
  - ~~`genes/9CAUD/DMS3-30` and `genes/9CAUD/JBD30_035` should carry the reconciled inhibitor definition, and
    JBD30_035's draft needs its missing parent.~~ **Done 2026-12-30**: both reviews carry the reconciled
    definition verbatim and `GO:0140678` as the parent, each recording in its `justification` which side of
    the conflict it drafted and why the dropped scope needs no term.
  - `genes/BPZF4/AcrF8`'s bundled draft should become the two annotations, if GO accepts the split.
  - ~~`genes/ECOLI/ygbT` should carry `GO:0008907` as a `NEW` row while the refinement request is open —
    **alongside** its existing nuclease rows, not instead of them.~~ **Done 2026-12-30**: added as a `NEW`
    IDA row on PMID:25707795 beside the nuclease rows, which were not touched, with the participation and
    comparator checks stated in `reason`; the draft gained `GO:0008907` as its `proposed_parent`, and the
    review's `core_functions.molecular_function` moved from `GO:0004520` to `GO:0008907`, since the core
    function as written is strand transfer and `GO:0004520` was held there only as the partial statement the
    mistaken parentage argument forced. The review's own `GO:0008821`/`GO:0017108` adjudication and its
    active-site-mutant experiment still set the terms on which the rows would later be consolidated, and
    nothing here pre-empts that. ~~**Left open:** the Cas1 annoton in
    `modules/crispr_cas_adaptive_immunity.yaml` still types the activity as `GO:0004520`, which is a
    module-slice change.~~ **Done 2027-01-01**: the `cas1_integrase` annoton's realised `function` is now
    `GO:0008907`, with the cleave-and-join reasoning carried on the annoton and the two PMID:25707795
    active-site quotes added. `GO:0004520` stays as the participant's `required_function`, since that is
    the annotation Cas1-family members carry today and a selector has to be satisfiable; the two slots are
    allowed to differ and routinely do elsewhere in `modules/`.
  - The recognition/endonuclease pair's modifier should be made consistent across `genes/STRP1/cas9`,
    `genes/NEIM8/cas9`, both `cas12a` and both `cas13a` reviews once GO settles the label.
  - This page is not yet linked from `projects/CRISPR_ANTI_CRISPR.md` or `projects/ANTI_CRISPR.md`; both are
    held open by another PR, so the link is a separate status change.

## Not included

`genes/ECOLX/SNIPE` drafts two further defence terms (`SNIPE defense system`, `antiviral defense by targeting
viral nucleic acid`) that mention CRISPR only as a contrast class. They belong to the prokaryotic-defence
work, not to this cohort, and are left for
[PROKARYOTIC_IMMUNITY_TERM_PREDICTION](../PROKARYOTIC_IMMUNITY_TERM_PREDICTION.md). The second of them
overlaps the dormancy request's scope question and should be considered with it.
