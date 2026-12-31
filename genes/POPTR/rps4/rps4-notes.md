# rps4 notes

- Reviewed existing GOA annotations against `rps4-uniprot.txt` and GOA provenance.
- Core interpretation: Chloroplast small ribosomal subunit protein uS4c that binds 16S rRNA, nucleates 30S/small-subunit assembly, and supports translational accuracy.
- Main evidence source: [file:POPTR/rps4/rps4-uniprot.txt].

## Evidence for the two RNA ligands

Bach-Pages et al. captured proteins crosslinked to polyadenylated RNA in mature Arabidopsis Col-0 leaves. [source: PMID:32344669 "Mature Arabidopsis thaliana plants (5–6 weeks old) of the Col-0 ecotype were used for all experiments."] [source: PMID:32344669 "RIC employs ultraviolet (UV) irradiation of cells to promote RNA-to-protein crosslinking, followed by capture of poly(A) RNAs with oligo(dT) under denaturing conditions."]

The authors' Table S1, workbook `TableS1_Leaf_RBPome.xlsx`, identifies the donor in `Combined_RBPome!A231:G231` as ATCG00380, UniProt P56799, with log2 crosslinked/control enrichment of 4.18. The crosslinked and control measurements for the four biological replicates are in `Quantitative_RBPome`, row 411. This supports a non-core transfer of poly(A)-RNA association. The assay selected poly(A) RNA with oligo(dT). Mature plastid-encoded mRNAs generally lack stable poly(A) tails, and transient polyadenylation can mark chloroplast RNA for degradation. The physiological RNA partner of chloroplast S4 therefore remains unresolved. [source: PMID:32344669 "In plants, chloroplastic and mitochondrial RNAs can be polyadenylated, and addition of poly(A) tails in these plant organelles is a tag for RNA degradation [49]."] [source: file:POPTR/rps4/rps4-uniprot.txt "30S ribosomal protein S4, chloroplastic"] (Table S1, cell A231) (PMID:32344669) [Publisher's supplementary tables](https://mdpi-res.com/d_attachment/biomolecules/biomolecules-10-00661/article_deploy/biomolecules-10-00661-s001.zip)

Sapag et al. tested how deletions in 16S rRNA affected binding by E. coli S4. This provides biochemical evidence for a different ligand and for the conserved assembly role inferred in poplar. [source: PMID:2207164 "The ribosomal protein S4 from Escherichia coli is essential for initiation of assembly of 30S ribosomal subunits."] [source: PMID:2207164 "Some small hairpins can be eliminated with only minor effects on S4 recognition, while three hairpins scattered throughout the domain (76-90, 376-389 and 456-476) are essential for specific interaction."]

Bieri et al. located uS4c in the 30S subunit of the spinach chloroplast ribosome in Figure 4A. Its position explains the structural role inferred for the poplar homolog. [source: PMID:28007896 "Chloroplast 70S ribosomes were purified from spinach (Spinacia oleracea) leaves and investigated by cryo‐EM single‐particle analysis (Appendix Fig S1)."] [source: PMID:28007896 "In the chloroplast ribosome, the mRNA entry site is encircled by the ribosomal proteins uS3c, uS4c and uS5c."]
