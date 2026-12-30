# AMP deaminase in Cryptosporidium parvum Iowa II

The 846-residue protein Q5CR69 has the AMP deaminase signature IPR006329, the shared active site IPR006650 and PANTHER subfamily PTHR11359:SF0. KEGG places cgd4_1890 in K01490 (AMP deaminase, EC 3.5.4.6). The predicted reaction converts AMP to IMP and releases ammonium. The C. parvum pathway study supplies organism-level context. [PMID:14973196 "We further show that the purine metabolism in C. parvum follows a highly streamlined pathway."]

## Substrate assignment

Meyer and colleagues characterized the Saccharomyces cerevisiae AMD gene. [PMID:2690949 "The structural gene for AMP deaminase (AMD) from Saccharomyces cerevisiae has been cloned and characterized. A yeast strain deficient in AMP deaminase activity was produced and shown to be deficient in AMP deaminase protein by Western blot analysis."] The reviewed Amd1 record P15274 cites this study for RHEA:14777. The yeast purine-balance study identifies the product. [PMID:19635936 "AMP deaminase (AMPD) is such an interconversion enzyme that allows IMP synthesis from AMP."] The closer apicomplexan comparison comes from a Plasmodium AMPD complementation study in yeast. [PMID:31132185 "Here, we present the first report on AMPD from Plasmodium, the causative agent of malaria. The recombinant enzyme expressed in Saccharomyces cerevisiae was studied using functional complementation assay and residues vital for enzyme activity have been identified."] I found no substrate assay on Q5CR69 in searches for cgd4_1890, Q5CR69, and Cryptosporidium parvum AMP deaminase.

Q5CR69 carries a different reaction in its UniProt catalytic comment. PROSITE-ProRule PRU10104 uses PS00485, a signature shared by adenosine and AMP deaminases, and assigns the nucleoside reaction (RHEA:24408). The AMP-specific InterPro signature, SF0 placement and KEGG assignment support checking that rule's scope. A possible secondary activity on adenosine remains unmeasured.

## TreeGrafter and compartment

The graft joins P. falciparum Q8IE53 at PTN000888303. PAINT assigns AMP deaminase activity, IMP biosynthesis and AMP metabolism at the eukaryotic root. The fungal loss at PTN000144681 belongs to a separate lineage. The accompanying mapping record preserves both releases bracketing the July 2026 GOA row, the December release, and the root-to-leaf path. All three exports omit GO:0005829 at this leaf. The available family PAINT table has no cytosol gain.

Figure 2C shows cytosolic fluorescence from an inactive tagged P. berghei enzyme. [PMID:31132185 "Drug-resistant parasites were obtained, genotyped (Fig. 2A) and a diffused cytosolic localization was observed (Fig. 2C). ... Localization of episomally expressed PbAMPD_H245A/H247A_GFP in P. berghei."] This provides a compartment hypothesis for Iowa II. A localization measurement on the native Iowa II protein remains outstanding. The protein's role in adenylate metabolism alone cannot identify the compartment.
