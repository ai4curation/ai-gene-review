# Iowa II cgd5_880 and the arginine-charging assignment

The five electronic annotations all originate from IPR036695. The matched fold occupies residues 5–136 in Q5CRZ6. Its neighbor is a TrmO domain with PF01980, TIGR00104 and PTHR12818 matches. By comparison, A3FQP6 (cgd5_4400) has a full ArgRS profile (TIGR00456) and the PF00750 catalytic domain. The UniParc features and their coordinates are in cgd5_880-source-records.yaml. Q5CRZ6 entry version 70 marks the N terminus incomplete (FT NON_TER 1) and cautions that the sequence comes from a preliminary WGS entry.

The independent apicomplexan comparison for the charging enzyme is P. falciparum ArgRS. [source: PMID:27502052 "We show that Plasmodium falciparum arginyl-tRNA synthetase (PfRRS) is an active, cytosolic, and monomeric enzyme."]

## TrmO function and the limit of transfer

The bacterial enzyme methylates threonine tRNA with AdoMet. [source: PMID:25063302 "Here, we report that in Escherichia coli, yaeB (renamed as trmO) encodes a tRNA methyltransferase responsible for the N(6)-methyl group of m(6)t(6)A in tRNA(Thr) specific for ACY codons."] [source: PMID:25063302 "Recombinant TrmO employs S-adenosyl-L-methionine (AdoMet) as a methyl donor to methylate t(6)A to form m(6)t(6)A in tRNA(Thr)."]

Recombinant human C9orf156 was tested with human serine tRNA, and bacterial TrmO did not methylate that substrate in the same study. [source: PMID:25063302 "To generate the substrate, we prepared human tRNASer(GCU) transcript containing t6A37 introduced in vitro using E. coli t6A-modifying enzymes (Figure 6D)."] [source: PMID:25063302 "As shown in Figure 6E, m6t6A-containing trimer (m6t6AAUp) was clearly detected only in the presence of both recombinant C9orf156 and AdoMet."] [source: PMID:25063302 "Additionally, we investigated whether E. coli TrmO could use human tRNASer(GCU) as a substrate, but detected no methylation (Figure 6E and F), possibly because human tRNASer(GCU) has A31-U39 and C35, which should function as anti-determinants for E. coli TrmO."]

The PTHR12818 review assigns UNRESOLVED scope to GO:0089715. The donor IDA rows on P28634 and Q9BU70 refer to the same Kimura study. The specific GO term reaches GO:0008175 through GO:0016426 by two is_a edges. The broader activity is supported by the shared domain and by both direct assays. The substrate and methylation position in the parasite are open.

The local BLOSUM62 comparisons cover the TrmO N-terminal region only (P28634 4–138 against Q5CRZ6 139–268 and Q9BU70 33–159 against Q5CRZ6 144–268). For the C terminus, the PANTHER 19.0 alignment maps E. coli residues 194–199 to columns 269–274. Q5CRZ6 is absent from the 103 release leaves. Adding its deposited sequence to these fixed columns puts Asp359 and Arg361 at the positions of bacterial Asp194 and Arg196. Adding only its PTHR12818 region (137–366) gives the same two assignments. Columns 269–274 read `DVRC-R` for the full query and `DVRCRQ` for the domain query. The placement of the last two columns depends on the query boundaries. Conservation of the two implicated residues supports the broad activity inference. The assays identify the substrates of the homologs only. [source: PMID:25063302 "We found that Asp194 and Arg196 in this motif of E. coli TrmO are necessary for N6-methylation."]

Run `uv run python genes/CRYPI/cgd5_880/cgd5_880-bioinformatics/trmo_columns.py` from the repository root with the PANTHER 19.0 release database and MAFFT 7.505 on PATH. The script maps the E. coli sequence positions to family columns first and obtains Q5CRZ6 residue numbers from the MAFFT position map. The two placements and four reference windows are recorded in `cgd5_880-source-records.yaml`.

## Localization and literature coverage

The genome study and the human tRNA measurement make a broad cytoplasmic role plausible. Neither experiment localizes the Iowa II protein. [source: PMID:15044751 "In contrast to Plasmodium and Toxoplasma, the parasite lacks an apicoplast and its genome, and possesses a degenerate mitochondrion that has lost its genome."] [source: PMID:25063302 "In this study, we showed that m6t6A is partially introduced in tRNASer(GCU) in HeLa cell (Figure 6B), implying the frequency of m6t6A is regulated."]

Europe PMC searches on 2026-12-28 for `"cgd5_880" OR "Q5CRZ6"` and `TITLE_ABS:(Cryptosporidium AND (TrmO OR "m6t6A" OR YaeB))` returned zero records. No target entry was found in the repository GO-CAM index. The native substrate, product and cellular site remain open.

UniProtKB Q5CRZ6 entry 70 assigns the target to PTHR12818:SF0. The release tree lacks a Q5CRZ6 leaf, and its GOA file contains only electronic InterPro annotations. PAINT node PTN000302242 carries the GO:0089715 IBD at the root. The reason for the missing terminal IBA remains a question for PAINT.
