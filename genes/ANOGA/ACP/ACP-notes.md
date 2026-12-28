# Anopheles gambiae ACP (AGAP002430)

## Which product was tested?

The UniProt entry Q5TTQ9 lists the numeric gene name 3290616 and the VectorBase locus AGAP002430. Hansen et al. identify XP_563757 as the precursor in the text introducing Figure 3. UniParc UPI0000245C1E links XP_563757.1 and Q5TTQ9 to the same 113-residue sequence. In the committed flat file, residues 32–41 read QVTFSRDWNA, immediately after the predicted signal peptide (1–31) and before GKR (42–44). The glycine and dibasic site are consistent with amidation and processing. The 32–113 UniProt CHAIN feature describes the product after signal-peptide removal. The receptor assay used the shorter, N-terminally cyclized and C-terminally amidated decapeptide. [Hansen et al., Figures 3, 4 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC2856281/#F3) · [UniParc](https://www.uniprot.org/uniparc/UPI0000245C1E) · [Q5TTQ9 features and sequence](ACP-uniprot.txt)

## Evidence for the ligand and its action

Kaufmann and Brown called the peptide Anoga-AKH-II. HPLC and radioimmunoassay identified it in female head extracts. Their antibody also recognized Anoga-AKH-I, so the shared staining cannot identify individual cells as ACP-producing. [PMID:16731343 “Anoga-AKH-II was detected only in heads.”](https://pubmed.ncbi.nlm.nih.gov/16731343/)

Hansen et al. distinguished the three signaling systems experimentally. In Hansen et al. Figure 6A, adding mature ACP to intact cells expressing the Anopheles variant-A receptor elicited a response. Figure 6B shows the dose dependence. Panels C and D test the AKH and corazonin receptors. These experiments identify the cognate receptor for the earlier Anoga-AKH-II sequence. The local publication cache includes the abstract. We checked the precursor and variant-specific assignments against the published Results and figures. [PMID:20068045, Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC2856281/#F6)

The endogenous physiological response in Anopheles remains open. Kaufmann and Brown compared synthetic Anoga-AKH-I and Anoga-AKH-II in adult females. The carbohydrate mobilization and flight effect belonged to Anoga-AKH-I. [PMID:18062987 “Anoga-AKH-II had no effect on carbohydrate or lipid levels or flight performance, thus its function remains unknown.”](https://pubmed.ncbi.nlm.nih.gov/18062987/)

## Annotation coverage

The three QuickGO rows cite two InterPro signatures for hormone activity, a subcellular-location mapping and signature for extracellular region, and an inference from hormone activity for signal transduction. The dose response measures ligand activity. The native site of action remains unresolved, so the proposed function is neuropeptide activity (GO:0160041). GO defines neuropeptide receptor binding (GO:0071855) as part of that activity. Figure 6 measures activation rather than binding affinity. [GO neuropeptide activity](https://amigo.geneontology.org/amigo/term/GO:0160041) · [Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC2856281/#F6)

For ACP, the GO:0007165 signal-transduction row derives solely from GO:0005179 hormone activity. That premise identifies neither the ligand class nor the pathway. We mark the term TOO_GENERAL and propose GO:0007218 separately from ACP's receptor evidence. The *Anopheles* CRZ review refines its electronic row to GO:0007218 with MODIFY, citing activation of the corazonin receptor. Its electronic premise is already neuropeptide hormone activity (GO:0005184). The *Aedes* Crz review also separates the pathway proposal from the general electronic row. [Anopheles CRZ review](../CRZ/CRZ-ai-review.yaml) · [Aedes Crz review](../../AEDAE/Crz/Crz-ai-review.yaml)

The same-species comparators sNPF and PBAN both carry GO:0007218. These assignments support the use of the pathway term for a ligand. ACP's evidence comes from the reciprocal receptor selectivity assay. [Anopheles sNPF annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB:A0SIF1) · [Anopheles PBAN annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB:Q7PTL2)

The UniProt entry has no PANTHER family assignment. Anopheles is represented in PAINT, so the absence of an IBA on this precursor alone does not identify a missing propagation. [InterPro2GO](../../../rules/arba/_interpro2go.txt) · [VectorBase coverage diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

The literature search covered PubMed, Europe PMC and the primary full text for Anopheles gambiae ACP, Anoga-AKH-II, AGAP002430, XP_563757 and the mature peptide sequence. The mosquito species and peptide identities were checked separately in each study. Falcon and Perplexity were unavailable. The primary literature was reviewed manually.
