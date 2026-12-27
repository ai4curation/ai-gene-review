# PVX_090880 and the cytosolic phenylalanyl-tRNA synthetase

Sal-1 A5K464 is the beta chain of cytosolic PheRS. In the P. vivax structure (7BY6), the residue-level PDBe/SIFTS mapping assigns chain B to A5K464 and chain A to its partner A5K9S0. This mapping distinguishes the chains even though the legacy PDB molecule-name fields call both beta. The Sal-1 UniProt records link these two accessions to PVX_090880 and PVX_081300, respectively. [PDBe chain mappings](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/7by6) · [7BY6](https://www.rcsb.org/structure/7BY6)

## What the experiment assigns to each chain

Sharma et al. assign amino acid activation and transfer to alpha and tRNA recognition to beta. The Figure 2b caption identifies PA1 on alpha as the catalytic domain and PB3 on beta as the editing domain. The repository caches the abstract only. The published structure contains no tRNA ligand. The biochemical measurements are on the enzyme complex. Direct hydrolysis of mischarged tRNA by the isolated Sal-1 beta chain remains unverified. [Sharma et al., PMID:33436639](https://pmc.ncbi.nlm.nih.gov/articles/PMC7803973/) · [Structure and ligands](https://www.rcsb.org/structure/7BY6)

An independent substrate-bound P. vivax structure, 9UIV, places phenylalanine against alpha. The [coordinate analysis and reproducible distances](PVX_090880-bioinformatics/RESULTS.md) use the native ligand and the DBREF identifiers for both chains. No ATP distance was measured. [9UIV coordinates](https://files.rcsb.org/view/9UIV.pdb) · [9UIV chain mappings](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/9uiv)

The deposited metal contacts independently identify a role for beta. The following PDB LINK records put the same magnesium ion in contact with both chains. The evidence for magnesium binding is distinct from the evidence for ATP use by the enzyme. [7BY6 coordinate file](https://files.rcsb.org/view/7BY6.pdb)

```text
LINK         OE2 GLU A 499                MG    MG B 701     1555   1555  2.46
LINK         OE1 GLU B 361                MG    MG B 701     1555   1555  2.15
```

The RNA-binding IEA includes IPR005146, whose description states “This entry represents the B3/B4 domain found in tRNA synthetase beta subunits” and identifies “a putative tRNA-binding structural motif”. This supports specifying tRNA as the RNA ligand. IPR004531 classifies the archaeal/eukaryotic beta subunit. IPR005147 identifies the B5 domain. Neither signature identifies a separate ATP-binding pocket in A5K464. [IPR005146](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR005146/) · [IPR004531](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR004531/) · [IPR005147](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR005147/)

## Candidate PAINT request

Sal-1 is outside the diagnosed PAINT reference panel. A5K464 belongs to PTHR10947:SF0. On the reference P. falciparum ortholog Q8IIW2, PTN000101805 supplies three IBA rows. They are contributes_to GO:0004826, involved_in GO:0006432, and part_of GO:0009328. In contrast, QuickGO returned 102 electronic rows with PTN000859857 as WITH/FROM on 2026-12-17, comprising 34 rows for each of those IDs. All 34 ligase rows used enables and had assignedBy UniProt and reference GO_REF:0000120 (combined automated methods). WITH/FROM membership does not identify which input supplied the qualifier. The family also contains the LRRC47 subfamily, and its PAINT table records losses at PTN000859804. [Zero-IBA diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md) · [Family PAINT assertions](../../../interpro/panther/PTHR10947/PTHR10947-paint.tsv) · [Reference ortholog](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q8IIW2) · [TreeGrafter donor](https://www.ebi.ac.uk/QuickGO/services/annotation/search?withFrom=PANTHER%3APTN000859857&limit=200)

Ask PAINT to revisit the obsolete GO:0006432 process assertion at PTN000101805 and its associated loss in light of GO:0006418. Preserve the existing subunit relation on the ligase activity and the complex membership assertion. For UniProt/TreeGrafter, check the relation emitted on the beta-chain ligase rows against the reference ortholog. Adding Sal-1 to the export is a separate coverage decision. [GO obsoletion note](https://www.ebi.ac.uk/QuickGO/term/GO:0006432)

## Sources checked manually

The curation used Sharma et al. for the Sal-1 complex, the 9UIV coordinates for phenylalanine proximity, and Roy et al. for the bacterial editing assay. Roy et al. distinguish the bacterial and archaeal/eukaryotic groups when discussing transfer of the editing-site assignment. This leaves direct evidence for Sal-1 beta-mediated editing open. [Sharma et al., Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7803973/#Fig2) · [Roy et al., PMID 15526031](https://pubmed.ncbi.nlm.nih.gov/15526031/)

On 2026-12-17 the InterPro entries listed GO:0000166 and GO:0005524 for IPR004531 and GO:0005524 for IPR005147. In A5K464, the four UniProt binding features all name magnesium. Only Glu361 cites the structure and primary publication in addition to the B5 rule. The beta-chain ATP-binding and nucleotide-binding keywords do not identify an independently measured nucleotide site. [IPR004531 entry data](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004531/) · [IPR005147 entry data](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005147/) · [A5K464](https://www.uniprot.org/uniprotkb/A5K464/entry)
