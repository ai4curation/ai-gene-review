# DTWD2 evidence notes

## Human tRNA substrates and isoforms

Takakura and colleagues mapped acp3U to position 20a of tRNA-Asn(GTT), tRNA-Ile(AAT) and tRNA-Ile(TAT) by mass spectrometry of tRNAs from human knockout cells. Deleting only the long form left residual modification. The authors found a weak contribution to U20 when the main U20 enzyme, DTWD1, was absent. Figure 5b shows diffuse FLAG-DTWD2L staining outside the nucleus in HeLa cells. FLAG-DTWD2S is enriched in the nucleus with weaker extranuclear staining. These images support a cytosolic pool for DTWD2L. The relative local rates of modification were not measured. [Takakura et al., Figures 4 and 5](https://doi.org/10.1038/s41467-019-13525-3)

Xie and colleagues identified an acp3U–GlcNAc conjugate by mass spectrometry. Two independent DTWD2-deficient U2OS clones had less acp3U in small RNA, a downward mobility shift in labeled glycoRNA and a roughly 10% reduction in total labeling. These observations distinguish synthesis of the modified base from attachment of the glycan. [Xie et al., Figures 2 and 3](https://doi.org/10.1016/j.cell.2024.07.044)

## Family alignment and substrate specificity

PANTHER 19.0 contains 193 reference leaves from 85 species in PTHR21392. SF0 contains 139 sequences, SF1 contains seven, SF4 contains 43 and SF5 contains four. The released tree assigns human Q8NBA8, fly Q9VI85 and Arabidopsis F4IL05 to SF0, E. coli K-12 Q47319 to SF1, Arabidopsis F4I2G3 to SF4 and barley A0A8I6YRX5 to SF5. SF4 and SF5 have no Swiss-Prot representatives in the InterPro family export. Arabidopsis AT5G54880 (Q9FFU2, SF0) did not modify the tested substrate detectably in yeast. The authors identify expression, targeting and substrate choice as possible explanations. [Phylogenetic predictions in Takakura et al.](https://doi.org/10.1038/s41467-019-13525-3) · [Plant and fly enzyme assays](https://doi.org/10.1371/journal.pone.0242737)

I mapped Arabidopsis F4IL05 sequence version 1 positions 144 and 147 to columns 141 and 144 (one-based) with the repository's FamilyAlignment and column_of_position functions. These positions correspond to D133 and W136 in the plant expression construct, human D178 and W181, and E. coli D137 and W140. Of 193 leaves, 189 retain D and W at these columns, including all seven SF1, all 43 SF4 and all four SF5 members. A0A072TFG9 (Medicago truncatula) has V and L. Three sequences (A0A2I3RJL6, I1N903 and A0A059BLY5) have gaps in both columns. Neither a gap nor a substitution establishes inactivity. These positions are evidence about transferase activity and do not determine the target uridine. [Plant mutagenesis](https://doi.org/10.1371/journal.pone.0242737) · [E. coli mutagenesis](https://doi.org/10.1093/nar/gkz1191)

I reviewed the primary papers directly. The configured Falcon and Perplexity research providers were unavailable.

The release comparison now reports each leaf and independently anchors the site through the full sequences of bacterial TapT, plant DTWD2A and human DTWD2. The plant experiment established U20b on the substrate assayed in yeast. U20a activity remains untested for that enzyme. [Per-leaf DXTW alignment](DTWD2-bioinformatics/RESULTS.md) · [Plant study](https://doi.org/10.1371/journal.pone.0242737)
