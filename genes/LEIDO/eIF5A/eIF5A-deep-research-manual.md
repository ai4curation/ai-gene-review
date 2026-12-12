# eIF5A manual deep-research fallback

`just deep-research LEIDO eIF5A --provider perplexity --fallback perplexity-lite --timeout 300` could not write a provider report in this sparse checkout: the primary provider failed before contacting Perplexity because the deep-research client could not find `templates/gene_research_go_focused.md`, and the fallback reported that the required `agentapi` provider was unavailable. This file records the manual literature synthesis used for the review instead of overwriting or fabricating an `eIF5A-deep-research-perplexity.md` report.

## Primary L. donovani evidence

Chawla et al. 2010 (PMID:19880510) characterized the first enzyme in L. donovani eIF5A maturation, deoxyhypusine synthase DHS34. The abstract records that recombinant DHS34 catalyzed deoxyhypusine synthesis and that in vivo labeling detected hypusinated eIF5A in intact Leishmania parasites. Chawla et al. 2012 (PMID:22438895) characterized L. donovani deoxyhypusine hydroxylase and showed that purified recombinant LdDOHH hydroxylated deoxyhypusinated eIF5A in vitro, completing the parasite's two-step hypusine pathway.

Singh et al. 2014 (PMID:24909104) is the direct eIF5A characterization paper for L. donovani. Its PubMed abstract says the authors expressed L. donovani eIF5A, confirmed its identity by western blotting and MALDI, and found a GFP-eIF5A fusion localized in the cytoplasm by fluorescence and subcellular fractionation. The repository cache is abstract-only, so this review uses the paper only for the cytoplasm localization claim stated in the abstract.

Manual PubMed and local-cache searches found L. donovani papers on eIF5A hypusination, LdDOHH, and Ld eIF5A cloning/localization, but no L. donovani paper that measured standalone RNA binding by eIF5A or mapped Ld eIF5A to a non-translation pathway.

## PANTHER and IBA gap

A4GVE9 belongs to PANTHER family PTHR11673, which is the conserved archaeal/eukaryotic translation factor 5A family. PTHR11673 has PAINT IBD rows for GO:0003746 and GO:0006414 at PTN000186902, but A4GVE9 has no GO-Central IBA rows in the seeded GOA snapshot. Because those IBDs line up with the eIF5A InterPro2GO rows kept in this review, the zero-IBA behavior should be treated as a candidate PAINT/GOA scope query for L. donovani rather than as a disagreement with the family annotation.
