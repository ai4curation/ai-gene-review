# REL1 (TbMP52, RNA-editing ligase 1) — Trypanosoma brucei TREU927 — curation notes

**Automated deep research was unavailable in this environment (Falcon auth failure, invalid OpenAI key). These notes are a manual literature review** based on the UniProt record (P86927), the cached publications cited in GOA, and additional primary papers located by web search and verified against PubMed before caching.

## Identity
- UniProt P86927 (RLGM1_TRYB2), 469 aa, gene REL1, synonym MP52 / TbMP52, TriTrypDB Tb927.9.4360. N-terminal mitochondrial transit peptide 1..44 (UniProt FT TRANSIT). Belongs to the RNA ligase 2 (Rnl2) family (InterPro IPR012647 RNA_lig_RNL2), the nucleotidyltransferase superfamily shared with DNA ligases and mRNA capping enzymes; active-site lysine K87 forms the covalent ligase-AMP intermediate.
- Paralog REL2 (TbMP48) sits in the insertion subcomplex; REL1 sits in the deletion subcomplex.

## Function
- Identified as a component of the ~1,600 kDa editosome: [source: PMID:11134327 "These results suggest that TbMP52 and TbMP48 are components of the RNA editing complex."] The purified complex [source: PMID:11134327 "contains these activities and catalyzes deletion editing in vitro"].
- RNA ligase activity and essentiality: [source: PMID:11251122 "The TbMP52 protein is shown to be a component of this complex, to have RNA ligase activity, and to be one of two adenylatable proteins in the complex."] and [source: PMID:11251122 "Regulated repression of TbMP52 blocks editing, which shows that it is a functional component of the editing complex."]; lethal in bloodstream forms [source: PMID:11251122 "This repression is lethal in bloodforms of the parasite, indicating that editing is essential in the mammalian stage of the life cycle."]
- Structure: 1.2 A crystal structure of the catalytic domain with ATP and Mg2+ [source: PMID:15465048 "We report here the crystal structure of the catalytic domain of TbREL1 at 1.2 A resolution, in complex with ATP and magnesium."]; REL1 is essential in both life stages [source: PMID:15465048 "has been shown to be essential for survival of both insect and bloodstream forms of the parasite"]; no close human homolog [source: PMID:15465048 "the absence of any close homolog in the human genome"].
- Deletion subcomplex: [source: PMID:14536071 "A purified TbREL1 subcomplex catalyzed precleaved deletion editing in vitro, while a purified TbREL2 subcomplex catalyzed precleaved insertion editing in vitro."]; [source: PMID:14536071 "The TbREL1 subcomplex contained three to four proteins, including a putative exonuclease, and appeared to be coordinated by the zinc finger protein TbMP63."]

## Localization
- Mitochondrion (transit peptide; editosome purified from mitochondria [source: PMID:11134327 "was enriched from Trypanosoma brucei mitochondria"]). MitoCarta SVM prediction [source: PMID:20660476 "We present a novel computational method for genome-wide prediction of mitochondrial proteins"].
- TrypTag (GO_REF:0000109) gave kinetoplast and cytoplasm calls. Cytoplasm in GO includes the mitochondrion, so it is true but uninformative; a cytosolic signal could also be an N-terminal-tag artefact masking the transit peptide. Kinetoplast (sub-mitochondrial region around kDNA) is plausible given editing of maxicircle transcripts but the core site is the mitochondrial matrix.
- Complex map: REL1 was the bait in a TEV-elution pulldown [source: PMID:26991453 "TEV-elusion pull down of REL1 protein."]; [source: PMID:26991453 "17 are known to be involved in the core editosome complex"].

## Curation decisions (summary)
- Ligase activity (IEA) -> MODIFY to RNA ligase (ATP) activity GO:0003972 (already present; experimentally supported).
- RNA modification (IDA, IEA) -> MODIFY to mitochondrial mRNA modification GO:0080156 (OLS-verified; child of mRNA modification and mitochondrial RNA modification). GO merged "RNA editing" into "RNA modification"; U-insertion/deletion editing has no dedicated term.
- Cytoplasm (TrypTag IDA) -> MODIFY to mitochondrion.
- Editosome GO:0031019, mitochondrion, RNA ligase (ATP) activity -> ACCEPT. Kinetoplast -> KEEP_AS_NON_CORE. ATP binding -> KEEP_AS_NON_CORE.
- Protist checks: no animal/plant-only terms; no host-process terms; no paralog over-annotation (REL1 vs REL2 subcomplex distinction is not represented in GO and needs no term).

## Subsequent review of editing and localization evidence

The entries below revisit the original subcomplex, localization and annotation interpretations. The purified subcomplex assays distinguish insertion from deletion activity in vitro. The mitochondrial purification establishes the organelle, and the tag data do not resolve an editing reaction in the matrix. The current row decisions are in the review YAML.

# REL1 (TbMP52) in Trypanosoma brucei

UniProt P86927 identifies TREU927 REL1 as Tb927.9.4360. This manual review uses primary publications. Automated research was unavailable during the original review.

## Which reaction did each assay measure?

The native protein is an adenylatable RNA ligase. [PMID:11251122](https://pubmed.ncbi.nlm.nih.gov/11251122/) “The TbMP52 protein is shown to be a component of this complex, to have RNA ligase activity, and to be one of two adenylatable proteins in the complex.” The catalytic-domain structure directly shows bound ATP and magnesium. [PMID:15465048](https://pubmed.ncbi.nlm.nih.gov/15465048/) “We report here the crystal structure of the catalytic domain of TbREL1 at 1.2 A resolution, in complex with ATP and magnesium.”

The deletion/insertion split was observed with isolated ligase subcomplexes. [PMID:14536071](https://pubmed.ncbi.nlm.nih.gov/14536071/) “The Trypanosoma brucei editosome catalyzes the maturation of mitochondrial mRNAs through the insertion and deletion of uridylates and contains at least 16 stably associated proteins. We examined physical and functional associations among these proteins using three different approaches: purification of complexes via tagged editing ligases TbREL1 and TbREL2, comprehensive yeast two-hybrid analysis, and coimmunoprecipitation of recombinant proteins. A purified TbREL1 subcomplex catalyzed precleaved deletion editing in vitro, while a purified TbREL2 subcomplex catalyzed precleaved insertion editing in vitro.”

Procyclic-cell results give REL1 a broader role in editing. Cyb contains only insertion sites, so a deletion-only editing defect cannot account for the change in that transcript. Depletion does not identify the ligase making each bond. [PMID:12748175](https://pubmed.ncbi.nlm.nih.gov/12748175/) “We performed down-regulation of REL1 in procyclic T. brucei (midgut insect forms) by RNA interference and found a 40-50% inhibition of Cyb editing, which has only U-insertions, as well as a similar inhibition of ND7 editing, which has both U-insertions and U-deletions. In addition, both U-insertion and U-deletion in vitro pre-cleaved editing were inhibited to similar extents.”

The [editosome module](../../../modules/kinetoplastid_mitochondrial_rna_editing_ligases.yaml) models the REL1 and REL2 subcomplexes as alternative participants.

## What establishes the location?

Purification identifies the mitochondrial organelle, and immunoprecipitation links the editing activity to TbMP52. [PMID:11134327](https://pubmed.ncbi.nlm.nih.gov/11134327/) “A multiprotein complex that contains these activities and catalyzes deletion editing in vitro was enriched from Trypanosoma brucei mitochondria by sequential ion-exchange and gel filtration chromatography, followed by glycerol gradient sedimentation.” [PMID:11134327](https://pubmed.ncbi.nlm.nih.gov/11134327/) “A monoclonal antibody that was generated against the enriched complex reacts with an approximately 49-kDa protein and specifically immunoprecipitates in vitro deletion RNA editing activity. The protein recognized by the antibody was identified by mass spectrometry, and the corresponding gene, designated TbMP52, was cloned.”

The two tag orientations give different signals. [PMID:36804636](https://pubmed.ncbi.nlm.nih.gov/36804636/) “Trypanosoma brucei brucei TREU927 was selected for our protein localization database as it is the original genome strain72 with a high-quality reference genome supported by community annotation11,73. We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74.” [PMID:36804636](https://pubmed.ncbi.nlm.nih.gov/36804636/) “Here, using fluorescence microscopy and cell lines expressing endogenously tagged proteins, we mapped the subcellular localization of 89% of the T. brucei proteome, a resource we call TrypTag.” In [PMID:36804636, Supplementary Data 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9981465.1/41564_2022_1295_MOESM2_ESM.xlsx), TableS3 A3047 is “Tb927.9.4360”. The C-terminal call is “antipodal sites” (N3047), classified as faint “n” (P3047). The N-terminal call is “cytoplasm[reticulated]” (Y3047), fainter than parental “y” (Z3047), classified as faint “y” (AA3047). The C-terminal observation supports kinetoplast proximity. Neither tag localizes an individual ligation event.

## Annotation provenance

All 15 deposited GOA rows match the live QuickGO annotations by term, qualifier, evidence, reference and supporting entities. The Rnl2 signature IPR012647 maps to ATP-dependent RNA ligase activity, ATP binding and ligase activity in InterPro2GO. [REL1 evidence](REL1-evidence.yaml) retains the specific EC and subcellular-location mappings and the atlas cells. ARBA rule IDs are recorded on their imported rows. The experimental mitochondrial annotations on P86926 are recorded with the ISS transfer.

## Control for the procyclic editing phenotype

[PMID:12748175](https://pubmed.ncbi.nlm.nih.gov/12748175/) “We also found little if any effect of REL1 down-regulation on the sedimentation coefficient or abundance of the RNA ligase-containing L-complex (Aphasizhev, R., Aphasizheva, I., Nelson, R. E., Gao, G., Simpson, A. M., Kang, X., Falick, A. M., Sbicego, S., and Simpson, L. (2003) EMBO J. 22, 913-924), suggesting that the inhibition of both insertion and deletion editing was not due to a disruption of the L-complex. Together with the evidence that down-regulation of REL2 has no effect on cell growth or on RNA editing in vivo or in vitro, these data suggest that the REL1 RNA ligase may be active in vivo in both U-insertion and U-deletion editing.” The sedimentation and abundance measurements address gross disruption of the L-complex. The procyclic phenotype does not assign individual insertion sites to REL1.
