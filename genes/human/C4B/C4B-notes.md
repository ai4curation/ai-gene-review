# C4B curation notes

Reviewed as part of the complement regulators batch (C1QC, C4B, C4BPA, CD55, CFP, SERPING1), the
second batch of gene reviews for the `complement_activation` module.

**Rows:** 52 (39 ACCEPT, 9 KEEP_AS_NON_CORE, 1 TOO_GENERAL, 2 MARK_AS_OVER_ANNOTATED, 1 REMOVE).

## What the gene is

C4B is one of the two isotypes of complement C4. Cleavage by C1s, MASP-2 or granzyme K exposes an
internal thioester
[source: PMID:8538770 "Proteolytic activation of these proteins results in a conformational change, and an internal thioester is exposed which reacts with amino or hydroxyl groups on the target surface to form amide or ester bonds, or is hydrolysed."],
and the isotype decides the chemistry: C4B uses a two-step mechanism through His1106 and forms
ester bonds with carbohydrate, where C4A forms amide bonds with protein antigens
[source: file:human/C4B/C4B-uniprot.txt "Complement C4b-B isotype catalyzes the transacylation of the thioester carbonyl group to form ester bonds with carbohydrate antigens, while C4b-A isotype is responsible for effective binding to form amide bonds with immune aggregates or protein antigens"].
One residue accounts for most of it
[source: PMID:2395880 "the single substitution of aspartic acid for histidine at position 1106 largely accounted for the change in functional activity and nature of the chemical bond formed (ester vs. amide)"],
and the isotype difference is measurable in haemolysis
[source: PMID:2395880 "The C4B isotype of the fourth component of human complement (C4) displays 3- to 4-fold greater hemolytic activity than does its other isotype C4A."].
Attached C4b opsonises the surface and recruits C2
[source: file:human/C4B/C4B-uniprot.txt "It then recruits the serine protease complement C2b to form the C3 and C5 convertases, which cleave and activate C3 and C5, respectively, the next components of the complement pathways"].

## Decisions worth flagging

**Two terms were considered as NEW and both were withdrawn.** `GO:0006958` complement activation,
classical pathway looked like a clear gap: C1QA, C1R, C1S and C2 carry it and neither C4 gene does,
while C4B carries the parent `GO:0006956` and the granzyme-K sibling `GO:0160257`. The GO-CAM check
settles it the other way. The production model of the classical pathway (`gocams/67c10cc400005671`)
includes the C4b chain and gives it antigen binding with `GO:0008228` opsonization at the symbiont
cell surface, models C3b identically, and places `GO:0006958` on the C1q complex node. C3, the
other internal-thioester opsonin and the right same-role comparator, likewise carries only
`GO:0006956` in GOA. The first comparator set was the proteases and the recognition complex, which
is a different role; comparing like with like shows a convention, not an oversight. `GO:0005601`
classical-complement-pathway C3/C5 convertase complex was withdrawn too: it has 30 annotations, all
rodent ISO/ISS, none in human, and the production model represents the convertase through C2b's
protease activity rather than as a complex. Both are raised as suggested questions instead.

**`GO:0004866` endopeptidase inhibitor activity is removed.** It is an InterPro mapping from the
alpha-2-macroglobulin-family domains. C4 shares the thioester and the fold with A2M but not the
protease-trapping function: the thioester bonds C4b to a surface. The completed C5 review removes
the identical row for the same reason.

**`GO:0030246` carbohydrate binding is kept as non-core with a term-fit query.** What the evidence
shows is covalent ester-bond formation with carbohydrate, not non-covalent binding. The
specificity is real and is what distinguishes the isotype, so the row is retained rather than
removed, and whether GO:0030246 is the right term is raised as a suggested question.

**`GO:0006954` inflammatory response is marked over-annotated** on UniProt's own caution
[source: file:human/C4B/C4B-uniprot.txt "Was reported to act as a mediator of local inflammatory process; however these effects were probably due to contamination with C3a and/C5a anaphylatoxins in biological assays."],
and `GO:0032490` detection of a molecule of bacterial origin likewise: C4b ends up on bacteria but
does not detect them, and the deposition result is kept through the opsonization and
symbiont-cell-surface rows.

## Not done

No provider deep research exists for this gene and none could be generated in this environment.
The schizophrenia synaptic-pruning literature (PMID:26814963) is cited for the synapse rows but
was not reviewed in depth; C4 copy number and its neuronal role would deserve their own pass.

## Provenance

Every `supporting_text` in the review is a verbatim quote from the cited source, checked with
`uv run python -m ai_gene_review.validation.quote_check` (516 quotes verified across the batch, 0
not found). Term identifiers were checked against QuickGO; no PANTHER family or PTN identifier is
asserted anywhere in this review. `just paint-losses` was not run for this batch because no IBA row
is overruled: the only IBA rows left unresolved are the C1QC synaptic sub-location rows, which
carry `propagation_review` with `root_cause: UNRESOLVED`.
