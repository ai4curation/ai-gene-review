# Iowa II cgd5_880 and the arginine-charging assignment

The five electronic annotations all originate from IPR036695. The matched fold occupies residues 5–136 in Q5CRZ6. Its neighbor is a TrmO domain with PF01980, TIGR00104 and PTHR12818 matches. By comparison, A3FQP6 (cgd5_4400) has a full ArgRS profile (TIGR00456) and the PF00750 catalytic domain. The UniParc features and their coordinates are in cgd5_880-source-records.yaml. Q5CRZ6 entry version 70 marks the N terminus incomplete (FT NON_TER 1) and cautions that the sequence comes from a preliminary WGS entry.

The independent apicomplexan comparison for the charging enzyme is P. falciparum ArgRS. [PMID:27502052 “We show that Plasmodium falciparum arginyl-tRNA synthetase (PfRRS) is an active, cytosolic, and monomeric enzyme.”]

## TrmO function and the limit of transfer

The bacterial enzyme methylates threonine tRNA with AdoMet. [PMID:25063302 “Here, we report that in Escherichia coli, yaeB (renamed as trmO) encodes a tRNA methyltransferase responsible for the N(6)-methyl group of m(6)t(6)A in tRNA(Thr) specific for ACY codons.”] [PMID:25063302 “Recombinant TrmO employs S-adenosyl-L-methionine (AdoMet) as a methyl donor to methylate t(6)A to form m(6)t(6)A in tRNA(Thr).”]

Recombinant human C9orf156 was tested with human serine tRNA, and bacterial TrmO did not methylate that substrate in the same study. [PMID:25063302 “To generate the substrate, we prepared human tRNASer(GCU) transcript containing t6A37 introduced in vitro using E. coli t6A-modifying enzymes (Figure 6D).”] [PMID:25063302 “As shown in Figure 6E, m6t6A-containing trimer (m6t6AAUp) was clearly detected only in the presence of both recombinant C9orf156 and AdoMet.”] [PMID:25063302 “Additionally, we investigated whether E. coli TrmO could use human tRNASer(GCU) as a substrate, but detected no methylation (Figure 6E and F), possibly because human tRNASer(GCU) has A31-U39 and C35, which should function as anti-determinants for E. coli TrmO.”]

The PTHR12818 review assigns UNRESOLVED scope to GO:0089715. The donor IDA rows on P28634 and Q9BU70 refer to the same Kimura study. The specific GO term reaches GO:0008175 through GO:0016426 by two is_a edges. The broader activity is supported by the shared domain and by both direct assays. The substrate and methylation position in the parasite are open.

Local BLOSUM62 alignments (Biopython PairwiseAligner, gap open −11, extension −1) of deposited protein sequences give the following spans: P28634 residues 4–138 align to Q5CRZ6 residues 139–268; Q9BU70 residues 33–159 align to Q5CRZ6 residues 144–268. An exact DPR..Y search of the three UniProtKB sequences finds DPRPAY in P28634 and DPRSVY in Q9BU70, with no match in Q5CRZ6. This sequence comparison cannot determine whether the parasite protein retains equivalent contacts. The bacterial study identified functionally important positions in the C-terminal region. [PMID:25063302 “We found that Asp194 and Arg196 in this motif of E. coli TrmO are necessary for N6-methylation.”]

## Localization and literature coverage

The genome study and the human tRNA measurement make a broad cytoplasmic role plausible. Neither experiment localizes the Iowa II protein. [PMID:15044751 “In contrast to Plasmodium and Toxoplasma, the parasite lacks an apicoplast and its genome, and possesses a degenerate mitochondrion that has lost its genome.”] [PMID:25063302 “In this study, we showed that m6t6A is partially introduced in tRNASer(GCU) in HeLa cell (Figure 6B), implying the frequency of m6t6A is regulated.”]

Europe PMC searches on 2026-12-28 for `"cgd5_880" OR "Q5CRZ6"` and `TITLE_ABS:(Cryptosporidium AND (TrmO OR "m6t6A" OR YaeB))` returned zero records. No target entry was found in the repository GO-CAM index. The native substrate, product and cellular site remain open.
