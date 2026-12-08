# COL10A1 review notes

## Manual assessment: COL10A1

All 34 machine source objects, their order and 17 reference identities are retained. The seed has no alternative-product section. There are 35 decisions: 16 ACCEPT, 12 KEEP_AS_NON_CORE, six MODIFY and one NEW. The new assertion is calcium binding from a directly tested human NC1 construct, not an imported source assertion or a new process. The source index records literal interaction/product, donor, Reactome and target-table provenance; it is authored documentation, not independent experimental evidence.

### Matrix structure and calcium

The integrated core is extracellular matrix structural contribution by the type X homotrimer, coupled to matrix organization. The current GO:0030020 comment explicitly permits ECM collagens. Human proteomics verifies COL10A1 in ECM-enriched material but does not measure isolated tensile mechanics. Type X is not recast as a conventional fibrillar collagen: GO:0005599 itself distinguishes in-vitro hexagonal lattices from in-vivo fibril association. The original chick study reports matrix-associated type X and self-assembly of purified protein; only its complete abstract was accessible, and the PDF-only PMC record plus failed PDF retrieval are retained (PMID:1860888).

Selected original author-uploaded manuscript windows for PMID:11839302 were read in addition to the genuine abstract cache. The host is ResearchGate, with an author upload and apparent proof/manuscript header; this is not described as the final publisher PDF. The Methods use the human C-terminal 161-residue NC1 domain with an N-terminal His6 tag in E. coli TG-1. The 2-angstrom structure resolves residues 549–680; the tag and the first 28 construct residues are disordered. The structural calcium cluster is corroborated by inductively coupled plasma analysis after Chelex-treated-buffer dialysis and an EDTA pre-dialysis comparison. Bulk calcium abundance and the structural cluster are different measurements; no fixed native full-length stoichiometry is inferred.

This warrants non-core NEW GO:0005509, with no typed ancestor/descendant overlap among the 34 originals. Both narrower current descendants describe synaptic calcium buffering and do not fit. Calcium binding does not establish mineral nucleation, a mineralization process or a second core function. The human clinical W651R report supports skeletal involvement but is not a direct mutant-assembly experiment (PMID:8554571). The inherited trimer/organization/location assertions remain supported; historical PAINT trees and ancestral-node placement were not inspected.

### Positive binding, products and source granularity

Twelve binding assertions join to 39 literal positive 42-field interaction records: separate 2014 and 2020 sources and distinct isoforms are retained. Official product sequences and ROGIDs agree for the target and all partners. COL10A1 is the 680-residue precursor in these yeast two-hybrid records; mature secreted trimers and endogenous cell context were not demonstrated. The validated-Y2H records have neutral/neutral experimental roles, whereas array/pooling records may designate bait/prey; no uniform bait assignment is imposed. The 2014 dataset's orthogonal validation subsets do not establish pair-specific orthogonal validation for these interactions (PMIDs:25416956 and 32296183).

Five class refinements are source-scoped. Canonical BANP and BANP-2 retain positive binding and are refined to RNA polymerase II-specific DNA-binding transcription-factor binding. The complete original PMID:34234345 abstract directly establishes the mouse/human BANP CGI-promoter class; the 469-residue BANP-2 retains its BEN domain but alters other regions, so exact isoform activity and interface specificity remain untested. NRF1-4 retains its DNA-binding region despite an insertion within the broader activation region. ZNF410-3 retains its five DNA-binding zinc fingers despite its C-terminal deletion. These products support the same transcription-factor-binding class without assigning transcriptional regulation to COL10A1. MESD has an independently curated folding/transport chaperone function, supporting chaperone binding; the screen does not demonstrate that MESD folds collagen X.

The remaining seven positive binding assertions stay non-core under the campaign policy. VSNL1 is a calcium sensor, not calmodulin. SGTB cochaperone association with Hsp70 does not make SGTB an Hsp70 protein or independently establish the folding/transport activity required for a more precise class here. Ubiquilin shuttles are not the assembled proteasome; their positive canonical/isoform and cross-source assertions remain distinct. CIDEB lipid transfer during droplet fusion is not chemical catalysis merely because material is transferred. None of these associations is rejected solely because native compartments differ, nor used to invent a collagen nuclear/proteostasis pathway.

### Human proteomics and curated compartment models

The PMID:25037231 publisher Methods/Results and original Additional file 2 identify exact COL10A1/Q03692 as a collagen in normal/tumor/metastatic human tissue preparations. The complete data set records 41 aggregate unique peptides. Sequential extraction enriches insoluble ECM before mass spectrometry; it does not purify COL10A1 or establish the producing cell type. The selected main full cache stays byte-exact.

For PMID:28344315, protected main is an abstract; genuine full publisher HTML and the original supplementary Methods DOCX and Tables S2/S3 were independently recovered. The Methods describe human marrow-aspirate ECM enrichment, mass spectrometry and database/filtering scope. Exact Table S3 target rows support detection in healthy donors and one newly diagnosed myeloma preparation, with six distinct peptides across the full data set. Table S2's cohort-level signature differs from S3's raw observations, so no blanket absence in myeloma is claimed. These positive target identifications support matrix localization and collagen-class assignment, not a tensile experiment.

All nine selected Reactome summaries and actual physical-entity chains were read. The chains resolve to Q03692, including extracellular type X substrates/ligands and ER-luminal assembly/secretion entities. Repeated graph paths are not independent experiments. The five ER-lumen annotations are retained as biosynthetic locations, outside the mature ECM core. No hydroxylase, P4HB oxidoreductase, protease or DDR2 kinase activity is attributed to the collagen substrate/ligand.

The complete collagen-family review abstract for PMID:17876790 was read, but its target-specific passage was not recovered. The reference link remains UNVERIFIED; independent direct human proteomics supports retention of the original ECM assertion without asserting miscitation or rewriting the machine EXP source.

### PAINT, access and preservation

Current donor tracing resolves the original source identifiers, including non-UniProt identifiers through exact official cross-references. Eighty-two source-entity/term joins contain 291 literal current records. Zero matching current records and inferred-only matches are recorded explicitly. These current records do not reconstruct a historical IBD or justify challenging an ancestral node by donor count. COL10A1 self-evidence is legitimate experimental grounding, not circularity. No current PANTHER family refresh replaces the protected main variant.

PMID:25416956 has a protected partial main cache plus a separate genuinely fetched full read variant; PMID:32296183 was read in its actual Results/Discussion and validation-legend scope, not described as a complete Methods recovery. Selected shared publication, Reactome, PANTHER and GO-CAM bytes remain exact.

No figure pixels were inspected for PMID:11839302, and no complete Methods read is claimed for PMID:1860888 or PMID:34234345. The source index and immutable read ledger preserve the actual access boundaries.

## Follow-up to PR #4916

### Binding classes and the campaign instruction

The [campaign Curation instructions](https://github.com/ai4curation/ai-gene-review/blob/905a35aeb3efd4a8b4c14248748f25ba8a7e358f/projects/CLINGEN_MENDELIAN.md#curation-instructions) explicitly give the user's override: retain supported generic protein-binding assertions as non-core unless a specific supported replacement is available. The instruction is present at the authenticated main revision; it is not inferred from enum availability. Seven positive generic associations therefore remain non-core. The stored raw records retain their evidence codes, references, partner products and assay features.

The four transcription-factor-binding refinements combine the measured positive pair with independent evidence about the bound partner. The screen does not need to rediscover the partner's already established biochemical class, and the class evidence does not substitute for inspecting the interaction. This applies the campaign requirement for an evidence-backed specific term without inferring a molecular activity from association alone. [GO:0061629](https://www.ebi.ac.uk/QuickGO/term/GO:0061629) defines the bound protein class, rather than requiring transcriptional regulation by the binding protein. An endogenous nuclear encounter is not established here. All 18 records for the five challenged class pairs are positive human-sequence yeast two-hybrid results: three each for canonical BANP, MESD, NRF1-4 and ZNF410-3, and six for BANP-2. These include array/pooling/validated assay records, not 18 independent native interaction validations. The COL10A1 sequence is its 680-residue precursor, not an experimentally isolated mature extracellular trimer.

The independent class support remains explicit: the available complete PMID:34234345 abstract establishes human/mouse BANP CGI-promoter transcriptional activity. Official BANP-2 sequence edits retain the BEN domain; NRF1-4 retains its DNA-binding region while changing part of the activation region; ZNF410-3 retains all five annotated DNA-binding fingers. These exact products are sequence/ROGID authenticated, but no exact-variant transcriptional assay or interaction interface is claimed. [MESD Q14696](https://www.uniprot.org/uniprotkb/Q14696/entry) has independently curated folding/transport chaperone activity, which fits GO:0051087. That class refinement does not imply MESD folds collagen X. Global orthogonal validation rates in the screen papers are not assigned to these individual pairs.

### Type X structural role

The current [GO:0030020 comment](https://www.ebi.ac.uk/QuickGO/term/GO:0030020) explicitly states: “Extracellular matrix collagen proteins may be annotated to this term.” This convention and positive type-X assembly evidence support the three existing classifications and the single matrix structural core. The human proteomic target detections do not become mechanical assays, and the inherited PAINT assertion is not rejected from donor count or absence of an isolated tensile test. The full historical PAINT tree remains uninspected.

The human isolated NC1 study and the complete available chick self-assembly abstract have distinct scope. Neither proves full-length human tensile modulus or requires type X to have the architecture of a major fibrillar collagen. The current GO:0005599 comment likewise distinguishes in-vitro lattice formation from in-vivo fibril association. The human manuscript windows and chick abstract support assembly at their respective construct and species scopes.

### Developmental specificity and calcium

The description now includes the hypertrophic-chondrocyte context from the official COL10A1 record and the dominant Schmid metaphyseal chondrodysplasia relationship from the clinical source. It does not attribute tissue-expression evidence to the PMID:8554571 abstract. The source-specific skeletal-development assertion remains: structural participation can support a developmental role, but the available clinical/assembly evidence does not resolve the narrower cartilage-to-bone conversion or cartilage-development process. No new mineralization process is inferred from expression or disease alone.

[UniProt Q03692](https://www.uniprot.org/uniprotkb/Q03692/entry) lists calcium-coordinating residues 626, 627, 633 and 634. All these features refer to PMID:11839302/PDB 1GR3, so this is corroborating annotation of the same original structural result, not an independent second experiment. The existing non-core calcium-binding assertion retains the isolated human construct and no mineral-nucleation or native stoichiometry claim.
## 2026-12-06 LIGANDS_IN_SIGNALING: DDR2 ligand

Collagen X is a DDR2 ligand: "Collagen X bound to the DDR2 extracellular domain with high affinity and stimulated DDR2 autophosphorylation, the first step in transmembrane signalling." [PMID:16806867].

This adds NEW receptor ligand activity (GO:0048018, enables) and NEW involved_in collagen-activated tyrosine kinase receptor signaling (GO:0038063), both IC, with a matching core function. The qualifier is enables, as for COL1A1, because collagen X is an alpha-1(X) homotrimer. The evidence code is IC rather than IDA because the collagen X in that study may not be human.

Comparator check: QuickGO by term id (GO:0038063, human, exact; 26 hits) lists the collagen IV chains COL4A2 and COL4A6 by IBA in the same ligand role.
