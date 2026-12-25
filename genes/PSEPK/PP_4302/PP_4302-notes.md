# PP_4302 in Pseudomonas putida KT2440

PP_4302 (Q88EZ8) has the UT family signature IPR004937, the broader IPR029020 signature and nine predicted transmembrane segments. Its full-length alignment to the *Desulfovibrio vulgaris* channel dvUT has 90 identities in 281 aligned residue pairs. The target retains five of the six compared residues, including both central threonines. [Sequence comparison](PP_4302-bioinformatics/RESULTS.md) · [Source mappings](PP_4302-bioinformatics/source-mappings.md)

Levin et al. resolved the bacterial UT pore [PMID:19865084, “each subunit contains a continuous membrane-spanning pore”] and concluded that it permits channel-mediated transport [PMID:19865084, “the urea transporter operates by a channel-like mechanism”]. Their methods list *P. putida* among the species screened [PMID:19865084, “Pseudomonas fluorescens, Pseudomonas putida, Staphylococcus epidermidis”]. The uptake experiment used dvUT in oocytes [PMID:19865084, “dvUT was expressed in Xenopus laevis oocytes”]. The paper names the species in the screen and identifies dvUT as the protein in the flux assay. [Primary paper, Figure 1 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC2871279/)

Ling et al. measured PP_4302 transcripts in two KT2440-derived strains [PMID:35995792, “For RT-qPCR of PP_4302 in strains LC100 and LC224”]. Borchert et al. measured mutant fitness [PMID:38323821, “randomly barcoded transposon insertion sequencing (RB-TnSeq) of P. putida KT2440”]. Our extraction of their published table yielded scores of −0.071 and −0.132 for PP_4302 on urea as the sole nitrogen source. These small fitness effects leave the rate and direction of urea flux through PP_4302 unresolved. The separate UrtABCDE system provides another plausible uptake route in KT2440. [Fitness calculation](PP_4302-bioinformatics/RESULTS.md) · [KT2440 UrtA review](../urtA/urtA-ai-review.yaml)

## Search scope

On December 25, 2026, the Europe PMC query `(PP_4302 OR PP4302 OR Q88EZ8) AND (urea OR transport)` retrieved the Ling study. The query `("Pseudomonas putida" OR "Pseudomonas alloputida" OR KT2440) AND ("urea channel" OR "urea permease" OR "urea transporter" OR "urea uptake")` recovered the Levin study. Searching the donor species with “urea transporter” also recovered that experimental paper. Among the records examined, I found no uptake or conductance experiment that identifies KT2440 PP_4302 as the assayed protein.

The independent deep-research report is pending. The repository command reported Perplexity unavailable and the Claude Code fallback unauthenticated.
