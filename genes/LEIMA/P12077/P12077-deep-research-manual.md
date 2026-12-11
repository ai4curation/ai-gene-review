# Manual literature and family synthesis for L. major HSP70.4

Automated Perplexity deep research was unavailable for `LEIMA P12077`, so this file records the manual synthesis used for the review.

## Identity and primary literature

UniProtKB:P12077 is a fragmentary Swiss-Prot representative for *Leishmania major* HSP70.4. UniProt links the reviewed 228-amino-acid fragment to TriTrypDB `LmjF.26.1240`, records the InterPro `IPR013126` Hsp70-family signature and the PANTHER `PTHR19375` Hsp70/DnaK family, and marks the entry as a fragment with a non-terminal residue at position 228.

PMID:7916697 directly characterizes `hsp70.4`: the cached abstract reports the DNA sequence of a single-copy *L. major* gene with sequence identity to eukaryotic HSP70-related genes, conserved features including amino acids implicated in ATP binding, antibody detection of a 70-kDa molecule, constitutive expression, and cytoplasmic localization in all stages of the parasite life cycle. The abstract is enough to connect the fragmentary P12077 record to a full 70-kDa Hsp70-related protein, but it does not directly assay ATP hydrolysis or protein refolding.

## PTHR19375 and missing IBA

The seeded P12077 GOA snapshot contains only InterPro2GO ATP-binding and ATP-hydrolysis IEA rows. It has no GO-Central IBA rows from PTHR19375, even though LEIMA receives IBA rows for other genes.

The cached PTHR19375 PAINT slice includes ancestral positive IBD rows at `PTN000452648` for `GO:0016887` ATP hydrolysis activity, `GO:0031072` heat shock protein binding, and `GO:0044183` protein folding chaperone. The review adds `GO:0044183` because PTHR19375's family-root Hsp70 chaperone placement is sound for a characterized 70-kDa cytoplasmic Hsp70-related protein and is absent from the seeded snapshot. The absent GO-Central IBA row is recorded as a candidate accession-scope PAINT/GOA query, with the fragmentary UniProt sequence flagged as the most likely scoping issue.

No cytoplasm row is added. PMID:7916697 reports cytoplasmic localization, but `GO:0005737` is too broad to add as a `NEW` term under the eukaryotic cytoplasm policy.

## Existing annotations

- `GO:0005524` ATP binding: accept. PMID:7916697 reports conserved residues implicated in ATP binding in the HSP70.4 open reading frame.
- `GO:0016887` ATP hydrolysis activity: accept. HSP70.4 is a 70-kDa Hsp70-related protein with an ATP-binding N-terminal domain, and PTHR19375 places ATP hydrolysis at the ancestral Hsp70/DnaK node.
