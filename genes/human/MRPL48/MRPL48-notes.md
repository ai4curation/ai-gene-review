# MRPL48 annotation decisions

## Assay identity and species

Karim et al. measured MRPL48 protein by immunoblot in human alveolar type II cells from nonsmokers, smokers and patients with emphysema. They perturbed miR-4485-3p in A549 cells and measured rRNA. They did not perturb MRPL48 or assay a phenotype caused by a mutant MRPL48 gene product. [Source](https://pubmed.ncbi.nlm.nih.gov/35884802/)

The original experiment combined recombinant human OXA1L (Q15070) with bovine 39S subunits. Table 1 identifies three peptides from bovine mL48 (Q2YDI5). Human MRPL48 Q96GC5 was not the assayed ribosomal protein. The human UniProt record attributes this interaction to similarity to the bovine protein. [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934699/)

UniProt assigned both a protein-binding IPI and a mitochondrial-ribosome IDA from PMID:20601428 to each of six human ribosomal proteins on 29 June 2011. Table 1 of the paper identifies the six ribosomal proteins in the bovine preparation. [Source](https://www.ebi.ac.uk/QuickGO/annotations?reference=PMID:20601428)

## Structural and transiting tRNAs

In human 7QI4, mL48 directly contacts the structural valine tRNA at the central protuberance through seven residue–nucleotide pairs within 4 Å. Gln108 NE2 is 2.87 Å from C36 OP1 in chain B. In the elongating particle 6ZSA, the same side chain contacts C1635 OP1 in the structural tRNA chain XB. [Source](https://www.rcsb.org/structure/7QI4)

The 7QI4 mL48–mL40 interface contains 108 residue pairs within 4 Å. In the elongating ribosome, the C-terminal helix of mL48 supports the N-terminal helix of mL40, which makes direct contacts with the elbows of the transiting A- and P-site tRNAs. In 6ZSA, the tRNA within 4 Å of mL48 is the structural tRNA of the central protuberance. [Source](https://pubmed.ncbi.nlm.nih.gov/32812867/)

The human CP4 assembly intermediate contains mL40, mL46, mL48, mL62 and bL31m. This protein subassembly can form in cells depleted of mitochondrial RNA. The mature central protuberance incorporates structural tRNA. [Source](https://pubmed.ncbi.nlm.nih.gov/38992089/)

## Granularity of mitochondrial ribosome annotations

The IBA describes where mL48 is active during translation, the assembled 55S particle. Its qualifier is is_active_in. The IDA localization from PMID:20601428 refers to a bovine experiment and the human inference needs an evidence-code correction. The separate IPR027487 family mapping identifies the mitochondrial large subunit for its own located_in row. [Source](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR027487/)

## Isoform limitations

UniProt isoform 2 (Q96GC5-3) replaces canonical residues 1–37, including the predicted mitochondrial targeting peptide. Both isoforms share the part modeled in 7QI4. MitoCoP includes both accessions in the same protein group, so these observations cannot resolve isoform-specific import or incorporation. [Source](https://www.uniprot.org/uniprotkb/Q96GC5/entry)

All three peptides assigned to mL48 in the OXA1L cross-linking study match bovine Q2YDI5. Two also match human Q96GC5. The highest-scoring peptide differs at two positions in the aligned human sequence. In human 6ZM5 the closest modeled mL48 and OXA1L atoms lie 104.40 Å apart. The OXA1L model covers residues 373–412 and 425–435. The cross-linking study used the isolated human tail and a bovine ribosomal particle, so the peptide identifications do not establish a direct mL48–OXA1L interface in the human translating complex. [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934699/) · [6ZM5](https://www.rcsb.org/structure/6ZM5)

In 7QI4 and 6ZM5, mL48 contacts the structural tRNA of the central protuberance through seven and eight residue–nucleotide pairs within 4 Å, respectively. The nearest mL48 atoms to translating A- and P-site tRNAs are 19.74 and 6.21 Å away in 7QI4, and 14.60 and 5.61 Å in 6ZM5. In both structures mL40 lies within 3.2 Å of both translating tRNAs. The mL48–mL40 interface contains 108 and 99 residue pairs at the same 4 Å cutoff. These contacts distinguish the ligand bound by mL48 from the ligands reached by the adjacent mL40 helix. [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5)

Karim et al. measured lower mL48 protein in alveolar type II cells from emphysema patients than in cells from smokers or nonsmokers. The corresponding whole-lung comparison did not show a significant difference. In the perturbation experiment the investigators overexpressed miR-4485-3p in A549 cells and measured rRNA. This distinguishes the cell-specific abundance measurement from a test of MRPL48 function. [Figures 4 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC9313339/)
