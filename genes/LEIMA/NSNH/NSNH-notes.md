# NSNH substrate and structure evidence

## Substrate preference

The assay used recombinant L. major protein. [Shi et al., PMID:10409664](https://pubmed.ncbi.nlm.nih.gov/10409664/) “The full-length cDNA for nucleoside hydrolase from Leishmania major was cloned and sequence analysis revealed that the L. major nucleoside hydrolase shares 78% sequence identity with the nonspecific nucleoside hydrolase from Crithidia fasciculata. The L. major enzyme was overexpressed in Escherichia coli and purified to over 95% homogeneity.”

The turnover ranking supports distinct inosine and uridine activities. [Shi et al., PMID:10409664](https://pubmed.ncbi.nlm.nih.gov/10409664/) “Relative values of k(cat) for the L. major enzyme with inosine, adenosine, guanosine, uridine, and cytidine as substrates are 100, 0.5, 0.5, 27 and 0.3; while those for the enzyme from C. fasciculata are 100, 15, 14, 510, and 36 for the same substrates.” These are relative turnover numbers. They do not quantify the flow of either substrate in a parasite cell. The experiment on the broad purine activity resolves inosine as the favored purine. The GO:0008477 row therefore points to GO:0047724. The separate inosine and uridine rows retain their imported evidence.

The reviewed UniProt record assigns hypoxanthine and D-ribose as the products of inosine hydrolysis, and uracil and D-ribose as the products of uridine hydrolysis. The EC2GO, Rhea2GO and InterPro2GO records are cited on the corresponding rows. The obsolete purine salvage term is referred for refinement to the hydrolysis step. The paper supplies the salvage context. [Shi et al., PMID:10409664](https://pubmed.ncbi.nlm.nih.gov/10409664/) “Nucleoside hydrolase is a central enzyme in the purine salvage pathway and represents a prime target for the development of anti-parasitic drugs.”

## Crystal construct and numbering

The authors identify four protein residues that coordinate calcium. [Shi et al., PMID:10409664](https://pubmed.ncbi.nlm.nih.gov/10409664/) “The crystal structure of the L. major nucleoside hydrolase revealed a bound Ca(2+) ion in the active site with five oxygen ligands from Asp-10, Asp-15 (bidentate), Thr-126 (carbonyl), and Asp-241.” In [1EZR](https://www.rcsb.org/structure/1EZR), assembly 1 is a tetramer, and chains A–D each have a calcium ion at author position 401. The _struct_conn records name the Thr126 backbone oxygen and the Asp side-chain oxygens. Chain D includes a second contact to Asp241. [Source records](NSNH-source-evidence.yaml)

SIFTS maps each protein chain to positions 1–314 of P83851. The crystallized sequence has Leu196 and Ala276 where the reviewed sequence has Gln196 and Val276. All four calcium ligands are identical and have the same numbers. The structure establishes metal coordination. It does not establish a cellular compartment. [PDBe sequence mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/1ezr)

## PAINT identifier check

The PANTHER v20 leaf PTN000266843 names Q4QDN1 at LMJF_18_1580. Q4QDN1 and P83851 both cross-reference LmjF.18.1580 and both belong to PTHR12304:SF4. Their aligned sequences are 313/314 identical (Ala276 in Q4QDN1, Val276 in P83851). The family PAINT file lists Q4QDN1 among the seeds at PTN000266727 for GO:0008477 and GO:0045437. The reviewed accession has direct experimental rows for both terms and no imported IBA. The remaining PAINT question concerns accession reconciliation. [Family PAINT records](../../../interpro/panther/PTHR12304/PTHR12304-paint.tsv)

The eight deposited GOA rows match live QuickGO by term, evidence, qualifier, reference and supporting entities. The proposed uridine-catabolism row is additional.
