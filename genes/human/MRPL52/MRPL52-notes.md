# MRPL52 evidence and annotation decisions

## Translation and rRNA binding

Koc et al. identified bovine mL52 by peptide analysis of purified mitochondrial 39S subunits. Bovine P0C2B7 has GO:0006412 IDA, GO:0003735 IDA and GO:0005762 IDA from PMID:11551941. The donor experiment therefore identifies mitochondrial translation as the compartment-specific process. [Source](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P0C2B7)

In human 7QI4, 29 distinct pairs of mL52 residues and mitochondrial 16S rRNA nucleotides have heavy atoms within 4 Å. The OD1 atom of mL52 Asn36 lies 2.46 Å from the ribose O2′ of A2148 in 16S rRNA. [Source](https://www.rcsb.org/structure/7QI4)

The 7QI4 model contains 45 mL52–bL30m residue pairs within 4 Å. The OE1 atom of mL52 Glu83 lies 2.39 Å from the NZ atom of bL30m Lys101. Its OE2 atom also approaches the NE atom of mL63 Arg66 at 2.57 Å. [Source](https://www.rcsb.org/structure/7QI4)

## The mL38 interaction

IntAct records the human mL38 (Q96DV4) and mL52 (Q86TS9) pair as a crosslink in EBI-20910280 from PMID:30021884. The study applied crosslinking to intact nuclei, giving a nuclear preparation as the experimental context for the observed contact. [Source](https://pubmed.ncbi.nlm.nih.gov/30021884/)

For PMID:33961781, IntAct records Q86TS9 and Q96DV4 in the spoke-expanded anti-tag co-immunoprecipitations EBI-54565167 and EBI-54856431. Recovery in the same purified complex supports association and does not itself resolve the cellular site or a binary binding activity. [Source](https://pubmed.ncbi.nlm.nih.gov/33961781/)

The accompanying TSV preserves the IntAct accession, participants, detection method and expansion method for each pair record. [Source](MRPL52-intact-records.tsv)

The human 39S structure 7QI4 resolves 22 mL52–mL38 residue pairs within 4 Å. The backbone N of mL52 Lys112 lies 2.59 Å from the backbone O of mL38 Asp89. [Source](https://www.rcsb.org/structure/7QI4)

Human Protein Atlas immunofluorescence for MRPL52 detects mitochondria in A-431 and U2OS cells and both mitochondria and nucleoplasm in U-251MG cells. [Source](https://www.proteinatlas.org/ENSG00000172590.xml)

## Subcompartment and isoforms

MitoCarta3.0 lists human MRPL52 in the matrix with matrix-directed APEX labeling. Human cryo-EM places mL52 inside the 39S particle that operates on the matrix side of the mitochondrial inner membrane. [Source](https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.html)

MitoCoP Table S1 lists Q86TS9 as the leading accession of class 1 mitochondrial protein group 7661 (sheet 2, row 676). The group includes Q86TS9-3 and Q86TS9. Sheet 3, row 597 assigns the group to MRPL52. [Source](https://pubmed.ncbi.nlm.nih.gov/34800366/)

UniProt predicts a mitochondrial targeting peptide at residues 1–23 of canonical Q86TS9. Isoform 2 lacks residues 1–59, including Asn36. Isoform 3 replaces Thr10–Gly11 with Ser and retains the modeled 23–116 segment. In isoform 4 the sequence across 53–87 changes and residues 88–123 are absent. Isoform-specific import and incorporation into native 39S particles remain unresolved. [Source](https://www.uniprot.org/uniprotkb/Q86TS9/entry)

Fasci et al. reported an interprotein DSSO crosslink in the soluble fraction of a U2OS nuclear preparation. In the deposited PXD007513 soluble MS2 scan table, row 7477 (file ending Solbis30.raw, scan 18087) assigns the mL38 and mL52 peptides with a search score of 120.44. The modified peptide positions map to canonical mL38 Lys305 and mL52 Lys104. The mL52 peptide is also shared by Q86TS9-2 and Q86TS9-3. In the human mitochondrial ribosome the canonical lysine Cα atoms are 16.42 Å apart in 7QI4 and 16.54 Å in 6ZM5. The spectral assignment identifies the protein pair. Both the mitochondrial geometry and the enrichment method matter when interpreting its cellular location. [PXD007513](https://www.ebi.ac.uk/pride/archive/projects/PXD007513) · [Fasci et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6166682/) · [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5)

BioPlex independently reports mL52–mL38 in both the 293T and HCT116 networks (interaction probabilities 0.9913 and 0.9995). Those assays recovered complexes from clarified cell lysates. They supply no nuclear fraction for the BioPlex annotation. The two nuclear extensions are retained in their original source rows; the nuclear crosslink and whole-cell purifications have different experimental contexts. [293T network](https://bioplex.hms.harvard.edu/data/BioPlex_293T_Network_10K_Dec_2019.tsv) · [HCT116 network](https://bioplex.hms.harvard.edu/data/BioPlex_HCT116_Network_5.5K_Dec_2019.tsv)

Canonical residues 23–59, absent from mL52 isoform 2, make 20 of 29 residue–nucleotide contacts with 16S rRNA in 7QI4 and 18 of 27 in 6ZM5 (4 Å heavy-atom cutoff). The canonical segment missing from isoform 4 after residue 87 accounts for all 22 and 21 contacts with mL38, respectively. The shorter isoforms' distinct sequences limit transfer of these interface assignments. [UniProt Q86TS9](https://www.uniprot.org/uniprotkb/Q86TS9/entry) · [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5)
