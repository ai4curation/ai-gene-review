# ACOD1 manual deep research

## 2026-12-06 follow-up

`just deep-research human ACOD1` failed because the generic wrapper now requires
an explicit provider. A retry with the fast Perplexity provider also failed
before writing any report because only the local `claude_code` provider is
available in this runtime and no OpenAI, Perplexity, Edison, OpenScientist or
Asta credentials are configured. This manual note records the follow-up source
reading for the open review.

UniProt's `CC:FUNCTION` block directly connects human ACOD1 to the
LPS-tolerance / TLR branch: "Acts as a negative regulator of the Toll-like
receptors (TLRs)-mediated inflammatory innate response by stimulating the tumor
necrosis factor alpha-induced protein TNFAIP3 expression via reactive oxygen
species (ROS) in LPS-tolerized macrophages (PubMed:23609450)." That statement
has `ECO:0000269` on the human record. PMID:23609450's cached abstract also
states that LPS-tolerized macrophages are re-challenged by LPS, i.e. the TLR4
ligand, and that IRG1 significantly suppresses TLR-triggered TNF-alpha, IL-6
and IFN-beta production in LPS-tolerized macrophages. The human review can
therefore keep the TLR4 negative-regulation ISS row as a non-core regulatory
consequence, while leaving the exact TLR2 ISS row undecided because the local
cache does not name a TLR2 agonist.

The IFN-gamma, TNF, IFN-beta, IL-1 and progesterone cellular-response ISS rows
all rest on upstream Irg1 induction after a mouse stimulus. The reviewed local
sources do not show that ACOD1 protein itself performs a step in those stimulus
responses, so they are better treated consistently as over-propagated response
terms than split between `KEEP_AS_NON_CORE`, `MARK_AS_OVER_ANNOTATED` and
`UNDECIDED`.

The 12:52 review correctly noted that this was an over-correction for existing
`cellular response to X` annotations: GO's response definitions include changes
in gene expression. The rows whose cached abstracts name the relevant stimulus
are defensible non-core orthology transfers, while the IFN-beta and IL-1 rows
should stay unresolved until the exact UniProt mouse source is checked.

GO:0002760 positive regulation of antimicrobial humoral response is an awkward
fit for ACOD1 because ACOD1 makes an intracellular antibacterial metabolite in
activated macrophages. The human antibacterial claim belongs on GO:0042742
defense response to bacterium: PMID:23610393 identifies IRG1 as the enzyme that
produces itaconate and reports reduced macrophage antimicrobial activity during
bacterial infections after Irg1 silencing, while PMID:35662396 shows
IRG1-dependent itaconate promotes TFEB-dependent lysosomal biogenesis and
antibacterial macrophage activity.

The Ensembl Compara `GO:0071314` cellular response to cocaine row is a rat donor
transfer from `UniProtKB:D3ZWM1`/`ENSRNOP00000013182`; the reviewed ACOD1
macrophage and immune literature does not connect human ACOD1 to cocaine
response.
