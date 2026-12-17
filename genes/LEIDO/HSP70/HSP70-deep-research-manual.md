# HSP70 manual deep research

`just deep-research-falcon LEIDO HSP70 --fallback perplexity-lite` could not write a provider report: Falcon was not registered in this runtime, and the Perplexity-lite fallback was likewise unavailable. This file records the manual synthesis used for the review instead of fabricating a provider-authored `HSP70-deep-research-*.md` file.

## Primary L. donovani evidence

MacFarlane et al. 1990 (PMID:2163842) is the accession-defining L. donovani HSP70 paper cited in UniProt. Its abstract reports that the authors identified a cDNA clone encoding the carboxy-terminal region of an antigen related to the 70-kDa heat-shock protein family, isolated genomic clones, determined the full-length 1959-nucleotide gene sequence, and identified the encoded antigen as a 70-kDa heat-shock cognate protein by molecular mass, sequence and constitutive expression during heat shock.

Brandau et al. 1995 (PMID:7646449) analyzed Leishmania heat-shock-gene transcription and reported that HSP70, HSP83 and ClpB are constitutively transcribed; HSP70 and HSP83 are synthesized at elevated rates during heat stress; HSP70 and HSP83 are abundant in unstressed promastigotes; and HSP70 is cytoplasmic in Leishmania rather than relocalized into the nucleus during heat stress. The cache is abstract-only for this PMCID-backed article because PMC blocked the HTML fallback, so the review uses only statements present in the abstract.

The MAPK1/foldosome paper checked during this pass identifies an HSP70 band by the old NCBI protein GI 1235917, which resolves to N74786.1 rather than the P17804/CAA36551.1 record reviewed here. It was therefore not used as support for a P17804 annotation.

## Family and zero-IBA assessment

Reviewed UniProtKB accession P17804 is a 653-aa full-length Hsp70-family protein. Its UniProt record carries InterPro signatures for the ATPase nucleotide-binding domain, the Hsp70 peptide-binding superfamily and the broad Hsp70 family, and places the protein in PANTHER family PTHR19375. The UniProt feature table records a 1..653 full-length chain with no signal-peptide or transit-peptide feature; the terminal formatted SQ line is `LESVCNPIMT KMYQSMGGAG GGMPGGMPDM SGMSGGAGPA GGASSGPKVE EVD`, which encodes the C-terminal `GGASSGPKVEEVD` tail.

The cached PTHR19375 PAINT slice contains positive IBD rows at ancestral node PTN000452648 for `GO:0016887` ATP hydrolysis activity and `GO:0044183` protein folding chaperone. The same slice has no loss row for either term; its only current IRD rows are a fungal pruning of `GO:0042026` protein refolding and a separate mitochondrial-location pruning. This supports the two seeded InterPro ATPase-family rows and a single missing protein-folding-chaperone row. The broader `GO:0042026` protein refolding biological process was not added for L. donovani HSP70 because even the family review treats that PAINT root as needing pruning in specialized Hsp70 branches, and no direct P17804 paper establishes refolding of a denatured substrate.

The seeded L. donovani HSP70 GOA snapshot has only the InterPro2GO ATP binding and ATP hydrolysis rows. Because L. donovani is a zero-IBA taxon in the EUKARYOTIC_PATHOGENS diagnosis, the absence of a GO-Central IBA row for the PTHR19375 ATPase and chaperone functions should be treated as a PAINT/GOA export-scope query for taxon 5661 rather than as a defect in the ancestral PAINT placement.

## Curation conclusions

The two existing molecular-function annotations are kept: ATP binding and ATP hydrolysis are core features of the Hsp70 nucleotide-binding domain. The only new GO term proposed here is `GO:0044183` protein folding chaperone, supported by the PTHR19375 PAINT slice and by the canonical P17804 Hsp70 domain architecture.

No species-specific ATPase assay, client-folding/refolding assay, or genetic perturbation of P17804 was found in the checked L. donovani literature. Those direct biochemical and physiological endpoints are left as suggested questions rather than used to add a heat-response or refolding biological-process row.
