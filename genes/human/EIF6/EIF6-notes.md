# EIF6 (eIF6, p27BBP, ITGB4BP) — curation notes

## The short version

EIF6 is misnamed. It is not a translation initiation factor; it is a 60S
anti-association factor and ribosome assembly factor whose *removal* from the
large subunit is what permits 80S formation. The name has propagated into the GO
annotations through UniProt's HAMAP rule MF_03132, which assigns both the RecName
"Eukaryotic translation initiation factor 6" and the GO terms
`GO:0003743` translation initiation factor activity and `GO:0006413` translational
initiation. Both are marked over-annotated in this review.

The decisive statement is the title of the 2003 Nature paper from the lab that
discovered the protein: "Release of eIF6 (p27BBP) from the 60S subunit allows 80S ribosome assembly." (PMID:14654845). Release, not action.

Even the paper that is the sole basis of the contested miRNA annotations describes
it the same way: [source: PMID:17507929 "the anti-association factor eIF6"], and in the same
sentence [source: PMID:17507929 "a ribosome inhibitory protein known to prevent productive assembly of the 80S ribosome"].

UniProt's own FUNCTION text, which the HAMAP rule also writes, says the same thing
first: [source: file:human/EIF6/EIF6-uniprot.txt "Binds to the 60S ribosomal subunit and prevents its association with the 40S ribosomal subunit to form the 80S initiation complex in the cytoplasm"].

## Two jobs, one protein

**Anti-association in the cytosol.** eIF6 occupies the subunit-joining face of the
mature 60S subunit. SBDS together with the GTPase EFL1 evicts it, and that eviction
is the last step of cytoplasmic maturation; uncoupling the GTP hydrolysis from the
release causes Shwachman-Diamond syndrome
[source: PMID:21536732 "Removal of the assembly factor eukaryotic initiation factor 6 (eIF6) is critical for late cytoplasmic maturation of 60S ribosomal subunits."].
SBDS is reviewed in the same batch as this gene, from the other side of the same
reaction.

**Assembly and export in the nucleus.** eIF6 loads onto pre-60S particles in the
nucleolus and travels with them
[source: file:human/EIF6/EIF6-uniprot.txt "Is also involved in ribosome biogenesis. Associates with pre-60S subunits in the nucleus and is involved in its nuclear export."]. It was originally characterised in this
role: "The beta4 integrin interactor p27(BBP/eIF6) is an essential nuclear matrix protein involved in 60S ribosomal subunit assembly." (PMID:10085284).

A second route out of the cytoplasm is phosphorylation-driven: Ser174 and Ser175 by
casein kinase 1 promote nuclear export
[source: file:human/EIF6/EIF6-uniprot.txt "Phosphorylation at Ser-174 and Ser-175 by CSNK1D/CK1 promotes nuclear export."].

## The activity is ancient

The archaeal orthologue does the same thing to the 50S subunit, which rules out any
reading of the activity as a eukaryote-specific initiation step
[source: PMID:19036786 "aIF6 binds specifically to the 50S ribosomal subunits, hindering the formation of 70S ribosomes and strongly inhibiting translation"]. The same review
states the consensus description plainly: [source: PMID:19036786 "eIF6 behaves as a ribosome-anti-association factor"].

## The miRNA claim is disputed

`GO:0035195` and `GO:0035278` rest on one IMP from PMID:17507929, which reported
that RISC recruits eIF6 to block ribosome assembly on target mRNAs. The following
year a paper set out to test that model and reached the opposite conclusion
[source: PMID:18345015 "Recent studies suggested silencing is achieved through either recruitment of eIF6, which prevents ribosome assembly"] →
[source: PMID:18345015 "we show that eIF6 is not required for silencing"].

That is a Drosophila result against a human IMP, so it is a dispute rather than a
refutation, and this review does not use REMOVE on an experimental row whose full
text it has not read. Both rows are `MARK_AS_OVER_ANNOTATED`; PMID:17507929 carries
`correctness: DISPUTED` and a `finding_review` recording the supersession.

## Where the odd localisation rows come from

`GO:0005638` lamin filament and `GO:0005882` intermediate filament arrive by Ensembl
Compara transfer and are almost certainly an over-reading of "nuclear matrix" in the
1999 title quoted above — an operational term of that period meaning resistant to
extraction, not a claim about filaments. UniProt's own subcellular location has no
filament in it: [source: file:human/EIF6/EIF6-uniprot.txt "SUBCELLULAR LOCATION: Cytoplasm. Nucleus, nucleolus. Note=Shuttles between cytoplasm and nucleus/nucleolus."]. Both are marked over-annotated, as is
the Compara `GO:0045202` synapse row, which asserts `is_active_in` on a transfer
alone.

## The physiology rows are real but downstream

The ISS/Compara cluster — regulation of glycolysis, fatty acid biosynthesis,
response to insulin, ROS metabolism, megakaryocyte differentiation — comes from mouse
work and is documented by UniProt
[source: file:human/EIF6/EIF6-uniprot.txt "In tissues responsive to insulin, controls fatty acid synthesis and glycolysis by exerting translational control of adipogenic transcription factors such as CEBPB, CEBPD and ATF4"] and
[source: file:human/EIF6/EIF6-uniprot.txt "Required for ROS-dependent megakaryocyte maturation and platelets formation"]. These are consequences of
changing how much joining-competent 60S is available, so all are
`KEEP_AS_NON_CORE` and none is in `core_functions`.

`GO:0045727` positive regulation of translation is kept on the same footing, and is
worth separating carefully from the initiation-factor rows: eIF6 does raise
translational output, because it sets the supply of joining-competent subunits.
That is a true statement about the cell. "Translation initiation factor activity"
is a false statement about the molecule.

## Cytoplasm

`GO:0005737` is `TOO_GENERAL` under the project policy: `GO:0005829` cytosol is
asserted here with `is_active_in`, which entails the `located_in` cytoplasm rows.
Neither cytoplasm row can be refined on its own evidence — the IEA is a keyword
propagation, and the IDA comes from PMID:12426392, a nucleocytoplasmic transport
study whose assays do not separate cytosol from the organelles cytoplasm contains.
