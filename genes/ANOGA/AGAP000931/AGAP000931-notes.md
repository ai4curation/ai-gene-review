# Anopheles gambiae AGAP000931 (Q7PSY2)

## Sequence comparison

The reviewed [mosquito protein](AGAP000931-uniprot.txt) is 96 residues long. UniProt predicts disorder at residues 65–96 and low complexity at 75–96. Its reviewed [human ortholog](../../human/C18orf32/C18orf32-uniprot.txt), Q8TCD1, is 76 residues long. Both belong to PTHR13456:SF0. The mosquito and human proteins share 11 identical residues in positions 1–20, including the initial MVC and the VLL segment at positions 11–13.

A global alignment of the two full-length UniProt sequences places 32 mosquito residues opposite human residues 1–37, with 14 identities. Within human residues 38–76, 13 of 39 aligned residue pairs are identical. The [alignment script](AGAP000931-bioinformatics/compare_sequences.py) regenerates the [regional counts](AGAP000931-bioinformatics/RESULTS.md). The comparison used Biopython’s global pairwise aligner with BLOSUM62, gap opening −10 and extension −0.5. These counts use the complete records above, including the low-complexity tail of the mosquito sequence. The N-terminal hydrophobic stretch supports a localization prediction. Tail sequence similarity alone cannot identify a binding partner.

## Literature and scope of transfer

On 25 December 2026, a Europe PMC title/abstract search for `AGAP000931 OR Q7PSY2` returned zero hits. The identifier search found no mosquito experiment measuring AGAP000931 localization, binding partners or activity. An all-text search for `(Anopheles OR Drosophila) AND (UPF0729 OR C18orf32)` found the fly CG18508 study below. I reviewed the primary studies manually after the automated research providers were unavailable.

- In human cells, antibody staining detected endogenous C18orf32 around droplet clusters. [PMID:29275994](https://pubmed.ncbi.nlm.nih.gov/29275994/), “Endogenous c18orf32 was distributed in puncta most apparent at the periphery of LD clusters”.
- Depleting C18orf32 removed the punctate signal. [PMID:29275994](https://pubmed.ncbi.nlm.nih.gov/29275994/), “small interfering RNA-mediated depletion of c18orf32 abolished the LD-localized puncta”.
- Before oleate treatment, tagged human C18orf32 localized to the ER. [PMID:29275994](https://pubmed.ncbi.nlm.nih.gov/29275994/), “In the absence of oleate, GFP-tagged c18orf32 was present in the ER”.
- The human N terminus directed the protein to both compartments in the domain-mapping experiments. [PMID:29275994](https://pubmed.ncbi.nlm.nih.gov/29275994/), “the N-terminal hydrophobic domain is necessary and sufficient for recruitment of c18orf32 to ER and LDs”.
- A second mammalian study tested the two parts of the N-terminal region by deletion. [PMID:41351175](https://pubmed.ncbi.nlm.nih.gov/41351175/), “Both deletion mutants completely lost their ability to colocalize with Nile red-positive lipid droplets”.
- The authors also reported a mammalian interaction with SEC22B. [PMID:41351175](https://pubmed.ncbi.nlm.nih.gov/41351175/), “binding to C-terminal coiled-coil region of SEC22B through its unstructured C-terminal region”.
- In flies, the homozygous mutants did not reproduce the initial screening phenotypes. [PMID:37889754](https://pubmed.ncbi.nlm.nih.gov/37889754/), “homozygous CG18508 mutants are viable, fertile, and had normal wing morphology”.
- The authors left the proposed lipid-storage phenotype open. [PMID:37889754](https://pubmed.ncbi.nlm.nih.gov/37889754/), “it would be intriguing to examine if animals die due to defects in lipid storage”.

I checked the two human functional papers cited in the C18orf32 review. In the human genetic screen, C18orf32 was among four genes whose loss partly protected GPI-anchored proteins from PI-PLC. The paper identifies the deacylase as PGAP1. [PMID:29255114](https://pubmed.ncbi.nlm.nih.gov/29255114/), “In the haploid genetic screens, we identified four genes (SELT, CLPTM1, SEC63, and C18orf32) other than MOGS, GANAB, and CANX. Their KO caused partial resistance of GPI-APs against PIPLC, suggesting that they were required for efficient GPI-inositol deacylation.” and “Soon after GPI is attached, an acyl chain on the GPI inositol is removed by post-GPI attachment to proteins 1 (PGAP1), a GPI-inositol deacylase.”

The independent human study tested the p.Phe31Leufs*3 frameshift. Wild type restored PI-PLC sensitivity in knockout HEK293 cells. The imaging observation concerns the mutant, which also accumulated in nuclei. [PMID:35107634](https://pubmed.ncbi.nlm.nih.gov/35107634/), “Exome sequencing revealed a homozygous variant, NM_001035005.4:c.90dupC (p.Phe31Leufs*3) in C18orf32, a gene not previously associated with any disease in humans.” “Knockout of C18orf32 in HEK293 cells followed by a transfection rescue assay revealed that the PIPLC (Phosphatidylinositol-Specific Phospholipase C) sensitivity of GPI-APs (GPI-anchored proteins) was restored only by the wild type and not the mutant C18orf32.” “Immunofluorescence revealed that the mutant C18orf32 was localized to the endoplasmic reticulum and was also found as aggregates in the nucleus.”

The GPI-anchor phenotype identifies a requirement in human cells. The mosquito protein’s role in processing, its molecular activity and the proposed SEC22B interaction remain open. The localization transfer rests on the earlier imaging and targeting work. The later mammalian secretion study provides a hypothesis for testing.

I propose ER and lipid-droplet localization by sequence similarity. The mosquito protein’s membrane topology, molecular activity and possible role in lipid-droplet secretion remain open.

## Candidate PAINT request

The [mosquito GOA export](AGAP000931-goa.tsv) contains zero annotation rows. QuickGO also returned zero for Q7PSY2 on 25 December 2026. The [human GOA record](../../human/C18orf32/C18orf32-goa.tsv) lists IDA for both ER (GO:0005783) and lipid droplet (GO:0005811) under PMID:29275994; the imaging and targeting results are quoted above.

PANTHER 19.0 places Q7PSY2 at PTN001412524, fly CG18508/O97172 at PTN000335843 and human Q8TCD1 at PTN002491644. The mosquito and fly meet at the Diptera speciation node PTN001412523. The mosquito and human meet at the Bilateria speciation node PTN000335828, with no intervening duplication on either path. No PTHR13456 node had an IBD annotation in the [28 August 2026 PAINT snapshot](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf). This is a family curation gap in a PAINT reference species. Ask PAINT curators to assess whether the two human localization observations can be propagated to descendants that retain the N-terminal targeting region.
