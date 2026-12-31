# C4BPA curation notes

Reviewed as part of the complement regulators batch (C1QC, C4B, C4BPA, CD55, CFP, SERPING1), the
second batch of gene reviews for the `complement_activation` module.

**Rows:** 28 (8 ACCEPT, 13 KEEP_AS_NON_CORE, 2 TOO_GENERAL, 1 MARK_AS_OVER_ANNOTATED, 3 REMOVE, 1 NEW).

## What the gene is

C4BPA is the alpha chain of C4b-binding protein, the fluid-phase regulator of the classical and
lectin pathways. Six or seven alpha chains with usually one beta chain form a spider-like
molecule whose tentacles each end in a C4b site
[source: file:human/C4BPA/C4BPA-uniprot.txt "The central body of the alpha chain homomer supports tentacles, each with the binding site for C4b at the end."].
It works two ways at once
[source: file:human/C4BPA/C4BPA-uniprot.txt "It binds as a cofactor to C3b/C4b inactivator (C3bINA), which then hydrolyzes the complement fragment C4b. It also accelerates the degradation of the C4bC2a complex (C3 convertase) by dissociating the complement fragment C2a. Alpha chain binds C4b."],
and both halves are shown directly on a bacterial surface
[source: PMID:22333221 "S. aureus-bound C4BP functions as a cofactor for factor I-mediated C4b cleavage to iC4b and C4d."]
[source: PMID:22333221 "In the absence of factor I, C4BP decreases classical pathway-mediated deposition of C3b on the S. aureus surface by inhibiting the classical pathway C3-convertase."].
Pathogens exploit it
[source: PMID:22333221 "Clinical S. aureus strains rapidly bind significant amounts of the complement regulator C4BP from serum."]
[source: PMID:16330538 "Human C4b-binding protein (C4BP) protects host tissue, and those pathogens able to hijack this plasma glycoprotein, from complement-mediated destruction."].

## Decisions worth flagging

**`GO:0001855` complement component C4b binding is proposed as NEW.** The review's whole account
rests on C4BP binding C4b, and GOA carries the processes but not the molecular function. Comparator
check: CR1, the other C4b-binding regulator, carries GO:0001855 by IDA from PMID:2972794, so this is
the term GO uses for the role and the query returns it.

**`GO:0003723` RNA binding is marked over-annotated.** It comes from an mRNA-interactome capture
screen. C4BPA has a cleaved signal peptide and circulates in plasma, so it does not normally meet
mRNA; such screens are known to return abundant secretory-pathway proteins. A moonlighting
intracellular pool cannot be excluded from this evidence, so the row is not removed.

**`GO:0009609` response to symbiotic bacterium is kept as non-core.** The protein does nothing
different when a bacterium hijacks it; the novelty is on the microbial side. Whether such rows
belong on the host gene at all is raised as a suggested question.

## Not done

No provider deep research exists for this gene and none could be generated in this environment.
The protein S and serum amyloid P interactions, which connect C4BP to coagulation, are noted in
the description from the UniProt record but were not followed into the primary literature.

## Provenance

Every `supporting_text` in the review is a verbatim quote from the cited source, checked with
`uv run python -m ai_gene_review.validation.quote_check` (516 quotes verified across the batch, 0
not found). Term identifiers were checked against QuickGO; no PANTHER family or PTN identifier is
asserted anywhere in this review. `just paint-losses` was not run for this batch because no IBA row
is overruled: the only IBA rows left unresolved are the C1QC synaptic sub-location rows, which
carry `propagation_review` with `root_cause: UNRESOLVED`.
