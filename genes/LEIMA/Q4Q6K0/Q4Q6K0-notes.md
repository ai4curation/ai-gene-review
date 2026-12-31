# Q4Q6K0 (LmjF.31.0630)

## Identity of the experimental ortholog

Table 1 of Ammerman et al. assigns LmjF31.0630 to the T. brucei MRB8180/MRB4150 pair. The same table assigns separate Leishmania genes to other MRB1 subunits. Footnotes f and h attribute the pair to a T. brucei duplication and explain why the authors treated the two copies together. Panigrahi et al. likewise reported the two accessions in a single protein-identification cell in Table II. [Ammerman et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3384329/) · [Panigrahi et al., Table II](https://doi.org/10.1074/mcp.M700430-MCP200)

The Friedlin protein has the RESC11-like InterPro signature IPR058760 and Pfam PF26230. I aligned the canonical UniProt sequences globally using Biopython PairwiseAligner, BLOSUM62 and gap open/extension scores of −10/−0.5. Q4Q6K0 (1,010 residues) shares 406 identical positions with Q57Y19 and 405 with Q57WL2 across 874 paired positions in each alignment. The two donor copies share 926 identical positions across 934 residues. PDBe maps chain 11 of the RESC-B structure 8FNI to Q57WL2 (Tb927.8.8180). GeneDB's ISO rows name the other copy, Tb927.4.4150 (Q57Y19). [PDBe entry 8FNI](https://www.ebi.ac.uk/pdbe/entry/pdb/8fni) · [UniProt Q4Q6K0](https://www.uniprot.org/uniprotkb/Q4Q6K0/entry)

## Evidence for the individual subunit

Simpson et al. measured binding to mRNA and guide RNA by recombinant trypanosome MRB8180 (Fig. 1C). Editing intermediates placed the strongest defect in progression through RPS12 editing sites. Abundance of an edited product can change when its production slows, even if its degradation rate is unchanged. Ammerman et al. describe mRNA stabilization at complex level. Neither paper establishes a transcript half-life effect for this subunit. The structural study places RESC11 at the mRNA path on the substrate-binding particle. [Simpson et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5737529/) · [Ammerman et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3384329/) · [Liu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10704856/)

Panigrahi et al. identified Tb927.8.8180/Tb927.4.4150 together in the purified trypanosome mitochondrial complex in Table II. The Friedlin locus appears as a comparative homolog in the later architecture study. Neither observation is a direct experiment on the Friedlin protein. [Panigrahi et al.](https://doi.org/10.1074/mcp.M700430-MCP200) · [Ammerman et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3384329/)

TrypTag Supplementary Data 2, TableS3, records the Tb927.4.4150 C-terminal tag as `mitochondrion,kinetoplast[region,strong]` (N5940) and the N-terminal tag as `cytoplasm[reticulated]` (Y5940). The Tb927.8.8180 N-terminal tag is `mitochondrion` (Y2730). The two orientations differ for the actual donor. These data independently support mitochondrial localization without resolving the native Friedlin subcompartment. [Billington et al., Supplementary Data 2](https://doi.org/10.1038/s41564-022-01295-6)

## Search and annotation provenance

On 2026-12-19 I searched Europe PMC for the Friedlin accession and the locus variants LmjF31.0630, LmjF.31.0630 and LMJF_31_0630. The single indexed hit was the MRB1 architecture paper. A second search combined RESC11, MRB8180 or MRB4150 with Leishmania major. I found a published orthology assignment and trypanosome functional studies, with no direct binding, localization or editing experiment on Friedlin Q4Q6K0. Falcon and Perplexity Lite were unavailable, so I checked the primary papers manually.

QuickGO donor records for Q57Y19 and Q57WL2 both carry cytidine-to-uridine editing, mRNA stabilization and RNA binding from PMID:22396527. The paper describes U insertion/deletion and protein interactions. The first two annotation problems therefore precede transfer to Leishmania. The dated Q57Y19 cytoplasm annotation is distinct from the subsequent TrypTag study. The three Friedlin EXP rows from PMID:18073385 also occur on Q57Y19 with the same reference and date. [Q57Y19 in QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q57Y19) · [Q57WL2 in QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q57WL2)

The Friedlin UniProt record has no PANTHER assignment, and neither the release 19.0 nor 20.0 Leishmania major classification lists this accession or locus. There is no grounded PAINT node to request for Q4Q6K0. The GO-CAM index has no match to the Friedlin accession or either donor. The existing ligase module describes the catalytic ligases, a different activity from substrate binding.
