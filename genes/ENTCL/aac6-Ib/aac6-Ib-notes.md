# Notes: aac6-Ib

UniProt accession: A0A076UB44 (**unreviewed**, TrEMBL; PE 4, predicted; 225 aa).
Source organism: *Enterobacter cloacae*. CARD/ARO: `ARO:3002579` **AAC(6')-Ib8**; mechanism
`ARO:0001004` antibiotic inactivation.

AAC(6')-Ib8 transfers an acetyl group from acetyl-CoA onto the 6'-amino group of 4,6-disubstituted
aminoglycosides, inactivating the drug. This review was one of the project's two annotation-gain
ground-truth cases, and the one where the candidate was **correctly rejected**: the ARO-to-GO mapping
projects the family-level `GO:0034069`, but the entry already carries the more specific child
`GO:0047663` aminoglycoside 6'-N-acetyltransferase activity (EC 2.3.1.82), so the candidate would be a
redundant over-annotation. The three over-general molecular-function rows are MODIFYed to `GO:0047663`
and that term's own row is ACCEPTed.

This gene is also the partner of `KLEPN/rmtF` in this same project: *rmtF* is **cotranscribed with an
upstream aac(6')-Ib gene**, so one transcript supplies two unrelated aminoglycoside-resistance
mechanisms — target modification by 16S rRNA methylation and drug acetylation.

## Deep research (2026-12-27)

`just deep-research-claude-code ENTCL aac6-Ib` was run for this gene and its report is committed verbatim as
`aac6-Ib-deep-research-claude-code.md`. It is cited as a `references` entry with quoted findings and a
`reference_review`, and from `core_functions.supported_by`. It is recorded as **corroboration**, not as
a primary source: its account of the chemistry agrees with the primary literature already cited.

Its most useful contribution is an **evidence-transfer caveat it raised unprompted**: the experimental
biochemistry and structures for this family were determined on *related* alleles — the canonical
*K. pneumoniae*/Tn*1331* Ib, and the Ib11 and Ib-cr variants — not on the **Ib8** allele of this
accession, and *allele-specific substrate breadth is the main thing that varies* across the family. That
is exactly the limitation this review records, reached independently. It also resolved the accession to
AAC(6′)-Ib8 on plasmid pCY-MdT of a VIM-1-producing *E. cloacae*, and independently reached the same
cellular-component conclusion (cytoplasm) that the review's `NEW` row asserts.
