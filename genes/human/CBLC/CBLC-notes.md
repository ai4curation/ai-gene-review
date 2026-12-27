# CBLC curation notes

- PTHR23007 seed: CBLC is the human PTHR23007:SF12 CBL-C member. Its reviewed protein is much shorter than CBL and CBLB and lacks the long C-terminal proline-rich and UBA regions, so I did not generalize CBL/CBLB adaptor biology to CBLC.
- `CBLC-goa.tsv` has 28 rows. All six bare `GO:0005515` IPI rows remain one-for-one with GOA and keep their `supporting_entities`, but are set to `REMOVE` because the exact interactions are qualitative high-throughput protein-binding rows with no more specific molecular-function term supported by their row evidence.
- `PMID:10362357` is abstract-only but supports the direct EGFR and MAPK assertions: Cbl-3 is recruited to EGFR after EGF stimulation, inhibits EGF-stimulated MAPK activation, and the short splice form neither binds EGFR nor inhibits that MAPK response.
- `PMID:14661060` is abstract-only but directly supports the SRC branch of the review: wild-type CBL-C ubiquitinates SRC, the RING mutant does not, and CBL-C binds SRC phosphorylated at Tyr419.
- `PMID:22888118` is abstract-only but sufficient for the general CBL-C TKB phosphotyrosine-binding mechanism; its abstract states that the TKB domain is critical for binding tyrosine-phosphorylated target proteins.
