# HDA1 notes

## 2026-05-13 Falcon incorporation

Falcon supports HDA1 as a nuclear chromatin-associated catalytic subunit of the HDA1 complex, with HDA2/HDA3 needed for full complex activity and targeting [file:yeast/HDA1/HDA1-deep-research-falcon.md "Hda1 functions in a multi-subunit histone deacetylase complex with Hda2 and Hda3, where Hda2/Hda3 are required for full Hda1 activity and targeting."]. It also summarizes the primary functional model as chromatin association, histone-tail deacetylation, and transcriptional repression [file:yeast/HDA1/HDA1-deep-research-falcon.md "Strong experimental evidence supports chromatin association, histone-tail deacetylation (H2B/H3 and context-dependent H4), and transcriptional repression."].

The strongest core function is hydrolytic histone deacetylase activity in the HDA1 complex, not generic hydrolase or generic protein binding. Falcon explicitly flags the generic hydrolase term as too broad [file:yeast/HDA1/HDA1-deep-research-falcon.md "Too broad; evidence is specific for histone lysine deacetylase/HDAC activity rather than generic hydrolase"] and treats protein/identical protein binding as partially supported but nonspecific compared with complex membership [file:yeast/HDA1/HDA1-deep-research-falcon.md "Some support for Hda1 self-interaction and partner binding, but broad GO terms are less informative than complex membership"].

Falcon supports H3/H2B deacetylation in promoter-proximal repression contexts and H4 deacetylation in highly transcribed coding regions [file:yeast/HDA1/HDA1-deep-research-falcon.md "Tup1 recruits Hda1 to deacetylate histones **H3 and H2B** at promoter-adjacent nucleosomes (e.g., ENA1), supporting histone-substrate specificity and a repression mechanism."] [file:yeast/HDA1/HDA1-deep-research-falcon.md "Modern spike-in normalized ChIP-seq/ChIP-qPCR demonstrates Hda1C-dependent **H4 deacetylation within coding regions** of highly transcribed genes."]. This means the previous review's H3/H2B emphasis was broadly correct, but the description needed to avoid implying that H4 is unsupported.

Non-core calls are important here. Falcon found weak support for cytoplasmic HDA1 localization, noting that cytosolic relocalization evidence in the retrieved set concerns Hda2/Hda3 rather than Hda1 itself [file:yeast/HDA1/HDA1-deep-research-falcon.md "No direct evidence for Hda1; cytosolic relocalization reported for Hda2/Hda3 under hypoxia, not Hda1"]. Positive transcriptional effects appear rare or indirect relative to the dominant repression/dampening model [file:yeast/HDA1/HDA1-deep-research-falcon.md "The dominant evidence supports repression/dampening via deacetylation."].

## 2026-09-02 Audit correction: GO:0005737 cytoplasm IBA should not be REMOVEd

The GO:0005737 (cytoplasm, is_active_in, IBA) row was previously marked `action: REMOVE`
on the grounds that HDA1's documented function is nuclear. That reasoning does not meet
the project's bar for overturning an IBA. Per the project IBA policy (see
`projects/IBA_REVIEW.md` and the IBA section of CLAUDE.md), an IBA encodes a PAINT
curator's judgment about where in the tree a function arose; the length of the WITH/FROM
donor list is not a proxy for evidential strength, and an IBA should be challenged only
with target-specific evidence of divergence or loss, not because other studies emphasize
a different compartment. Here the donor list is in any case broad -- 19 gene-product
donors spanning fly, mouse, rat and Arabidopsis plus human class II HDAC orthologs
(P56524/HDAC4 and Q9UBN7/HDAC6 among them), together with the ancestral node
PANTHER:PTN000065904 [file:yeast/HDA1/HDA1-goa.tsv]. Nucleocytoplasmic distribution is a
conserved property of this subfamily, and there is no HDA1-specific evidence
contradicting that ancestral capacity: the falcon report notes only that cytosolic
relocalization has been reported for the partners HDA2/HDA3 under hypoxia rather than
for HDA1 [file:yeast/HDA1/HDA1-deep-research-falcon.md "No direct evidence for Hda1;
cytosolic relocalization reported for Hda2/Hda3 under hypoxia, not Hda1"] -- an absence
of positive evidence, not evidence of loss. So `REMOVE` is not warranted.

The qualifier, however, is `is_active_in`, not `located_in`, and that distinction was
missed in the first pass. `is_active_in` asserts that HDA1 carries out its molecular
function in the cytoplasm, which is a stronger claim than the donor evidence supports.
The cytoplasmic activity anchoring this node in the donors is HDAC6 alpha-tubulin
deacetylation, executed by a class IIb-specific architecture (tandem catalytic domains
plus a ZnF-UBP domain) that HDA1 lacks; class IIa shuttling is driven by 14-3-3-binding
phosphosites that are likewise not an evident HDA1 feature. HDA1's only established
molecular function is chromatin-associated histone deacetylation, which is nuclear. The
falcon synthesis reaches the same conclusion in its own verdict line
[file:yeast/HDA1/HDA1-deep-research-falcon.md "Cytoplasm (CC): likely weak/incorrect for
Hda1 itself."], and flags such claims as weak or conditional
[file:yeast/HDA1/HDA1-deep-research-falcon.md "should be treated as **weak/conditional**"].

The action is therefore `MARK_AS_OVER_ANNOTATED` rather than `KEEP_AS_NON_CORE`: the
compartment is retained (the IBA-overturn bar is not met) while the activity claim
embedded in the qualifier is flagged as unestablished. `located_in GO:0005737` would be
the accurate form of this annotation.

## 2026-10-01 current-GOA and IBA refresh

The forced current-GOA refresh reduced live GOA rows from 37 to 30. Five older assertions
are now absent from live GOA and were retained only as `retired: true`: UniProt keyword
`GO:0006325 chromatin organization`, UniProt keyword `GO:0006351 DNA-templated
transcription`, ARBA `GO:0010557 positive regulation of macromolecule biosynthetic
process`, UniProt keyword `GO:0016787 hydrolase activity`, and a PMID:16554755
high-throughput `GO:0005515 protein binding` row.

The current PTHR10625 PAINT snapshot still supports the two core HDA1 IBA transfers:
PTN000065904 carries `GO:0000118 histone deacetylase complex`, and PTN008143312 carries
`GO:0040029 epigenetic regulation of gene expression`. The GO:0000118 donor set includes
the target itself, `SGD:S000004966`, which is not circular in PAINT: the SGD experimental
annotation is descendant evidence used to place the ancestral IBD. The GO:0005737
cytoplasm row remains the sole over-annotated IBA, and the overreach is specifically the
`is_active_in` qualifier rather than the PAINT node.

The previous live GOA already exposed HDA2-specific IntAct rows alongside the HDA3
rows, but the earlier review had omitted the Q06629/HDA2 rows. `Q06629` is Hda2
and `Q06623` is Hda3 in the current UniProt record. PMID:11287668
directly establishes both HDA1-HDA2/HDA3 complex membership and HDA1 self-interaction:
the cached abstract states that HDA2 and HDA3 are in the HDA1 complex, that HDA1
interacts with itself and with the HDA2-HDA3 subcomplex, and that mutations in any of
the three components disrupt catalytic activity [PMID:11287668 "These interactions are
necessary for catalytic activity because mutations in any of the three"]. The specific
complex rows are kept; the generic HDA2/HDA3 protein-binding rows are removed as
uninformative molecular-function annotations.

Correction to the SGD identifier on the GO:0070823 IPI row. That row's
`supporting_entities` is `SGD:S000006383`, which an earlier draft of this review read
as HDA2. It is HDA3: UniProt Q06623 (HDA3_YEAST, `OrderedLocusNames=YPR179C`) carries
`DR SGD; S000006383; HDA3.`, while HDA2 (Q06629, YDR295C) is `SGD:S000002703`. The
systematic names agree with the hypoxia-relocalization table, which lists `YDR295C
HDA2` and `YPR179C HDA3` [PMID:22932476 "YDR295CHDA2Subunit of a class II histone
deacetylase complexYPR179CHDA3Subunit of a class II histone deacetylase complex"].
Independent corroboration that `S000006383` is the SNF2-homologous subunit: it appears
as a PAINT IBD donor for GO:0003677 and GO:0003682 in `PTHR10799` and `PTHR45623`,
which is what the Hda3 DNA-binding domain's structural homology to the SWI2/SNF2
helicase lobes predicts. The `ACCEPT` action is unaffected; only the partner name in
the row prose changed, so the review now reads the Q06629 row as the Hda1-Hda2
interaction and this row as the Hda1-Hda3 interaction.

Newer literature search: exact searches for HDA1/Hda1/YNL021W with Saccharomyces
cerevisiae in 2024-2026 did not find a peer-reviewed paper that changes GO curation.
A 2026 SSRN preprint reports Hda1 effects on leucine homeostasis, and a 2025
fatty-alcohol cell-factory paper uses HDA1 deletion as a strain-engineering
perturbation, but neither adds direct Hda1C molecular-function or core chromatin
evidence beyond the established HDAC-complex model.
