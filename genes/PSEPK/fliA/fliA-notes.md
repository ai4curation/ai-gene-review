# fliA review notes

## Description cleanup note

The YAML `description` field was revised to keep it as a standalone biological summary. Project-specific curation framing moved here instead.

- Moved out of the YAML description: curation should emphasize sigma factor activity and transcription initiation rather than RNA polymerase catalytic activity.


## 2026-11-06 comparative flagellar audit

Reviewed every existing annotation and the biological summary/core functions. Original annotation payloads, including historical NEW proposals, are preserved. Family/domain evidence supports conserved structural assignments; comparative Salmonella or other bacterial assays are not presented as KT2440 experiments. Exact subunit counts and interaction geometries are not transferred as target measurements.

PMID:27663176 provides native promoter-mutation evidence for bifA transcriptional control, beyond the flagellar transcription program. The sigma activity includes promoter recognition within RNA polymerase; generic DNA binding is refined, not treated as false. BifA enzymatic c-di-GMP hydrolysis is not assigned to FliA.

## Primary target and participation audit

[PMID:27663176](https://pmc.ncbi.nlm.nih.gov/articles/PMC5300878/) measures native KT2440 fliA deletion/overexpression, bifA promoter activity, transcription starts and promoter mutations. The -10 and spacer mutations lose their effect in the deletion background; the -35 mutation has no obvious effect. The functional activating edge is strong, but physical binding was not assayed, so the sidecar uses `directness: unresolved` under the project's binding-plus-function definition. A proposed RpoD contribution is explicitly left for further verification in the paper and is not made into a second edge.

The target is bifA / PP_0914 / Q88PD6. [PMID:25870874](https://pubmed.ncbi.nlm.nih.gov/25870874/) explicitly identifies PP0914 as BifA in KT2442; the retained proteome metadata independently resolves that locus to Q88PD6. PP_1595 is uppS and must not be substituted. The later FliA promoter experiments themselves use KT2440.

The historical authored NEW GO:0044780 bacterial-type flagellum assembly is withdrawn, and its duplicated core entry removed: FliA selects promoters but does not build the motor complex. The biological flagellar program remains in the description and regulatory context. No broad replacement process is manufactured. BifA catalyses c-di-GMP degradation; its activity is not assigned to FliA. Existing RNA-polymerase catalytic activity remains REMOVE. The old note's DNA-binding-to-sigma refinement is superseded by the valid DNA-binding descendant refinement above.

## 2026-12-17 sigma-factor review

Live QuickGO checks establish that GO:0016987 sigma factor activity is an `is_a` descendant of GO:0003700, but not of GO:0003677 or GO:0043565. GO:0043565 is a descendant of GO:0003677. GO:2000142 is a descendant of GO:0006355 and GO:0010468. The binding refinement therefore uses sequence-specific DNA binding; the TF refinement uses sigma activity. Promoter recognition occurs in the RNA-polymerase holoenzyme and does not assert autonomous binding by isolated sigma.

Checked endpoints: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0016987/ancestors?relations=is_a ; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0043565/ancestors?relations=is_a ; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:2000142/ancestors?relations=is_a .

The existing UniProt, GOA and genuine Falcon reports/artifacts were reused verbatim. No provider regeneration was attempted. FEBA was attempted for this gene but neither local nor remote data was reachable, so no artifact was created and no negative phenotype result is inferred. The annotation-reviewer consultant independently checked the biology, ontology relationships and primary evidence. All original GOA row payloads are preserved. Historical authored NEW proposals are assessed separately.

## 2026-12-18 PR review follow-up

The binding refinement is now GO:0001046 core promoter sequence-specific DNA binding. QuickGO confirms it is an `is_a` descendant of both GO:0043565 and GO:0003677; the earlier broader replacement is superseded. The row's UniRule UR000184434 maps to HAMAP MF_00962 (`information.oldRuleNum`), independently confirming the source chain. The initiation-site function and sigma-family recognition features support core-promoter recognition within holoenzyme, without claiming autonomous sigma binding. Gene-specific function support is retained alongside the generic sigma mechanism.

Checked: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0001046/ancestors?relations=is_a and https://rest.uniprot.org/unirule/UR000184434.json .

[PMID:34859548](https://enviromicro-journals.onlinelibrary.wiley.com/doi/full/10.1111/1462-2920.15857) was already cached as an abstract; its publisher full text was checked without altering that cache. KT2442 gain-of-function promoter assays support NEW/IC GO:1902210 for regulation of assembly. The previous decision against a replacement process is superseded. GO:0044780 stays withdrawn; the bifA edge retains unresolved physical directness. The same-role FleQ comparator carries GO:1902210.
