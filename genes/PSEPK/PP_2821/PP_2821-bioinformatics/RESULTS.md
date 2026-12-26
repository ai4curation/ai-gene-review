# PP_2821 and the two KT2440 PstS proteins

The PP_2821 precursor is 134 residues long. SignalP assigns residues 1–22 to an export signal. Gene3D and SUPERFAMILY classify the protein in the periplasmic binding protein-like II fold. These are overlapping predictions of the same structural feature. The cleavable signal and the fold together support periplasmic localization. The mature location and cleavage site have not been measured.

UniProt's recommended phosphate transporter name is attributed to ProtNLM. The eggNOG assignment to COG0226, the phosphate transport system periplasmic component group, also makes phosphate a candidate. The record carries no phosphate-specific CDD or NCBIfam match. In contrast, the two KT2440 PstS proteins each carry PF12849 and a phosphate-specific CDD assignment (cd13565 for PP_2656 and cd13566 for PP_5329). [Q88J28](https://www.uniprot.org/uniprotkb/Q88J28/entry) · [COG0226](https://www.ncbi.nlm.nih.gov/research/cog/cog/COG0226/) · [PP_2656](https://www.uniprot.org/uniprotkb/Q88JJ3/entry) · [PP_5329](https://www.uniprot.org/uniprotkb/Q88C54/entry)

| Comparator | Mature length | Span in mature PP_2821 (112 aa) | Span in mature comparator | Identical / aligned residue pairs |
| --- | ---: | --- | --- | ---: |
| PP_2656 (PstS) | 319 | 20–28 | 105–113 | 7 / 9 |
| PP_5329 | 312 | 5–41 | 53–96 | 16 / 37 |

Run `python genes/PSEPK/PP_2821/PP_2821-bioinformatics/compare_psts.py` in the project environment. It takes the annotated signal peptides off all three repository sequences, then returns the best local BLOSUM62 alignment with gap opening −11 and extension −1. Coordinates are one-based and inclusive. Neither alignment covers even half the mature PP_2821 chain. A short match within this broad fold gives insufficient evidence to transfer phosphate specificity.

Asin-Garcia et al. identify the two KT2440 Pst operons as PP_2656–PP_2659 and PP_5326–PP_5329. PP_2821 is outside both. KEGG lists the nearby regulator PP_2820 and chemoreceptor PP_2823. It assigns no Pst orthology to PP_2821. An unlinked binding protein could still act with a transporter. Its ligand and any cognate membrane partner require independent evidence. [Primary paper, Methods and Fig. 1A](https://pmc.ncbi.nlm.nih.gov/articles/PMC9358898/) · [KEGG locus records](https://rest.kegg.jp/get/ppu:PP_2820+ppu:PP_2821+ppu:PP_2823)
