# KT2440 AzlC and its adjacent small subunit

The two coding sequences overlap by four bases on the reverse strand. Their products match the large AzlC and small AzlD membrane subunits of bipartite amino acid exporters. In KEGG, azlC (PP_2385) spans 2723899–2724591 and PP_2384 spans 2723588–2723902. The assignments are K26605 and K26606. AzlC carries the branched-chain amino acid permease signature IPR011606, and PP_2384 carries the corresponding AzlD signature IPR008407. PP_2385 has an AzlC-like N-terminal domain and six predicted membrane helices. PP_2384 has the AzlD profile PF05437 and two predicted membrane helices. The PP_2384 protein name supplied by ProtNLM calls it an ABC transporter. The native pair instead matches the two components of the LIV-E exporter family. Neither KT2440 sequence has an annotated ABC nucleotide-binding domain. The sequence comparison does not establish the energy source of transport. [KT2440 gene pair](https://rest.kegg.jp/get/ppu:PP_2384+ppu:PP_2385) · [AzlC](https://www.uniprot.org/uniprotkb/Q88KA5/entry) · [PP_2384](https://www.uniprot.org/uniprotkb/Q88KA6/entry)

The reviewed E. coli YgaZ record (P76630) places the large subunit in the cell inner membrane. The reviewed B. subtilis AzlD record (O07923) places the small subunit in the cell membrane by curator inference. The KT2440 proteins share the membrane topology and locus organization of these pairs. [YgaZ location](https://www.uniprot.org/uniprotkb/P76630/entry#subcellular_location) · [AzlD location](https://www.uniprot.org/uniprotkb/O07923/entry#subcellular_location)

## Comparative evidence

TreeGrafter places KT2440 AzlC on the PA2039 leaf PTN002439691. The PA2039 valine annotation is itself an IBA transfer from E. coli YgaZ via PTN002168889. In the PANTHER v20 PTHR34979 tree retrieved on 2026-12-25, `tree_node_type` is `LEAF` for PA2039 (PTN002439691), E. coli YgaZ (PTN002168910) and B. subtilis AzlC (PTN002168899). All three descend from PTN002168903. The GO-slim field displayed on the PA2039 leaf includes branched-chain amino acid transport. The entry in `PANTHER_GO_SLIM_BP` is `(REVIEWED)-GO:0015803=branched-chain amino acid transport`. The QuickGO record retrieved on 2026-12-25 assigns GO:1903785 to Q9I276 with evidence IBA and lists PTN002168889 and UniProtKB:P76630 in With/From. [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR34979) · [PA2039 annotation provenance](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ9I276&goId=GO%3A1903785)

Park et al. attributed valine export to E. coli YgaZH. Meißner et al. showed that the B. subtilis branched-chain amino acid exporter AzlCD also exports histidine under derepression. Park et al. measured valine production and growth in the presence of the valine analog norvaline. Meißner et al. distinguish earlier evidence for the leucine analog 4-azaleucine from the proposed broader substrate range. In their Figure 4, extracellular histidine increased in the derepressed strain and returned to wild-type levels when AzlCD was absent. Neither study measured individual substrates in KT2440. [Park et al.](https://pubmed.ncbi.nlm.nih.gov/17463081/) · [Meißner et al.](https://pubmed.ncbi.nlm.nih.gov/36377869/)

Global BLOSUM62 alignments used a gap opening score of −10 and a gap extension score of −0.5. Identity is calculated over aligned residue pairs. The listed lengths and SHA-256 digests identify the amino acid sequences used.

```
O07923 110 eb82c83b0b9a471a946d19ea689d858e2d4fc106324bb56f15ed9ec3ad12020d
O07942 254 936dcedcd2bf3add8fead0b5b16151c6f043dd265fb31fd661336ac6bd4f4940
P43667 111 bbda9f693978270a648e17257e0eb9c7a71992cd0fae87edf896d669d785213e
P76630 245 123a96ec257c2861867ffd8094090df9933b175fb929cca2ed8b4453c33b37b9
Q88KA5 230 e962921d89a92033c199baa58f55b71844d1af67a1d35093a82af0aab1f04079
Q88KA6 104 76cdd88cc4bb7eea01df958fb1ce1a17e0ab4f15c4d907c4504bed78b7a4de58
Q9I276 252 480b4f4573532a8e2ab8ad013a26410bc51d521035e3e6a07eee107fe3afe4f2
Q88KA5 vs P76630: 67/207 identical aligned residue pairs (32.4%), covering 207/230 native residues.
Q88KA5 vs O07942: 55/220 identical aligned residue pairs (25.0%), covering 220/230 native residues.
Q88KA5 vs Q9I276: 180/228 identical aligned residue pairs (78.9%), covering 228/230 native residues.
Q88KA6 vs P43667: 33/98 identical aligned residue pairs (33.7%), covering 98/104 native residues.
Q88KA6 vs O07923: 27/95 identical aligned residue pairs (28.4%), covering 95/104 native residues.
```

## Native growth on amino acids

The PP_2384 and PP_2385 mutants both have positive fitness in both isoleucine samples. The two valine samples do not show a matching effect of this magnitude. Set 27 tested amino acids as sole nitrogen sources. Positive scores indicate improved relative growth of insertion mutants. Such a phenotype could follow retention of a usable nutrient but cannot identify the exported substrate or quantify transport. The table includes histidine and each of the three branched-chain amino acids. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Pinned fitness and sample tables](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Nitrogen source | Experiment | PP_2384 | PP_2385 |
| --- | --- | ---: | ---: |
| L-Histidine (N) | set27IT062 | 0.035 | 0.190 |
| L-Histidine (N) | set27IT063 | -0.120 | -0.088 |
| L-Isoleucine (N) | set27IT066 | 0.767 | 0.693 |
| L-Isoleucine (N) | set27IT067 | 0.736 | 0.722 |
| L-Leucine (N) | set27IT068 | -0.206 | 0.110 |
| L-Leucine (N) | set27IT069 | -0.042 | 0.176 |
| L-Valine (N) | set27IT060 | 0.261 | 0.140 |
| L-Valine (N) | set27IT061 | 0.211 | -0.031 |

Run `python compare_azl.py /path/to/raw_data` with the two deposited CSV files. The script fetches the listed UniProt FASTA records or reads them from the optional `--fasta-cache` directory.
