---
title: "GO term request: protospacer integrase activity"
autolink_gene_symbols: false
---

# GO new term request (draft): protospacer integrase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** From one draft
(`genes/ECOLI/ygbT`, Cas1). **The draft's parentage argument does not survive checking and is corrected
here** — see *Correction to the drafted justification*.

- **Label:** protospacer integrase activity
- **Aspect:** molecular_function
- **Definition:** Catalysis of the integration of a double-stranded protospacer DNA fragment into a CRISPR
  array, by concerted transesterification in which the 3'-hydroxyl ends of the protospacer attack
  phosphodiester bonds at the boundaries of a CRISPR repeat, cleaving the target strands and covalently
  joining the protospacer ends to the resulting repeat 5'-phosphates. Requires a divalent metal cation.
- **Definition references:** PMID:25707795, PMID:26284603
- **Parent(s) (is_a):** GO:0008907 integrase activity
- **Synonyms:** spacer integrase activity (EXACT); CRISPR spacer acquisition integrase activity (EXACT)
- **Cross-references:** none
- **Example gene products:** UniProtKB:Q46896 (Cas1 / YgbT, *Escherichia coli* K-12), with
  UniProtKB:P45956 (Cas2 / YgbF) carrying it as `contributes_to` in the Cas1–Cas2 assembly

## Why the term is needed

Spacer acquisition is the stage of the CRISPR cycle that makes the system adaptive, and the chemistry Cas1
performs is strand transfer: a concerted cleave-and-join, of which joining is the half that distinguishes
integration from degradation and the half the in vitro assays actually measure. The term currently used in
the review's core functions, `GO:0004520` DNA endonuclease activity, captures only the cleavage. A dedicated
term would also give the disintegration activity, the active-site mutant phenotypes and the Cas1–Cas2
molecular-ruler behaviour a single function to attach to.

## Correction to the drafted justification

The draft rejects `GO:0008907` integrase activity on the grounds that it is "scoped to phage and retroviral
integrases, and Cas1 is explicitly not a member of that superfamily — it lacks the RNase H fold — so it would
be a wrong-family assertion rather than a parent."

Checked against QuickGO on 2026-12-22, that is not what the term says. `GO:0008907` is defined as "Catalysis
of the integration of one DNA segment into another", which is fold-agnostic, and the superfamily-specific
concepts are its *children* (`GO:0044823` retroviral integrase activity, `GO:0009009` site-specific
recombinase activity), both by `is_a`. So:

- `GO:0008907` is the correct parent for this request, not a term to avoid.
- `GO:0008907` is **already usable for Cas1 today**, and GOA carries no such row for Q46896. The complete
  molecular-function set in `genes/ECOLI/ygbT/ygbT-goa.tsv` is `GO:0003676` (IEA), `GO:0004519` (IBA, IEA),
  `GO:0004520` (IEA), `GO:0005515` (IPI), `GO:0008821` crossover junction DNA endonuclease activity (IDA),
  `GO:0017108` 5'-flap endonuclease activity (IDA), `GO:0042802` (IPI), `GO:0042803` (IDA) and `GO:0046872`
  metal ion binding (IEA) — the last a cofactor term rather than a strand-processing chemistry, and if
  anything mildly favourable to this request, since the transesterification defined above is
  metal-dependent. The new term is therefore a refinement request, not a cannot-express-it-at-all gap, and
  that is a weaker but cleaner case to put to GO.
- **The two IDA rows do not weaken the request; read with the review, they sharpen it.** `GO:0008821` and
  `GO:0017108` are the best-evidenced function rows on the entry — IDA, where the generic nuclease terms are
  IEA — so at face value they look like GOA already recording specific strand-processing chemistry, which
  would make "GO has only a generic cleavage term" an overstatement. The `genes/ECOLI/ygbT` review has
  already adjudicated them, and its conclusion is the opposite: both are *the integrase active site assayed
  on a surrogate branch-point substrate*, not separate resolvase or flap functions. It keeps `GO:0008821` as
  `KEEP_AS_NON_CORE` ("the integrase active site acting on a surrogate branch-point substrate in vitro")
  and `MODIFY`s `GO:0017108` to `GO:0004520`, because `GO:0017108`'s definition excludes other DNA
  structures and claims an Okazaki role, and the same figures show cleavage of junctions, 3'-flaps, splayed
  arms and forks. So the three existing terms are one activity described three partial ways, which is a
  better argument for a dedicated term than the draft's, not a worse one.
- **What none of them expresses is the joining half.** A crossover-junction or flap endonuclease term says
  which bond is cut; it does not say that the protospacer 3'-OH ends are covalently joined to the repeat
  5'-phosphates. That is the gap to put to GO, and PMID:26284603 is the reason the two halves cannot be
  annotated separately: [source: PMID:26284603 "Many integrases process the ends of the integrated DNA using a nuclease activity, which occurs at the same active site as the integrase activity."]

## Curation follow-up, and what it has to clear

**Done 2026-12-30.** `genes/ECOLI/ygbT` now carries `GO:0008907` as a `NEW` row (IDA, PMID:25707795) beside
its nuclease rows, the draft above has `GO:0008907` as its `proposed_parent`, and the review's own
justification no longer claims the term is superfamily-scoped. Two further things changed with it: the
`GO:0004520` `ACCEPT` row's reason said "the joining half has no GO term", which is no longer true and now
points at the new row; and `core_functions.molecular_function` moved from `GO:0004520` to `GO:0008907`,
because the core function as written is strand transfer and `GO:0004520` was being held there only as the
"true but partial statement" the mistaken parentage argument forced. The existing nuclease rows were not
touched.

**Done 2027-01-01.** The module slice followed. The `cas1_integrase` annoton in
`modules/crispr_cas_adaptive_immunity.yaml` now types its realised `function` as `GO:0008907`, with the
reasoning carried on the annoton: integration is one concerted cleave-and-join transesterification, and
the joining half is what separates it from degradation. `GO:0004520` stays as the participant's
`required_function`, because that is the annotation Cas1-family members actually carry today and the
selector has to be satisfiable — the two slots are allowed to differ, and elsewhere in `modules/` they
routinely do. The annoton's evidence gained the two active-site quotes from PMID:25707795 that assign the
chemistry to Cas1 and not to Cas2, and its `file:` citation of the gene review was rewritten, since it
still described the superseded reading. The Cas2 annoton was not touched: its adaptor typing
(`GO:0030674`) was never in question.

The change surfaces one thing worth stating rather than smoothing over. `just validate-modules` now warns
`FUNCTION_UNREVIEWED` for the second exemplar, `UniProtKB:Q02ML7` (PA14 *cas1*): nothing supports
`GO:0008907` for it, because `genes/PSEAB/cas1` keeps `GO:0004520` as its core molecular function even
though that review's own core-function description already describes the joining of a captured protospacer
into the array. The asymmetry is real and not a typing error here. The *E. coli* case rests on a direct
integration assay with an active-site mutant series; the PA14 case rests on PMID:26586803 showing that
substituting a conserved metal-coordinating residue abolishes adaptation *in vivo*, which is necessity
rather than a demonstrated strand transfer. **Outstanding:** whether `genes/PSEAB/cas1` should carry
`GO:0008907` — as a `NEW` row with its own evidence, or by inference from the *E. coli* work — is a
gene-review question for that review, and it needs the PA14 papers read rather than the *E. coli* verdict
copied across.

The earlier wording here — that the Cas1 review "should be revisited to use `GO:0008907` rather than resting
on `GO:0004520`" — was wrong in two ways, and both matter for whoever picks it up.

- **It is a `NEW` row, not a term swap.** GOA carries no `GO:0008907` row for Q46896, so this falls under
  `CLAUDE.md`'s discipline for a proposed annotation. The participation test is passed and should be stated
  rather than implied: Cas1 performs the strand transfer itself, PMID:25707795 — [source: PMID:25707795 "the purified Cas1-Cas2 complex integrates oligonucleotide DNA substrates into acceptor DNA"] — so this is not a
  substrate-of-the-process case. The comparator check is favourable too: the existing `GO:0008907` children
  recorded above (`GO:0044823` retroviral integrase activity, `GO:0009009` site-specific recombinase
  activity) sit on the enzymes that catalyse the strand transfer, which is the role Cas1 occupies, not on
  the DNA that is moved.
- **"Rather than" overstates what should change.** The review's own position is that the nuclease rows
  record real, directly demonstrated cleavage, and it keeps them — demoted and generalised, not discarded.
  A `GO:0008907` row goes in alongside them. Whether they should eventually be consolidated into the one
  activity is an empirical question the review already frames as an experiment: assay Cas1 on a junction, a
  5'-flap and a half-site intermediate across the E141A/H208A/D221A active-site series, and "if every
  activity requires the same residues and a 3'-OH nucleophile at the branch point, the three GO terms
  describe one activity and should be consolidated". That is not something to pre-empt by rewriting the
  rows now.

## References

- PMID:25707795 — [source: PMID:25707795 "the purified Cas1-Cas2 complex integrates oligonucleotide DNA substrates into acceptor DNA to yield products similar to those generated by retroviral integrases and transposases"]; [source: PMID:25707795 "CRISPR spacer integration shares mechanistic similarities with retroviral integration and DNA transposition"]
- PMID:26284603 — [source: PMID:26284603 "the 3′-end of one strand of the incoming DNA is joined to the end of the CRISPR repeat in a trans-esterification (TES) reaction"]; [source: PMID:26284603 "Many integrases process the ends of the integrated DNA using a nuclease activity, which occurs at the same active site as the integrase activity"]

## Drafted in

`genes/ECOLI/ygbT`, as `protospacer integrase activity` with no proposed parent.
