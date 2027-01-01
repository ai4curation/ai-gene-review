# ARL6IP1 (ARMER, Q15041)

## 2027-01-01 | ER shape and turnover

### What the protein does

Reconstitution separates curvature generation from passive localization to curved surfaces [source: PMID:24262037 "Arl6IP1 constricted liposomes into tubules."]. The authors found that this activity required short hairpins. The membrane bending activity term GO:0180020 captures the biophysical step more directly than identical protein binding. The latter has its own evidence, including the split-Venus homodimers in PMID:37225994. I leave the exact number of spans open given the four predicted spans in PMID:12754298 and the alternative topology proposed in PMID:24076029. The three UniProt splice forms have no established division of these roles.

Two experiments link curvature to turnover. Purified ARL6IP1 reshapes liposomes (PMID:37225994, Fig. 2), and its ubiquitination enhances membrane remodeling in complexes with FAM134B (Fig. 4). In patient cells and mouse cells the authors report [source: PMID:37225994 "incomplete budding of ER membranes and severe impairment of ER-phagy flux"]. This combination supports a physical role in forming the ER membrane buds that undergo selective turnover. The flux phenotype alone would not identify that step. The receptor role remains with FAM134B [source: PMID:37225994 "ARL6IP1 did not bind LC3 proteins"].

I checked QuickGO for GO:0061709 (reticulophagy). It falls under selective autophagy, separate from tubular network organization. Human RETREG1, RETREG3 and RTN3 carry IMP annotations for this process. These comparators share membrane-shaping features, but their receptor functions cannot be transferred to ARL6IP1. The basis for proposing participation here is the measured remodeling activity within the FAM134B complex. No Q15041 entry was found in the local GO-CAM index. The PTHR20952 PAINT record for reticulophagy at PTN008367938 pertains to a different branch. I have not transferred that assertion.

The INPP5K interaction is supported by co-precipitation and recruitment experiments (PMID:30087126, Fig. 2) [source: PMID:30087126 "recruitment of INPP5K to the ER is mediated by ARL6IP1"]. This supports phosphatase binding across the three Q9BT40 rows. Atlastin binding has direct biochemical support [source: PMID:24262037 "binds to atlastin, a GTPase that mediates the formation of the tubular ER network"]. The GOA partner Q6PST4 is rat ATL1. TMEM33 binding is supported separately by PMID:25612671. The reported suppression of reticulon 4C tubulation does not establish the same effect on ARL6IP1.

### Transfer and assay limits

The updated PANTHER 19.0 tree places Q15041 under PTN002325361 (Eumetazoa). The four new ER membrane, tubular network, formation and organization transfers agree with primary experiments. The human seed contributes to the ancestral inference. Endogenous staining also confirms [source: PMID:35346366 "localisation of the endogenous ARL6IP1 protein to the tubular ER"]. The old membrane and two PTN002719799 rows are absent from this GOA snapshot. Their withdrawal alone gives no verdict on the experiments.

QuickGO mouse donor Q9JKW0 links Sec61 membership, cotranslational targeting and cytosol to PMID:10508919. The abstract reports [source: PMID:10508919 "a stable association between ARL-6 and SEC61beta in COS cells"]. ARL-6 is the interacting GTPase. I could not verify the full-text basis for the ARL6IP1 annotations, so both historical process/complex transfers and the two remaining Sec61/cytosol transfers are undecided. Intracytoplasmic membranes (PMID:10995579) do not establish a soluble pool.

The EAAC1 effect depends on the addicsin interaction and phorbol ester stimulation in C6BU-1 cells (PMID:18684713). The measured change was in apparent affinity. ARMER expression protected HT1080 cells, although [source: PMID:12754298 "it does not inhibit cytochrome c release or cleavage of caspase-9 itself"]. These are conditional effects. Neither establishes a transporter or caspase active site on ARL6IP1.

SPG61 is associated with biallelic ARL6IP1 variants (PMID:24482476, PMID:37225994). The later candidate-gene cohort (PMID:30237576) does not by itself resolve the significance of each allele. UniProt flags the reported 38–203 deletion as uncertain.

### Interaction audit

The archived GOA contained 134 records. Five new records and 13 withdrawals yield 126 current records. Nine withdrawn rows are human–yeast pairs from PMID:27107014. Their assay context does not imply endogenous partners. Both part_of and located_in are retained for the ER membrane experiment in PMID:24262037.

I checked all 111 current and historical IPI contexts, including self-association. The [IntAct MITAB query](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:Q15041?format=tab27&firstResult=0&maxResults=400) matched 107 by PMID and exact partner accession, including partner isoform suffixes. The assay identifiers in the reviews exemplify the matching records. For PMID:21516116, [Supplementary Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC3188388.1/NIHMS285531-supplement-1.pdf) pairs GeneID 23204 with 6642 (SNX1) and 80221 (ACSF2). The two remaining pairs are the ATL1 and TMEM33 studies above. Inherited title excerpts identify the screens. The pair evidence comes from interaction records or primary experiments. A screen alone does not establish that a partner's molecular activity is a function of ARL6IP1.

## 2027-01-01 | PR 11608 follow-up

The root organelle remains informative under the [organelles policy](../../../projects/ORGANELLES.md). I checked the [SL-0095 mapping](https://www.uniprot.org/locations/SL-0095) and the mouse Q9JKW0 entry. The mouse ER assignment cites PMID:18684713 with experimental evidence in UniProt and IDA in QuickGO. Its ER membrane annotation separately cites human Q15041 by similarity. The latter is not independent evidence. The human HPA assay resolves the organelle, with the hairpin and tubular network results providing additional detail.

The paper titles remain in references. I removed citation-line and title-only excerpts as evidence for specific pairs and moved the core shaping excerpt to membrane bending. The single full-text request on the active Sec61 transfer covers all four uncertainties linked to PMID:10508919.
