# DEF1 / EED1 manual curation notes

## Literature triage

`just fetch-gene CANAL DEF1 --no-fetch-titles` seeded 15 current GOA rows: two CGD ND rows, one UniProt SubCell nucleus IEA row, and twelve CGD IMP biological-process rows from PMID:17645752, PMID:21512583, PMID:27623739, and PMID:40497710. Publication caching retrieved full text for PMID:21512583 and PMID:40497710 and abstract-only records for PMID:17645752 and PMID:27623739.

No PANTHER family or PAINT IBA rows were present for Candida albicans Def1/Eed1 at fetch time, consistent with Martin et al. reporting that EED1 is a C. albicans-specific regulator with no close homolog in other CUG-clade genomes.

Automated deep research could not run in this checkout because the Falcon wrapper imports `agentapi` and only the local `claude_code` provider was available. I therefore used the cached GOA publications, UniProt's additional experimental FUNCTION and INDUCTION papers, the UniProt flat file, and a manual PubMed title/abstract search for `(DEF1 OR EED1 OR EDT1 OR CR_09880W_A OR CAALFM_CR09880WA OR CaO19.7561 OR CAL0000189505 OR G1UB67) AND Candida`. NCBI returned 16 title/abstract hits; the seeded CGD evidence papers, UniProt's experimental FUNCTION and INDUCTION references, and the UniProt record were enough to review the seeded GOA rows, and none of those records described a direct Def1/Eed1 molecular-function assay or an experimental localization assay.

## Core hyphal-extension evidence

PMID:17645752 is an abstract-only Zakikhany et al. paper identifying EED1 as "Epithelial Escape and Dissemination 1". Its abstract reports that EED1 was up-regulated in reconstituted human oral epithelium infection and oral-candidiasis patient samples, and that `eed1` mutants could initiate only transient elongation on epithelial tissue, invade superficially, and then remain intracellular as yeasts or pseudohyphae.

PMID:21407800 is the full-text Wachtler et al. oral epithelial-cell study that UniProt cites in the DEF1/EED1 FUNCTION block. It shows that `eed1` belongs to the damage-associated mutant group: the mutant invaded oral epithelial cells and enterocytes at wild-type levels in the short invasion assays but caused strongly reduced epithelial damage. This does not identify a direct molecular activity for Eed1. It also does not change the GO:0044114 host-development row, which rests on Zakikhany et al.'s reconstituted oral epithelium assay rather than on initial epithelial invasion; it refines the row by separating early invasion from downstream tissue damage and dissemination.

PMID:21512583 is the full-text Martin et al. follow-up and directly supports the hyphal-extension rows. The abstract states that the C. albicans-specific EED1 gene is crucial for "extension and maintenance of filamentous growth", that `eed1` cells switch back to yeast growth on plastic surfaces, and that Eed1/Ume6 act in a pathway that maintains hyphae by repressing hyphal-to-yeast transition. Figure 1 and the accompanying text show that wild-type germ tubes keep extending and form a dense mycelium at 12 h, while the entire `eed1` population has reverted to yeast cells. Forced EED1 expression restores both UME6 expression and filamentation in the mutant.

The general GO:0030447 rows should therefore be refined to the more specific fungal population-level term GO:0044182. The direct core process for Eed1 is positive regulation or maintenance of C. albicans hyphal extension, with epithelial escape and plastic-surface adhesion as downstream host/surface consequences.

## Secondary processes

PMID:21512583 also observed that budding `eed1` filaments on plastic nearly lost adherence and released yeast cells from the surface. That supports the two adhesion rows as real, but secondary to the core hyphal-maintenance defect. The same observation is not a mature single-species biofilm assay, so GO:0044011 overstates the paper.

PMID:27623739 is abstract-only but names EED1 and reports that EED1 deletion increased farnesol sensitivity, decreased transient filamentation in response to farnesol, increased farnesol production, and prolonged filamentation under medium-flow conditions that remove quorum-sensing molecules. That is sufficient to retain the quorum-sensing row as a non-core farnesol-linked phenotype, but not enough to claim that Eed1 is a direct farnesol sensor or producer.

PMID:23210679 is an abstract-only linalool study that UniProt cites only for INDUCTION. It reports that sub-MIC linalool suppresses biofilm formation, hyphal regulatory genes, and the long-term hyphae maintenance-associated genes UME6, HGC1, and EED1 in C. albicans ATCC 14053. The abstract does not assay EED1 mutants, so it is only background for the GO:0044011 biofilm-formation verdict.

PMID:40497710 is a full-text Adr1 paper. It confirms that an independently constructed `eed1` mutant adapts to citrate growth faster than wild type and shows that `adr1` is epistatic to `eed1` for citrate growth. That supports a non-core regulatory effect on carbon utilization, but not direct participation of Eed1 in citrate metabolism.

## Outstanding gaps

Eed1 is described as a transcriptional regulator from genetic and expression phenotypes. None of the cached C. albicans papers identifies a DNA-binding, catalytic, transporter, adaptor, or structural molecular activity for Def1/Eed1, and the reviewed UniProt flat file lists low-complexity/disordered features and a coiled-coil prediction but no Pfam, InterPro, or PANTHER assignment that would explain its activity.

The UniProt SubCell nucleus mapping is a reasonable curator inference from the regulatory phenotype, but I did not find an experiment that localizes endogenous or tagged Def1/Eed1 in C. albicans. The CGD molecular-function and cellular-component ND rows both postdate CGD's 2025 citrate curation, so the recent Adr1/Eed1 citrate paper did not close either direct-evidence gap.
