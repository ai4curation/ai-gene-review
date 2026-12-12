# RPL30 manual deep-research fallback

`just deep-research LEIMA RPL30 --provider perplexity` failed because the frozen runtime exposed only the `claude_code` provider. This file records the manual literature and family synthesis used for the review instead of fabricating a provider-authored `RPL30-deep-research-*.md` file.

## GOA and sequence context

The seeded GOA snapshot for RPL30 contained one electronic annotation, a `GO:0003723` RNA binding row from `IPR039109` and `GO_REF:0000002`; `just fetch-gene-pmids LEIMA RPL30` found no GOA-cited PMIDs to cache.

P39095 is a 104-aa reviewed UniProtKB/Swiss-Prot protein named large ribosomal subunit protein eL30 and assigned to the eukaryotic ribosomal protein eL30 family. UniProt also records L30-like InterPro signatures, the L30e/L7Ae Pfam domain and PTHR11449 ribosomal protein L30. The current PTHR11449 reviewed-member table includes P39095 as the L. major RPL30 member.

## Leishmania ribosome evidence

Zhang et al. 2016 solved a 2.9 A L. donovani 80S ribosome and modeled 41 LSU proteins, explicitly including the eL27-eL34 group that contains eL30. The structure supports a conserved role for Leishmania eL30 as a structural constituent of the cytosolic large ribosomal subunit.

Shalev-Benami et al. 2017 solved another intact cytosolic Leishmania ribosome structure bound to paromomycin and biochemically supported the cytosolic rather than mitochondrial ribosome as the main Leishmania aminoglycoside target. The paper supports the cytosolic identity of the Leishmania 80S ribosome but does not assay RPL30 specifically.

No L. major species paper found in this pass directly assayed P39095 by endogenous tagging, depletion or RNA binding, so the review treats the structural constituent, rRNA binding, cytosolic LSU and cytoplasmic translation rows as homology-supported inferences from the reviewed eL30 family assignment and the L. donovani structural work rather than as direct experimental annotations.

The extra-ribosomal own-transcript regulation reported for yeast L30e proteins was left as a suggested question rather than annotated. No L. major paper found in this pass tested such a role for P39095, and the L. major GOA snapshot only carries the generic InterPro2GO RNA-binding row.

## PANTHER and IBA gap

The fetched PTHR11449 PAINT slice places GO:0022625 cytosolic large ribosomal subunit, GO:0003723 RNA binding, and GO:0003735 structural constituent of ribosome together at node PTN000154874. P39095 is in the PTHR11449 reviewed-member table, but the seeded GOA snapshot has no GO-Central IBA rows for this accession.

`just paint-losses LEIMA RPL30` reported that P39095 is not a leaf of the local PANTHER 19 tree, so losses could not be checked against a current leaf path. Treat the missing GO-Central IBA rows as a candidate accession/tree-scope lead for L. major rather than as a confirmed PAINT node-placement defect.
