# PTER evidence notes

## N-acetyltaurine turnover

PTER hydrolyses the amide bond in N-acetyltaurine, releasing taurine and acetate (RHEA:81107). PMID:39112712 established the enzyme by activity-guided fractionation of mouse kidney and loss of endogenous hydrolysis in human HEK293T knockout cells. Mouse Pter deletion raised N-acetyltaurine across tissues. Hydrolysis of N-acetylated amino acids was slower in the substrate panel, and the knockout did not cause those substrates to accumulate. The cytosolic fractionation and the feeding phenotype were measured in mouse. The latter depended on conditions that increase taurine availability. [Primary study](https://pubmed.ncbi.nlm.nih.gov/39112712/)

PMID:41806828 includes assays of purified human enzyme. The crystallographic model is from a sponge homolog. It places two zinc ions in the catalytic site, and the authors' human alignment conserves the coordinating residues. This distinguishes evidence for human zinc-binding capacity from a measurement of native human metal occupancy. [Structural study](https://pubmed.ncbi.nlm.nih.gov/41806828/)

## Expression and vesicle proteomics

PMID:21492153 compared proliferating with differentiated human Caco-2 cells. The cached abstract describes a search for differentiation markers. An expression change alone cannot establish that PTER drives intestinal differentiation. [Caco-2 study](https://pubmed.ncbi.nlm.nih.gov/21492153/)

Imme Lengler, a coauthor of PMID:21492153, reports the protein-level results in Table 3 of her dissertation. The PTER row below gives the gene, accession, protein name, Mascot score, sequence coverage, theoretical and experimental molecular weight/pI, and relative expression change, in that order. Differentiated cells showed a 3.01-fold increase in PTER protein. This is evidence of a change in abundance during differentiation. [Table 3, Imme Lengler, 2011](https://elib.tiho-hannover.de/servlets/MCRFileNodeServlet/etd_derivate_00001101/lengleri_ss11.pdf)

> PTER Q96BW5 Phosphotriesterase-related 86 20% 39,5 / 6,1 46,4 / 6,3 3,01

PMID:19056867 profiled human urinary exosomes. The accompanying NHLBI Human Urinary Exosome Protein Database lists the following identifying columns for PTER under reference 2 (Gonzales et al.). The peptide count supports detection in this preparation. [Source table](https://esbl.nhlbi.nih.gov/UrinaryExosomes/)

| Protein | Gene | Peptides | RefSeq |
| --- | --- | ---: | --- |
| phosphotriesterase related | PTER | 2 | NP_109589 |

## Family and mapping

The assayed E. coli PHP (P45548) is in the same named PANTHER subfamily as human PTER. PMID:30277746 found acetate ester hydrolysis on phosphorylated glycerol derivatives. In contrast, the experimentally assigned mammalian reaction hydrolyses a nitrogen–carbon bond. The InterPro zinc-binding-site signature explains metal binding without identifying which substrate bond is broken. [E. coli PHP substrate study](https://pubmed.ncbi.nlm.nih.gov/30277746/)

The PANTHER 19.0 PTHR10819 tree contains 44 leaves from 36 species. All 79 persistent node IDs, including the root PTN000088134, were compared with the complete 2026-08-28 PAINT IBD.gaf. None occurred in the file. The human GOA export likewise has no IBA row. The header-only family PAINT slice records this result and allows the tree-node summary to be regenerated.

Manual literature review used the cached primary publications and the authors' urinary-exosome table. The configured Perplexity research provider was unavailable.

## GO parentage

QuickGO lists the direct parent of GO:0141215 as GO:0016788, matching the original term request. The structural paper (PMID:41806828) describes amide-bond cleavage. The proposed parent GO:0016811 covers linear, nonpeptide amides. The current edge explains the ancestor-consistency warnings on the two GO:0141215 rows. [Original GO term request](https://github.com/geneontology/go-ontology/issues/28746)
