# T. cruzi ribosomal stalk protein P2B

## Sequence and names

The original sequence paper calls the product TcP2b. The X65065.1 coding sequence translates to CAA46198.1, matching all 112 residues of P26795, including its two N-terminal methionines at positions 1 and 3. The UniProt record leaves the initiator unresolved. Table 1 of the comparative P-protein study lists the same accession as T. cruzi P2α. P-JL5 (P23632) has a different cDNA, X52323, and encodes a 107-residue P protein. The sequence accession is the identifier used here when comparing studies that use different Greek or Latin letter conventions. [Original cDNA report](https://pubmed.ncbi.nlm.nih.gov/1614880/) · [X65065.1](https://www.ncbi.nlm.nih.gov/nuccore/X65065.1) · [Comparative study, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC19351/#T1) · [P26795 protein record](https://www.uniprot.org/uniprotkb/P26795/entry)

## Activity and ribosomal location

The T. cruzi interaction map found that P0 interacts with both parasite P2 proteins. Subsequent binding measurements showed that both P2 proteins bind EF-2. These results support structural participation in the large-subunit stalk and its engagement of the elongation factor. The assignments rely on results shared by both P2 proteins, without assuming an initiator choice, an exact stoichiometry for an isolated P2 assembly, or a paralog-specific binding constant. The InterPro2GO rows distinguish the general P1/P2 signature from IPR044076, specific to eukaryotic P2. [Parasite stalk interactions](https://pubmed.ncbi.nlm.nih.gov/16120475/) · [EF-2 measurements](https://pubmed.ncbi.nlm.nih.gov/21360618/) · [Eukaryotic P2 signature](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR044076/)

## PAINT family coverage

P26795 belongs to PTHR21141:SF5. In the PANTHER 20 tree, this subfamily includes T. brucei Q38EY6 (PTN002326644) and L. major Q4QF62 (PTN000474760). P26795 has no leaf in the tree. QuickGO returned twelve GO annotations for Q38EY6 and six for Q4QF62, with zero IBAs for either. The same search returned five IBAs for yeast P1, the positive control in a separate family. In the project's pinned 2026-08-28 PAINT release, none of the 496 nodes listed for PTHR21141 in the TreeGrafter table carries an IBD in IBD.gaf. This makes assessment of the P2 family's ancestral functions the first request for PAINT. Adding a T. cruzi terminal alone would not yield these annotations from the current snapshot. [Family tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR21141) · [Neighbor annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q38EY6%2CQ4QF62) · [PAINT data](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) · [Taxon coverage diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

Literature searches used X65065, P26795, TcP2b, TcP2α and T. cruzi P2 stalk or elongation factor 2.
Falcon and Perplexity were unavailable. I checked the cDNA, primary literature, family tree and annotation records directly.

## Elongation factor 2 binding

The pairwise SPR result supports an IPI annotation for P2B. PMID:21360618 reports, “Finally, the TcEF-2 gene was identified, cloned, expressed and refolded. Using SPR analysis we showed that TcEF-2 bound with similar affinity to the four P1/P2 ribosomal P proteins of T. cruzi but with reduced affinity to TcP0.” Q4D3T1 represents the TcEF-2 partner. The two CL Brener UniProt records, Q4D3T1 and Q4D5X0, both name elongation factor 2. The binding result does not identify a particular EF-2 allele.
