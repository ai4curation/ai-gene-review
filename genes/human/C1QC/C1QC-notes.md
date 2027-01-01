# C1QC curation notes

Reviewed as part of the complement regulators batch (C1QC, C4B, C4BPA, CD55, CFP, SERPING1), the
second batch of gene reviews for the `complement_activation` module.

**Rows:** 69 (46 ACCEPT, 12 KEEP_AS_NON_CORE, 1 TOO_GENERAL, 7 UNDECIDED, 3 REMOVE).

## What the gene is

C1QC is the C chain of complement C1q, the recognition subunit of C1. Three C1QA, three C1QB
and three C1QC chains make six collagen-like triple helices, each capped by a globular head
built from the C-terminal halves of one A, one B and one C chain
[source: file:human/C1QC/C1QC-uniprot.txt "The C1Q subcomplex is composed 18 subunits: 3 chains of C1QA, C1QB, and C1QC trimerize to form 6 collagen-like triple helices"].
C1q plus the C1r2C1s2 protease tetramer is C1
[source: PMID:34155115 "The C1 complex (C1qr2s2) consists of the large recognition protein C1q and a heterotetramer of proteases C1r and C1s (C1r2s2)."],
and the C-chain stem contributes a specific contact to the proteases
[source: PMID:23650384 "demonstrates that LysB61 and LysC58 each play a key role in the interaction with C1s-C1r-C1r-C1s"].

The heads read antibody on a target
[source: PMID:12847249 "The first step in the activation of the classical complement pathway, by immune complexes, involves the binding of the globular heads of C1q to the Fc regions of aggregated IgG or IgM."],
and the chains are not interchangeable: the isolated C-chain head prefers IgM where the B-chain
head prefers IgG
[source: PMID:12847249 "the MBP-ghC showed a preference for IgM and the HTLV-I gp21 peptide"].
Binding condenses the arms and rearranges the proteases
[source: PMID:29449492 "Upon antibody binding, the C1q arms condense, inducing rearrangements of the C1r2s2 proteases and tilting C1q's cone-shaped stalk."],
and antigen-bound IgG hexamers are the physiological trigger
[source: PMID:24626930 "These hexamers recruited and activated C1, the first component of complement, thereby triggering the complement cascade."].
C1q also binds phosphatidylserine on apoptotic cells
[source: PMID:18250442 "C1q binding and phosphatidylserine (PS) exposure, as measured by annexin V labeling, proceeded concomitantly, and annexin V inhibited C1q binding in a dose-dependent manner."].

## Decisions worth flagging

**Two rows look like they belong to adiponectin, not C1q.** `GO:0030853` negative regulation of
granulocyte differentiation and `GO:0045650` negative regulation of macrophage differentiation are
both IDA from PMID:10961870, a paper whose subject is adiponectin
[source: PMID:10961870 "We investigated the functions of adiponectin, an adipocyte-specific secretory protein and a new member of the family of soluble defense collagens, in hematopoiesis and immune responses."]
and whose colony-suppression result is adiponectin's
[source: PMID:10961870 "Adiponectin suppressed colony formation from colony-forming units (CFU)-granulocyte-macrophage, CFU-macrophage, and CFU-granulocyte"].
Adiponectin (ADIPOQ) carries a C1q domain and belongs to the same soluble-defense-collagen family,
which is a plausible route to a mis-assignment, and neither C1QA nor C1QB carries either row.
The paper is abstract-only in this cache, so the repository rule against overruling an experimental
annotation from an abstract applies: both rows are `UNDECIDED`, with a `WRONG_GENE_PRODUCT` source
defect at `SUSPECTED` confidence and `requested_change: CHECK` naming ADIPOQ as a candidate, not
as a finding.

**The synaptic rows follow C1QA and C1QB.** `GO:0045202` synapse, `GO:0098794` postsynapse and
`GO:0098883` synapse pruning are kept as non-core; the sub-membrane rows (`GO:0098888`,
`GO:0098890`, `GO:0098978`) stay `UNDECIDED`, as in both sibling reviews. The two IBA rows among
them carry `propagation_review` with `root_cause: UNRESOLVED`: the PAINT node was not inspected
here, because the PANTHER release needed for `just phylo` could not be fetched in this session.

**One inconsistency between the sibling reviews is not resolved here.** C1QA keeps the electronic
`GO:0007165` signal transduction row as non-core and C1QB accepts it, for the same row on the same
complex. This review follows C1QA and raises the inconsistency as a suggested question.

## Not done

No provider deep research exists for this gene and none could be generated (no provider key is
configured in this environment), so there is no `C1QC-deep-research-*.md`. The literature above was
read from the cached publications; 55 of the 77 papers cited across this batch are abstract-only.

## Provenance

Every `supporting_text` in the review is a verbatim quote from the cited source, checked with
`uv run python -m ai_gene_review.validation.quote_check` (516 quotes verified across the batch, 0
not found). Term identifiers were checked against QuickGO; no PANTHER family or PTN identifier is
asserted anywhere in this review. `just paint-losses` was not run for this batch because no IBA row
is overruled: the only IBA rows left unresolved are the C1QC synaptic sub-location rows, which
carry `propagation_review` with `root_cause: UNRESOLVED`.
