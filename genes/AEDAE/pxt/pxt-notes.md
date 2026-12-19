# Aedes aegypti chorion peroxidase (pxt, HPX8C)

## Identity and localization

P82600 is the reviewed chorion peroxidase encoded by AAEL004386. Li, Kim and Li matched peptides from the active ovarian chorion fraction to the cloned cDNA and localized the enzyme histochemically to the chorion. The mature enzyme is proteolytically processed. [PMID:15522615](https://pubmed.ncbi.nlm.nih.gov/15522615/)

Marinotti et al. independently recovered HPX8C in the whole-eggshell digest. Additional file 2, worksheet 1, row 46 identifies AAEL004386-PA as HPX8C/PXT. Row 91 identifies the distinct AAEL004390-PA as HPX8B. Recovery of both proteins from this preparation does not assign the purified enzyme's activity to both paralogs. [PMID:24707823](https://pubmed.ncbi.nlm.nih.gov/24707823/) and [Additional file 2](https://static-content.springer.com/esm/art%3A10.1186%2F1471-213X-14-15/MediaObjects/12861_2013_766_MOESM2_ESM.xlsx)

## Reaction and physiological role

Li, Hodgeman and Christensen found peroxidase in the mature egg chorion and detected dityrosine and trityrosine in hydrolyzed hardened chorion. They distinguished peroxidase-mediated protein cross-linking from phenoloxidase-mediated melanization. The native fraction contained both enzymes. [PMID:8900599](https://pubmed.ncbi.nlm.nih.gov/8900599/)

Han, Li and Li purified the chorion enzyme. Its Soret spectrum identified a heme prosthetic group. Guaiacol and tyrosine supplied phenolic donors for peroxide-dependent oxidation. The purified enzyme formed dityrosine from polypeptide and chorion-protein substrates. This reaction matches the chemical definition of GO:0140825 (RHEA:56136). The enzyme oxidizes tyrosyl residues and the radicals couple to form the cross-link. The authors did not identify individual endogenous substrate proteins. [PMID:10871050, full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC2880325/)

Li and Li subsequently identified three major low-molecular-weight endochorion proteins and attributed their irreversible insolubilization after oviposition to peroxidase-mediated cross-linking. These are candidate endogenous substrates. The remaining question concerns the individual tyrosyl cross-links attributable to HPX8C in the intact chorion. [PMID:17098170](https://pubmed.ncbi.nlm.nih.gov/17098170/)

The same enzyme can also generate peroxide during NADH oxidation in vitro. Han and colleagues proposed that this reaction might supply peroxide locally for hardening. Their experiments do not establish its contribution to peroxide production in intact eggs. The native chorion and purified-enzyme studies establish shell biochemistry. They do not demonstrate a cellular response to oxidative stress or a protective detoxification function. [PMID:11042391](https://pubmed.ncbi.nlm.nih.gov/11042391/)

## Electronic mappings

The InterPro2GO release maps IPR010255 to peroxidase activity, heme binding and response to oxidative stress. Only the first two conclusions are directly supported for the purified mosquito protein. The combined GO:0098869 annotation lists the two peroxidase activities as its premises. The chemistry of using hydrogen peroxide as an acceptor does not establish why a cell uses the reaction.

The four ARBA rule records were checked against the downloaded annotations. ARBA00026397 emits GO:0003006, ARBA00028215 emits GO:0022412, ARBA00028539 emits GO:0048646 and ARBA00027128 emits GO:0005576. QuickGO's is_a/part_of ancestors of GO:0007306 include all three biological process terms. The corresponding ancestors of GO:0042600 include GO:0005576. The ARBA conclusions describe the general processes and location. The mosquito experiments identify the specific assembly process and extracellular structure. [UniProt ARBA](https://www.uniprot.org/arba) and [QuickGO ontology](https://www.ebi.ac.uk/QuickGO/term/GO:0007306)

## Candidate PAINT request

Assess coverage of Aedes P82600 for GO:0004601 in PTHR11475. The local PAINT table records a positive IBD at root PTN000158755. Both Anopheles gambiae Q7QH73 and Drosophila melanogaster Q9VEG6 receive GO:0004601 IBAs from that node in QuickGO. In the PANTHER v20 tree, the Anopheles leaf is PTN001352513, also the TreeGrafter identifier on the Aedes IEA. There is no Aedes leaf among the 296 leaves in that reference tree and no IBA in the 14-row Aedes annotation file. This is a coverage request for the reference-set curators. The Aedes experiment already establishes the activity. No transfer of the egg-specific process or of a paralog's activity is requested. [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11475) and [QuickGO comparator annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ7QH73%2CUniProtKB%3AQ9VEG6&goId=GO%3A0004601)

The literature assessment above was performed manually. Falcon and the Perplexity fallback were unavailable in the session. The purified-enzyme paper was checked in full text, and the HPX8C identification was checked against the primary proteomics spreadsheet.
