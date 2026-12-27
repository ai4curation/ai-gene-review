# KT2440 aldarate carrier candidates

Full-length sequence comparisons place PP_3600 closer to the experimentally studied E. coli K-12 carriers than PP_4758. PP_3600 shares 64.4% identity with E. coli GudP and 59.1% with GarP. PP_4758 shares 24.5% identity with E. coli GudP and 23.6% with GarP.

| KT2440 protein | E. coli GudP (Q46916) | E. coli GarP (P0AA80) |
| --- | --- | --- |
| PP_3600 (Q88GW7) | 300/466 | 274/464 |
| PP_4758 (Q88DR5) | 123/503 | 115/487 |

Run `python compare_carriers.py` from this directory with Biopython. The numerator counts identical residues in a global BLOSUM62 alignment. The denominator includes gap columns. Gap opening and extension scores are −10 and −0.5. The two KT2440 UniProt records and the two versioned E. coli records in this PR supply the sequences.

The KT2440 loci also distinguish the candidates. PP_3600 lies between PP_3599 (5-dehydro-4-deoxyglucarate dehydratase) and PP_3601 (galactarate dehydratase). PP_4758 is adjacent to PP_4757 (glucarate dehydratase). The RegPrecise KT2440 GguR operon tables designate PP3600 as garP and PP4758 as gguT. These assignments are predictions from genomic context. The E. coli uptake phenotypes distinguish a D-glucarate contribution shared by GudP and GarP from their different galactarate growth phenotypes. [KT2440 locus inventory](../../../../projects/P_PUTIDA/data/psepk_gene_list.tsv) · [RegPrecise operon tables](https://regprecise.lbl.gov/regulon.jsp?regulon_id=62996) · [Bartels et al., Fig. 1 and Table 1](https://doi.org/10.1371/journal.pbio.3004132)
