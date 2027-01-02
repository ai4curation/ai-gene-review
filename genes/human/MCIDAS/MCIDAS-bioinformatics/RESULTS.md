# Multicilin paralogs and human variant positions

PANTHER 19.0 places human MCIDAS (D6RGH6) and Xenopus laevis multicilin (Q08B36) in SF3, human GMNC (A6NCL1) in SF2 and human GMNN (O75496) in SF4. The five SF5 leaves include Drosophila Geminin (Q7JX41), a tunicate, a sea urchin, a mosquito and a water flea.

Human Gly366 and Arg381 map to columns 241 and 256 of the trimmed PTHR13372 alignment. Eighteen of 19 SF3 sequences carry Gly and Arg at these columns, including Q08B36. The zebrafish SF3 sequence A0A8M3AWI8 carries Gly and Leu. Twenty of 21 SF2 sequences carry Gly and Thr and one has gaps at both sites. All SF4 and SF5 sequences have gaps in these two alignment columns. A gap in a trimmed alignment does not identify a functional loss.

Run `PYTHONPATH=src python genes/human/MCIDAS/MCIDAS-bioinformatics/family_sites.py` at the repository root with the PANTHER 19.0 release database. The two unique local peptides in the canonical human UniProt sequence anchor the sites. The output in `family_sites.tsv` gives one row per release leaf.

The HPA XML preserves the entry and antibody ICC/IF sections of the MCIDAS record (ENSG00000234602, version 26). The separate Xenopus record is UniProtKB Q08B36, entry version 75. The tab-separated extract from PMID:35087169 supplementary Table S1 preserves the four source cells identifying the expression construct, including RefSeq NM_001190787.1 and its vector.
