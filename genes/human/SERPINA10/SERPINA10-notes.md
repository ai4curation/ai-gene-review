# SERPINA10 (protein Z-dependent protease inhibitor, ZPI) — curation notes

Human SERPINA10, UniProtKB:Q9UK55. Anticoagulants batch of the RGD_PATHWAY_ONTOLOGY
campaign, reviewed alongside PROZ, its obligate partner. Research by hand.

## Core function, and a cofactor requirement nothing records

[source: file:human/SERPINA10/SERPINA10-uniprot.txt "FUNCTION: Inhibits activity of the coagulation protease factor Xa in the presence of PROZ, calcium and phospholipids. Also inhibits factor XIa in the absence of cofactors."]

That first sentence is unusual for a serpin: inhibition of factor Xa needs protein Z, calcium
and an anionic phospholipid surface *together*, and the complete assembly accelerates the reaction by about 2000-fold over the serpin alone
[source: PMID:20427285 "PZ accelerates the inhibition reaction ∼2000-fold in the presence of phospholipid and Ca 2+"]. Protein Z is a catalytically dead protease whose job is to bind this inhibitor and localise
it, through its own Gla domain, to the membrane surface where factor Xa is assembled — see the PROZ review in this batch, where the two lost catalytic residues are
identified by alignment.

Nothing in **either** gene's annotations records that they are a pair. This gene carries the
inhibitor activity with no indication that it needs a cofactor; PROZ, once its propagated
protease rows are removed, carries GO:0030674 protein-macromolecule adaptor activity, with calcium ion
binding as its only other molecular function. Two genes,
one obligate mechanism, and GO can state the cofactor half of it only at the adaptor-branch level, which
the PROZ review in this batch now asserts as GO:0030674. (Correction, 2026-12-27: this previously read
"no way to state it".) Each of the two genes now carries a `proposed_new_terms` entry as well as a
`suggested_questions` entry, and the two requests differ in kind: protein Z asks for a child of a term it
already asserts, EPCR for a concept GO has no term for at all. (Correction, 2026-12-28: this sentence
previously said the matter was raised as a question on both, which stopped being true once both reviews
gained term requests.)

## The NOT row: handled slowly on purpose

`NOT|involved_in GO:0060046` regulation of acrosome reaction, IDA, PMID:11751269.

The previous batch taught me what getting a negated row wrong costs: on PLAT I read a
`NOT|located_in` row as a positive assertion and asked for the deletion of a correct and
informative annotation. So, explicitly: **this row asserts that SERPINA10 is not involved in
regulating the acrosome reaction, and that negation may well be true.** What I cannot verify
is its citation.

The reference is "A role for the human sperm glycine receptor/Cl(-) channel in the acrosome
reaction initiated by recombinant ZP3". Checking rather than assuming:

- searching its cached text for this gene under any name — SERPINA10, PZI, protein Z, serpin
  — returns **nothing at all**;
- searching this gene's UniProt record for acrosome, zona or sperm returns **nothing**.

So the paper does not mention the protein, and the protein's record has no reproductive
connection. A candidate explanation, **named as a candidate because I have not confirmed
it**: this gene's UniProt short name is `PZI` and the paper's subject is `ZP3`, which is the
kind of abbreviation collision that misroutes a citation.

The project's rules put "the abstract does not mention the gene" among the cases that
support a query at most, so: `UNDECIDED`, with a `WRONG_REFERENCE` `CHECK` at `SUSPECTED`
confidence and no removal. `UNDECIDED` rather than a confident call because I genuinely
cannot tell whether a sound negation has been mis-keyed to the wrong paper — in which case
the row is worth keeping with a corrected citation — or whether the row is spurious.

## Other rows

`GO:0007596` blood coagulation is `MODIFY`ed laterally, as on SERPIND1 and TFPI in this
batch. `GO:0097421` liver regeneration is an Ensembl ortholog transfer kept as non-core; unlike the ANXA2 rows in the
previous batch I did **not** follow it to the donor's evidence, and the reason says so rather than implying a
check I did not make. (Correction, 2026-12-28: this paragraph previously said the row was kept "without
endorsement". The reason now rests the verdict on positive plausibility instead, so the row is kept on that
ground rather than on an absence of argument against it.)
