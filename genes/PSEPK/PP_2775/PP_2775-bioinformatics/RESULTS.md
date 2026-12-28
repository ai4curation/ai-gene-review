# PP_2775 and its candidate membrane partner

PP_2774 encodes a fused ATPase and permease. PP_2775 encodes a separate substrate-binding protein on the same strand, eight bases downstream. KEGG lists PP_2774 at 3157982–3160078 and PP_2775 at 3160087–3161133 in KT2440. The two assignments on PP_2774 (K02000 and K02001) account for ATP hydrolysis and the membrane pathway. PP_2775 carries a predicted cleavable signal peptide and a PF04069 substrate-binding domain in its mature chain. The locus organization predicts periplasmic solute delivery to OpuA. Physical association has not been measured in KT2440. [PP_2774](https://www.kegg.jp/entry/ppu:PP_2774) · [PP_2775](https://www.kegg.jp/entry/ppu:PP_2775) · [UniProt Q88J74](https://www.uniprot.org/uniprotkb/Q88J74/entry)

## Native fitness

The table gives the reported RB-TnSeq fitness values for the two genes in each single-nitrogen-source replicate. Reproduce it with `python fitness.py /path/to/data/raw_data` using the two CSV files from the [Borchert et al. data release](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data). [PMID:38323821](https://pubmed.ncbi.nlm.nih.gov/38323821/)

| Experiment | Nitrogen source | PP_2774 | PP_2775 |
| --- | --- | ---: | ---: |
| set27IT054 | L-Proline | -0.158 | -0.073 |
| set27IT055 | L-Proline | 0.187 | 0.115 |
| set28IT005 | Choline chloride | 0.043 | -0.026 |
| set28IT006 | Choline chloride | 0.265 | -0.216 |
| set28IT007 | Carnitine Hydrochloride | 0.075 | -0.027 |
| set28IT008 | Carnitine Hydrochloride | 0.040 | 0.107 |
| set28IT009 | Betaine | 0.139 | 0.055 |
| set28IT010 | Betaine | 0.030 | -0.063 |

Neither gene shows a reproducible growth defect with betaine or free L-proline as the nitrogen source in these experiments. The same comparison gives little evidence of a requirement for either gene with choline or carnitine. These are pooled growth measurements. They do not measure binding, uptake rates or the response to osmotic stress.
