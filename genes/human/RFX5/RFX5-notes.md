# RFX5 curation notes

## What this review rests on

The review was written before any provider deep research arrived, from the 14 publications cached by
`just fetch-gene-pmids`, the UniProt record, and the GOA rows. Ten of those are abstract-only,
including the two that matter most for mechanism, PMID:10938133 and PMID:16464847, so the
promoter-occupancy and domain-mapping detail behind several rows is unread.

An OpenScientist report (`RFX5-deep-research-openscientist.md`, 46 citations) landed afterwards and
was reconciled against the finished review. Falcon and Perplexity are not reachable from this
environment (`Provider 'falcon' not available. Available: openscientist, claude_code`), and the first
OpenScientist run was cut off by a time limit before writing anything; the second completed. Two of
its findings were not in the review and are now annotated, each traced to its own paper and cached
before use: the MHC class I arm through NLRC5 (`GO:0045345`, PMID:25811463, PMID:31549732) and direct
nucleosome binding (`GO:0031491`, PMID:40744500). Two more corroborate the proposed repressor row
(PMID:16254146, PMID:19620312). Its chromatin-architecture section (CTCF/RAD21 loop maintenance,
the *Pcdha* cluster, KDM4A) is left unannotated: the report itself calls those activities secondary,
and they need reading before anything is claimed from them.

`just paint-losses human RFX5` reports no IRD or IKR on this gene's lineage, so the IBA rows are
current. `just phylo human RFX5` was not run: it needs the PANTHER release download, and no IBA row is
overruled here.

## The gene in one paragraph

RFX5 is the DNA-binding subunit of RFX, the trimeric complex that occupies the X box of MHC class II
promoters; two RFX5 molecules assemble with one RFXAP and one RFXANK
[source: file:genes/human/RFX5/RFX5-uniprot.txt "The RFX heterotetrameric complex consists of 2"].
Binding is a property of the assembled complex rather than of any subunit
[source: PMID:10938133 "DNA binding was dependent on RFX complex formation, and transactivation was dependent on a region of RFX5."],
which is why three separate subunit defects give one shared phenotype: patient cells lose RFX binding
at the X box [source: PMID:7744245 "Most patients exhibit a characteristic defect in the binding of a nuclear complex, RFX, to the X box motif of MHC class II promoters."].
RFX5 also carries the proline-rich segment through which the coactivator CIITA is recruited
[source: PMID:10938133 "RFX5 was found to interact with CIITA, and this interaction was dependent on a proline-rich domain within RFX5."].

## Two things worth knowing before re-reviewing

**RFX5 is not only an activator.** At the COL1A2 promoter it associates with its own corepressor set
[source: PMID:16464847 "RFX5 specifically interacts with histone deacetylase 2 (HDAC2) and the mammalian transcriptional repressor (mSin3B), whereas RFX1 preferably interacts with HDAC1 and mSin3A."],
which is the basis of the proposed `GO:0001227` row and of the decision to keep the unsigned
`GO:0006357` rather than treat it as redundant beside the positive-regulation rows.

**Three annotations cite a paper whose abstract does not mention RFX5.** PMID:19041327 is about HDAC2
deacetylating CIITA; it carries the `GO:0001221`, `GO:0045348` and `GO:0045944` rows. Those claims are
independently established, so the rows are accepted, but on other evidence rather than on anything
readable in the cached text. Its `reference_review` records this as `UNVERIFIED`; the full text would
settle it.

## Related records in this repository

The RFX complex and CIITA are modelled together in
`modules/rfx_ciita_mhc_class_ii_transcription.yaml`, which cites RFX5 as the DNA-binding unit and
records the missing GO term for the RFX complex itself as a `proposed_new_terms` entry. The partner
side is recorded reciprocally: CIITA's review lists RFX5 in `substrates`, and this review lists CIITA
(and HDAC2) in the `substrates` of its coregulator-binding core function.
