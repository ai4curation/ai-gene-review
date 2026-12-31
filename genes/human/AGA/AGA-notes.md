# AGA notes

Deep research (`just deep-research-falcon human AGA`) timed out after 600 s ("All providers failed"),
so the literature work was done manually with PubMed and the cached `publications/` files.

## Function
- Lysosomal glycosylasparaginase (EC 3.5.1.26), Ntn-hydrolase: [source: PMID:1281977 "which hydrolyses the asparagine to N-acetylglucosamine linkages of glycoproteins and glycopeptides"].
- Disease mechanism: [source: PMID:27906067 "AGU is caused by deficient activity of the lysosomal enzyme glycosylasparaginase that cleaves the N-glycosidic bond between the L-asparagine and N-acetylglucosamine moieties of GlcNAc-Asn."]
- Autoproteolytic activation: [source: PMID:14616088 "the critical nucleophile functions both as the catalytic and autocatalytic residue"]; [source: PMID:8776587 "suggest that the driving mechanism of AGA precursor cleavage is autocatalytic"]. Activation cleavage occurs in the ER [source: PMID:8776587 "specifically prevents the proteolytic activation cleavage of AGA in the endoplasmic reticulum (ER)"].
- Finnish founder C163S abolishes activity and processing [source: PMID:1904874 "Expression studies in COS-1 cells revealed only the Cys163----Ser mutation caused a deficiency of glycosylasparaginase activity."].
- Core fucose must be removed by FUCA1 first (see FUCA1 notes, PMID:27491075).

## Annotation notes
- Protein-binding rows from HuRI / neurodegeneration Y2H interactome removed as uninformative.
- IBA is_active_in cytoplasm (PTN000022481) marked over-annotated; node not inspected in detail.
- NEW: glycoprotein catabolic process (GO:0006516) and protein autoprocessing (GO:0016540).
- Module: `modules/lysosomal_glycoprotein_degradation.yaml`.


## 2026-12-27 evidence audit

The provider-generated Falcon report dated 2026-10-11 is now present. The earlier timeout entry above records the earlier attempt; it does not describe the available report. Provider output, GOA and UniProt inputs were preserved unchanged.

AGA has one physiological core: lysosomal hydrolysis of glycoasparagines released during N-glycoprotein degradation. The description now distinguishes those substrates from intact glycoproteins or arbitrary glycopeptides. The purified-human-enzyme assay measured GlcNAc release from aspartylglucosamine [source: PMID:1281977 "Enzyme activity was followed by measuring colorimetrically the N-acetylglucosamine released from aspartylglucosamine at 56 degrees C."]. Core alpha1,6-fucose prevents cleavage until defucosylation; this applies to fucosylated substrates rather than every substrate [source: PMID:9134428 "After removal of the alpha 1-->6-linked fucose from the compound by alpha-fucosidase, the residual GlcNAc-Asn was rapidly hydrolyzed by glycosylasparaginase."]. The primary paper establishes alpha-fucosidase action without itself identifying a human FUCA1 construct.

Human precursor activation occurs by self-cleavage in the ER [PMID:14616088; PMID:8776587]. UniProt places the beta-chain nucleophile at precursor Thr206; the alpha/beta chains are proteolytic products, not alternative isoforms. The supplied UniProt record has no ALTERNATIVE PRODUCTS section. The crystal structure supports two alpha/beta pairs [PMID:8846222]. Original Cys163Ser numbering is retained [PMID:1703489; PMID:1904874]. PMID:2401370 has an erratum (PMID:2265705) correcting sequence characters, without withdrawing its precursor/subunit conclusion.

### Annotation decisions and accessible evidence

All 21 native annotation contexts retain their original term, evidence, reference, qualifier and donor fields. Four contexts remain UNDECIDED with focused full-text requests: the three PMID:32814053 interaction rows and the AGA-specific extracellular proteomics row from PMID:25645918. Missing accessible AGA-specific assay evidence does not contradict the original curator. The HuRI protein-binding row is removed as uninformative, based on the accessible full paper and exact IntAct pair records, without denying the interaction.

Publication-specific IntAct queries (`id:P20933 AND pubid:32296183` and `id:P20933 AND pubid:32814053`) verified these records on 2026-12-27:

| AGA partner | PMID | IntAct records |
| --- | --- | --- |
| KRTAP1-3 / Q8IUG1 | 32296183 | EBI-24932183, EBI-23064427, EBI-24435895 |
| KIF1B / O60333-2 | 32814053 | EBI-26069111, EBI-26223250, EBI-25914282 |
| WFS1 / O76024 | 32814053 | EBI-26051728, EBI-26205875, EBI-25896594 |
| NEFL / P07196 | 32814053 | EBI-25877279, EBI-26187021, EBI-26032874 |

The records describe pooling, array and validated two-hybrid assays. They identify the pairs but do not replace inaccessible primary biological context for PMID:32814053. Query endpoint: https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/.

Reactome R-HSA-6798751 links granule input set R-HSA-6798742, which explicitly contains AGA entity R-HSA-6798769, to extracellular output set R-HSA-6806184. Its location assertions are retained as non-core. These cargo observations do not demonstrate that AGA catalyses or regulates degranulation. The individual output-member page did not render; this conclusion relies on the reaction and input-set membership, not a claimed inspection of that unavailable page.

Cytoplasm and hydrolase activity are TOO_GENERAL rather than replaced using unrelated experimental evidence. QuickGO ancestry confirms lysosome under cytoplasm and glycosylasparaginase activity under hydrolase activity. InterPro IPR000246 includes both EC 3.5.1.26 and EC 3.5.1.1 enzymes; its broad hydrolase mapping does not itself justify a substrate-specific replacement (https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000246/).

### Phylogeny and proposed process checks

Native `AGA-phylo.yaml` was generated from the official archived PANTHER 19 topology and retained release-19 node mapping and PAINT assertions. Human AGA is PTN002468873 in PTHR10188:SF6, within the activity IBD PTN000022530 (Eukaryota), lysosome IBD PTN000809985 (Eumetazoa), and broad cytoplasm IBD PTN000022481 (Archaea-Eukaryota). All cited seeds resolve, AGA is within each seed clade, and no PAINT loss is recorded on these paths. Self-seeding is legitimate experimental evidence. No sequence alignment, identity, coverage or residue analysis was acquired; alignment_columns is zero. The archive API spelling HORIZ_TRANSFER is translated to the native parser's HORIZONTAL_TRANSFER event without inferring events. The existing family review's broader glycopeptide wording warrants a separate family audit; this gene change does not revise that family-wide assessment.

Both pre-existing NEW annotations are retained, with no additional NEW rows. AGA itself catalyses the glycoasparagine-hydrolysis step in GO:0006516 glycoprotein catabolic process and its precursor self-cleavage in GO:0016540 protein autoprocessing. The latter is maturation biology, outside the single catabolic core. Live QuickGO is_a/part_of ancestor checks found neither proposed term redundant with GO:0006517 protein deglycosylation or with each other. GO:0016540 is under proteolysis/protein maturation; its definition expressly includes self-processing.

Exact-term comparator queries used taxon 9606 and goUsage=exact. For GO:0006516, MAN2B1/O00754 had three annotations (PMIDs 16115860, 26048034, 8910458); NAGA/P17050 and NEU1/Q99519 had none. For GO:0016540, ASRGL1/Q7L266, TASP1/Q9H6P5 and GGT1/P19440 had none, but positive self-processing comparators included CTSL/P07711 (IDA, PMID:9468501), PIDD1/Q9HB75 (IDA, PMID:17159900) and PISD/Q9UG56 (IEA). These mixed results do not imply an excluded substrate role; the proposals rely on AGA performing the reactions itself. No more-specific GO:0035977 replacement is introduced from insufficient row-specific evidence. No P20933 match was found in `gocams/index.tsv` at base 8ce38e104048ad4e618beee0e4caf63dd6af4f49; this is a local-index result, not a claim of global absence.

Publication caches are abstract-only except the pre-existing full-text records explicitly identified as such. Limited claims use statements explicit in those abstracts; no full-text examination is implied. All quote and schema validation uses immutable source versions.

Independent scientific QA prompted reframing the proposed substrate experiment as an extension of the established core-fucose result, rather than a repetition of it. The native status is DRAFT while the extracellular IDA context remains UNDECIDED and the separately supported Reactome TAS context remains KEEP_AS_NON_CORE; this source-dependent difference is intentional and is not resolved by forcing a uniform decision.


## 2026-12-29 PR10786 feedback resolution

The extracellular IDA assessment is now KEEP_AS_NON_CORE. The main Table 2 of [PMID:25645918](https://pmc.ncbi.nlm.nih.gov/articles/pmid/25645918/) explicitly identifies aspartylglucosaminidase/P20933 in human sputum at Asn38 (54.1% paucimannosylation). Sample processing removed intact cells and insoluble material. This direct source-specific observation resolves the earlier uncertainty about whether AGA was identified. It does not establish an extracellular catalytic role or prove that AGA itself was tested for stimulus-dependent secretion. The full-text request is narrowed to supplementary peptide/spectrum details and AGA-specific stimulated release, rather than retaining the now-resolved identity question. Reactome granule cargo release is corroborating curated context.

GO:0006517 protein deglycosylation is restored to the single lysosomal catalytic core, matching both accepted experimental rows and the existing lysosomal-glycoprotein module. AGA performs the glycan-asparagine bond cleavage itself; the description remains explicit that glycoprotein-derived glycoasparagines, rather than intact folded glycoproteins, are the substrates. No native annotation identity, existing NEW row, isoform or phylogenetic source changed. The three unadjudicated interaction rows retain their evidence-access requests; an accessible generic binding result remains REMOVE under the project policy.

The native computed status is checked again after these revisions. The previous dated DRAFT assessment is preserved as history. Gene-scoped schema, strict terms, references, GOA/best practices, all canonical quotes, history and rendering are the validation scope; hosted checks are required again for the revised head.

Native forced publication refresh returned an abstract after PMC HTTP429; a separate Europe PMC full-text XML request returned HTTP500. The cache is still abstract-only. The main-table identification above was inspected in the indexed primary article by the read-only evidence reviewer; it is not represented as cached full text or as a verbatim abstract quotation.
