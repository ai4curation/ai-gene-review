# EngB homologs and experimental constructs

Q88RK5 and the recombinant-sequence comparator G4NYN9 have 74 identical residues in 211 alignment columns. All five predicted KT2440 GTP-binding segments align without gaps, including the conserved GKS, DxxG and TKAD motifs. KT2440 EngB shares 155 identities in 215 alignment columns with PA5492 and 105 in 217 with E. coli YihA. Both experimental Bacillus sequences, E. coli YihA and KT2440 EngB carry the EngB-type G domain. The global alignment pairs 194 of the 195 TU-B-10 EngB residues with 194 of the 210 KT2440 residues. The target and both Bacillus homologs match the YsxC-specific signatures TIGR03598 and IPR019987. Together with the Bacillus experiments, the near-full-length match within the YsxC family supports an inferred 50S assembly role for KT2440 EngB. It does not establish the KT2440 catalytic rate or the exact rRNA contacts.

G4NYN9 is EngB encoded on NC_016047.1 in Bacillus spizizenii TU-B-10. Its sequence differs from P38424 of B. subtilis 168 only at residue 139 (Ile in G4NYN9, Val in P38424). The 2016 activity paper specifies NC_016047.1 as the ysxC template and an expression construct with a removable N-terminal tag. The depletion experiments instead examine B. subtilis ribosome intermediates. The 2025 reconstitution uses the previously described pET15b-ysxC plasmid and particles from B. subtilis RB260. The two Bacillus accessions therefore serve different purposes. [Sequence of TU-B-10 EngB](https://www.uniprot.org/uniprotkb/G4NYN9/entry) · [2016 assay](https://pubmed.ncbi.nlm.nih.gov/27484475/) · [2025 structures](https://pubmed.ncbi.nlm.nih.gov/41148149/)

PTN002268045 is the terminal PTHR11649 node for PA5492 (Q9HT81) in PANTHER 19.0. E. coli EngB P0A6P7 belongs to a different branch under their shared node PTN008522840. Q88RK5 itself has no leaf in this release. The tree identifies the source of the imported TreeGrafter location. The E. coli imaging experiment tests the location independently. The aligned sequences support a homolog comparison without assuming that every member of PTHR11649 has the same biological role.

Run `python compare_engb.py` from the repository environment with the PANTHER 19.0 database. It aligns UniProt version 1 sequences globally with BLOSUM62 and gap-open/extension penalties of 10 and 0.5. Counts include gaps in the denominator. Motif positions refer to Q88RK5.

```text
Q9HT81: 155 identities / 215 columns
P0A6P7: 105 identities / 217 columns
P38424: 73 identities / 211 columns
G4NYN9: 74 identities / 211 columns
  paired residues: 194 of 195 donor and 210 target residues
  38-45: GRSNAGKS vs GRSNVGKS
  64-68: GRTQL vs GKTQT
  82-85: DLPG vs DVPG
  149-152: TKAD vs TKAD
  182-185: LFSA vs LFSS
Bacillus sequences differ at: [(139, 'V', 'I')]
PTN002268045: PTHR11649, AN258, PSEAE|EnsemblGenome=PA5492|UniProtKB=Q9HT81
Q88RK5: absent
P0A6P7: PTN000182851 > PTN008522840 > PTN000182925 > PTN001702864 > PTN001702870 > PTN000182929
P38424: PTN000182851 > PTN008522840 > PTN007521724 > PTN001702856 > PTN001702858 > PTN001702861 > PTN000182920
Q9HT81: PTN000182851 > PTN008522840 > PTN000182925 > PTN001702864 > PTN002268045
```

RS-counts.csv preserves the complete PP_0124 row and header from the ribosome profiling matrix of PMID:40413180. Ribosome footprints in glucose-grown KT2440 show expression. They measure translation of engB mRNA, independently of any role of EngB protein in ribosome assembly. [Published count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
