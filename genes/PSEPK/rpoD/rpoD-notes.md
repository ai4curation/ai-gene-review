# RpoD: sigma-factor evidence and experimental limits

Q88QU7 / PP_0387 is the KT2440 primary sigma factor. HAMAP MF_00963 supports RpoD/SigA family membership, exponential-growth sigma function, cytoplasm and an HTH DNA-binding feature at 576–595. These curated classifications are conserved-function evidence, not measurements of purified KT2440 RpoD.

The old review treated sigma and DNA-binding TF activities as mutually exclusive and placed invented UniProt paraphrases under GO_REF identifiers. The revised evidence quotes the actual retained UniProt function/family/features. The two overlapping core descriptions are consolidated into promoter-selective sigma activity.

[PMID:36748579](https://pmc.ncbi.nlm.nih.gov/articles/PMC9993120/) experimentally maps K1-T6SS transcription starts and reports sigma-70-like promoter sequences in KT2440. The Results infer sigma-70 dependence from promoter features. No RpoD occupancy or specific RpoD perturbation was verified. No direct RpoD–T6SS edge or secretion process annotation is added. The genome paper PMID:12534463 supplies locus context, not a sigma activity assay.

## 2026-12-17 sigma-factor review

Live QuickGO checks establish that GO:0016987 sigma factor activity is an `is_a` descendant of GO:0003700, but not of GO:0003677 or GO:0043565. GO:0043565 is a descendant of GO:0003677. GO:2000142 is a descendant of GO:0006355 and GO:0010468. The binding refinement therefore uses sequence-specific DNA binding; the TF refinement uses sigma activity. Promoter recognition occurs in the RNA-polymerase holoenzyme and does not assert autonomous binding by isolated sigma.

Checked endpoints: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0016987/ancestors?relations=is_a ; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0043565/ancestors?relations=is_a ; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:2000142/ancestors?relations=is_a .

The existing UniProt, GOA and genuine Falcon reports/artifacts were reused verbatim. No provider regeneration was attempted. FEBA was attempted for this gene but neither local nor remote data was reachable, so no artifact was created and no negative phenotype result is inferred. The annotation-reviewer consultant independently checked the biology, ontology relationships and primary evidence. All original GOA row payloads are preserved. Historical authored NEW proposals are assessed separately.

## 2026-12-18 PR review follow-up

The binding refinement is now GO:0001046 core promoter sequence-specific DNA binding. QuickGO confirms it is an `is_a` descendant of both GO:0043565 and GO:0003677; the earlier broader replacement is superseded. The row's UniRule UR000184638 maps to HAMAP MF_00963 (`information.oldRuleNum`), independently confirming the source chain. The initiation-site function and sigma-family recognition features support core-promoter recognition within holoenzyme, without claiming autonomous sigma binding. Gene-specific function support is retained alongside the generic sigma mechanism.

Checked: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0001046/ancestors?relations=is_a and https://rest.uniprot.org/unirule/UR000184638.json .
