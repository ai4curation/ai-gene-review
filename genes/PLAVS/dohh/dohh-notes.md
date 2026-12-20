# Deoxyhypusine hydroxylase in P. vivax Sal-1

The reviewed UniProt entry A5JZ19 maps to PVX_121970 and encodes a 346-residue enzyme. The Sal-1 genome paper supplies the genomic sequence, while Atemnkeng and colleagues tested what the protein does to eIF5A. [UniProt A5JZ19](https://www.uniprot.org/uniprotkb/A5JZ19/entry) · [Sal-1 genome, PMID:18843361](https://pubmed.ncbi.nlm.nih.gov/18843361/)

## Evidence for the reaction

Figure 5 identifies hypusine by mass spectrometry after recombinant P. vivax DOHH acted on deoxyhypusinated eIF5A. Human deoxyhypusine synthase supplied the eIF5A precursor for this experiment. The two enzymes can therefore be assigned to different steps. The synthase makes the modified lysine substrate, and the hydroxylase completes eIF5A hypusination. [Atemnkeng et al., PMID:23505486, Figure 5](https://doi.org/10.1371/journal.pone.0058318.g005)

For the iron-binding ISS, the named donor Q9BU89 is human DOHH. The crystal structure resolves two iron ions at its active site. Atemnkeng et al. also measured inhibition of recombinant PvDOHH by zileuton and attributed it to ferrous iron chelation. The inhibition supports a role for iron in the parasite enzyme. The number of iron ions bound per parasite subunit remains an inference from homologs. [Han et al., PMID:25865244](https://pubmed.ncbi.nlm.nih.gov/25865244/) · [Atemnkeng et al., PMID:23505486](https://pubmed.ncbi.nlm.nih.gov/23505486/)

## Candidate PAINT request

The project survey found zero IBA rows for Sal-1 and for the species including descendants. Sal-1 falls outside the PAINT reference set, although A5JZ19 belongs to the PANTHER subfamily PTHR12697:SF5. Its TreeGrafter row is an IEA. All 48 QuickGO annotations returned for PTN000976473 on 2026-12-17 carried GO:0016491 oxidoreductase activity. [Project taxon diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md) · [Subfamily membership](../../../interpro/panther/PTHR12697/PTHR12697-entries.csv) · [QuickGO node query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?withFrom=PANTHER%3APTN000976473&limit=100)

Ask PAINT to assess GO:0019135 on the Plasmodium branch containing the reference protein Q8I701 (PF3D7_1302600, also SF5), using the P. vivax assay as evidence for conservation. Q8I701 inherits only GO:0016491 by IBA from PTN000294524. The yeast enzyme P47120 already inherits GO:0019135 from a different node, PTN000976454. These observations motivate checking the branch on which the specific activity arose before extending its scope. [Q8I701 family assignment](https://www.uniprot.org/uniprotkb/Q8I701/entry) · [Q8I701 GO annotations](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AQ8I701) · [P47120 GO annotations](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AP47120)
