# The PP_0169–PP_0172 locus in KT2440

PP_0170 encodes the exported substrate-binding protein, PP_0171 the ATPase, and PP_0172 the transmembrane permease. KEGG assigns the receptor to K15553, the ATPase to K15555, and the permease to K15554 of the sulfonate transport system. The adjacent PP_0169 gene encodes a TauD/TfdA-family dioxygenase. These assignments support an alkanesulfonate importer. None is a native transport assay. [PP_0169](https://www.kegg.jp/entry/ppu:PP_0169) · [PP_0170](https://www.kegg.jp/entry/ppu:PP_0170) · [PP_0171](https://www.kegg.jp/entry/ppu:PP_0171) · [PP_0172](https://www.kegg.jp/entry/ppu:PP_0172)

## Comparison with the separate Ssu and Tau systems

PP_0170 and ssuA (Q88R96) share 77/304 identical aligned residue pairs.
PP_0170 and tauA (Q88RA0) share 84/274 identical aligned residue pairs.
PP_0172 and ssuC (Q88R94) share 89/249 identical aligned residue pairs.
PP_0172 and tauC (Q88RA2) share 81/272 identical aligned residue pairs.

Run `python compare_paralogs.py` with Biopython to repeat the full-length global BLOSUM62 comparisons (gap opening −10, extension −0.5). The denominator counts aligned residue pairs and excludes gaps. The target receptor PP_0170 has PF13379 (NMT1_2) and PTHR30024:SF2. KT2440 SsuA carries TIGR01728 and PTHR30024:SF42; TauA carries TIGR01729 and PTHR30024:SF47. The canonical SsuA and TauA proteins both carry PF09084. The sequence comparisons distinguish paralogs and do not identify the binding ligand. [KT2440 SsuA](https://www.uniprot.org/uniprotkb/Q88R96/entry) · [KT2440 TauA](https://www.uniprot.org/uniprotkb/Q88RA0/entry)

## Native sulfur-source response

Table S4 of O’Connell's KT2440 proteomics study reports PP_0170 at log2 fold change −9.05739 in the sulfate-versus-ethanesulfonate comparison. The same table lists SsuA/PP_0237 at −8.57494 and PP_0169 at −3.80293. Table S6 lists PP_0170 at +5.00351 and PP_0171 at +4.721398 in the ethanesulfonate-versus-cysteine comparison. The abundance shifts are consistent with recruitment of this locus during alkanesulfonate utilization. They do not establish that ethanesulfonate itself is the transported ligand, and the values refer to the named proteins. [Native proteomics, Tables S4 and S6](https://backend.orbit.dtu.dk/ws/files/406857921/PhD_Thesis_-_Garret_William_O_Connell.pdf)

Eichhorn et al. showed that substrates metabolized by TauD can enter through SsuABC in E. coli. PP_0169’s family alone therefore cannot assign taurine specificity. The SsuE/D flavin-dependent and TauA/B/C/D taurine-specific modules each describe a more specific mechanism than the evidence supports for PP_0170–PP_0172. [E. coli deletion study](https://pubmed.ncbi.nlm.nih.gov/10781534/)
