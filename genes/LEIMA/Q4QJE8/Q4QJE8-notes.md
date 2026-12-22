# Lsm3 in Leishmania major

## Which protein was assayed?

Q4QJE8 is the 135-residue Friedlin protein encoded by LmjF.05.0540. Table 2 of Tkacz et al. identifies LmjF05.0540 as Lsm3 and gives Tb927.7.7380 as its *T. brucei* homolog. The authors expressed the tagged *L. major* proteins in *L. tarentolae*. This matters for the GeneDB IDA row: the host was a different species, but the bait came from *L. major*. Figure 1C shows an RNA of the size expected for U6 in the Lsm3 purification. U-snRNA-specific primer extension in Figure 1D identifies the enriched RNA as U6. The assay measures association in a ribonucleoprotein particle. [Tkacz et al., Fig. 1 and Table 2, PMID:20592024](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934664/)

## What supports the two orthology transfers?

Both ISO rows name Tb927.7.7380. In *T. brucei*, Liu et al. investigated Lsm3p and Lsm8p and found that depletion compromised U6 stability and inhibited trans-splicing. Tkacz et al. subsequently identified the seven members of the trypanosome U6-binding Lsm2–8 ring. Together these studies support a role for Lsm3 in maintaining the U6 particle used by the spliceosome during spliced-leader addition. The RNA associated with Lsm3 is U6. The spliced-leader RNA is a substrate of the overall process. [Liu et al., PMID:14990572](https://pubmed.ncbi.nlm.nih.gov/14990572/) · [Tkacz et al., PMID:18433897](https://pubmed.ncbi.nlm.nih.gov/18433897/)

The distinction between a contact by Lsm3 and a contact elsewhere on the ring bears directly on the MF qualifier. Zhou et al. resolved an RNA-bound yeast ring in which Lsm3 itself contacts a uridine of U6. This gives structural support to the subunit-level binding assignment in conjunction with the Leishmania purification and trypanosome donor evidence. The position of the RNA and its contacts have not been mapped in the Friedlin protein by these studies. [Zhou et al., PMID:24240276](https://pubmed.ncbi.nlm.nih.gov/24240276/)

The trypanosome depletion study also reported effects on mRNA decay. The Leishmania purification found no mRNA degradation factors associated with Lsm3. The decay phenotype does not identify a second molecular activity of the Friedlin protein. [Liu et al., PMID:14990572](https://pubmed.ncbi.nlm.nih.gov/14990572/) · [Tkacz et al., PMID:20592024](https://pubmed.ncbi.nlm.nih.gov/20592024/)

## Phylogenetic coverage

The UniProt record reports an Sm-like domain (IPR010920). Searches of the release 19.0 and 20.0 PANTHER LEIMA classifications by Q4QJE8, LMJF_05_0540, LmjF.05.0540 and LMJFC_050011500 found no family assignment. The available records therefore identify no specific PAINT node for a propagation request.

## Literature search

The Falcon and Perplexity providers were unavailable. I searched PubMed and Europe PMC using the Friedlin locus, the annotated donor Tb927.7.7380, and Lsm3 with U6 or trans-splicing. The evidence above comes from the primary publications and their tables.

## Donor identity, cis-splicing and the U6 pocket

Liu et al. identify the protein they studied as Lsm3p. The link to Tb927.7.7380 is inferred from the later Tkacz Table 2 ortholog row, which names Lsm3 and gives both systematic identifiers. Liu et al. report inhibition of both splicing modes and changes in U4/U6 and U4/U6.U5 particles. The particle measurements support a U6 defect shared by the two reactions. Inhibition of cis-splicing itself supports the separate cis-splicing inference. QuickGO places GO:0045292 (cis) and GO:0045291 (SL trans) under GO:0000398. The gene review retains the two distinct terms. [Liu et al.](https://pubmed.ncbi.nlm.nih.gov/14990572/) · [Tkacz et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934664/) · [QuickGO](https://www.ebi.ac.uk/QuickGO/term/GO:0045292)

Zhou et al. identify direct recognition of a terminal U6 uridine by yeast Lsm3. To check whether the same pocket is conserved, I aligned the deposited yeast Lsm3 sequence (UniProt P57743) to the Friedlin sequence (Q4QJE8), using global BLOSUM62 alignment, a gap-extension cost of 0.5 and gap-opening costs of 8, 10 and 12. All optimal alignments at all three costs gave the following 1-based correspondence.

| Yeast Lsm3 | Friedlin Lsm3 | Interpretation |
| --- | --- | --- |
| His36 | Leu72 | The histidine at the yeast stacking site is absent. |
| Asn38 | Asn74 | The uracil-recognition asparagine is conserved. |
| Arg69 | Arg123 | The arginine at the yeast contact site is conserved. |

This supports a conserved subunit-level binding role, with uncertainty about the local contact geometry. The yeast structure resolves the contacts. The Friedlin assay establishes association with U6 at the particle level. [Zhou et al.](https://pubmed.ncbi.nlm.nih.gov/24240276/) · [Yeast pocket analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5959253/) · [Yeast Lsm3 sequence](https://www.uniprot.org/uniprotkb/P57743/entry)
