# PP_0657 and PP_0656 in KT2440

PP_0657 and PP_0656 share four coding bases on the reverse strand. The two flanking genes, PP_0658 and PP_0655, are on the forward strand and neither encodes an ABC nucleotide-binding subunit. PP_0657 spans 764517–765344 and PP_0656 spans 763699–764520 on the current KEGG KT2440 chromosome record. Gene order supports a receptor–permease pair. It does not identify the cognate ATPase or demonstrate physical assembly. [KT2440 locus](https://rest.kegg.jp/get/ppu:PP_0655+ppu:PP_0656+ppu:PP_0657+ppu:PP_0658)

KEGG assigns PP_0656 to the K02029 permease group and PP_0657 to the K02030 substrate-binding group. K02030 belongs to the polar amino acid uptake family TC 3.A.1.3. These assignments support the substrate class while leaving the physiological ligand open. [KT2440 gene assignments](https://rest.kegg.jp/get/ppu:PP_0656+ppu:PP_0657) · [K02030](https://www.kegg.jp/entry/K02030)

ARBA00027528 assigns periplasmic space to the combination of IPR001638, IPR018313 and Gammaproteobacteria. All three conditions match PP_0657. The precursor has a predicted 1–24 signal peptide followed by a 37–272 solute-binding domain. In this diderm bacterium that supports the outer membrane-bounded periplasm. PP_0656 instead has five predicted membrane spans and a type-1 ABC membrane domain. [ARBA00027528](https://rest.uniprot.org/arba/ARBA00027528.json) · [PP_0657](https://www.uniprot.org/uniprotkb/Q88Q41/entry) · [PP_0656](https://www.uniprot.org/uniprotkb/Q88Q42/entry)

The PP_0656 graft PTN000770171 is an internal Eubacteria speciation node in the YxeN-related PTHR30614:SF48 clade. Its descendants include both B. subtilis TcyL and YxeN. Its GO-slim process labels include neutral amino acid transport, acidic amino acid transport and L-glutamate import. The PP_0656 FunFam names GltK, whereas its PANTHER sequence subfamily names TcyL. The PP_0657 CDD model is cystine-binding-protein-like, and its PANTHER subfamily names YxeM. TcyL belongs to a characterized cystine transporter in *B. subtilis*. Burguière et al. found that the YxeMNO system did not contribute to cystine uptake under the tested conditions. The two paralogs occur below the same graft. That placement supports the amino acid class but does not select a ligand. [PANTHER v20 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30614) · [Cystine uptake experiments](https://pubmed.ncbi.nlm.nih.gov/15262924/)

Singh and Röhm measured acidic amino acid binding and uptake in the distinct PP_1071–PP_1068 AatJMQP system. The PP_0656 sequence name is therefore insufficient to transfer a glutamate or aspartate assignment. [AatJMQP study](https://pubmed.ncbi.nlm.nih.gov/18310026/)

## Native amino acid growth measurements

Neither PP_0656 nor PP_0657 shows a reproducible aspartate growth defect comparable to that of PP_1071. The screen tested cysteine as a nitrogen source and did not measure cystine uptake. The table includes every L-amino acid plus glycine in nitrogen-source set 27. Each pair contains the two deposited gene fitness values. These pooled growth measurements do not identify a ligand, establish transport, or exclude functional redundancy. Run `python compare_fitness.py /path/to/raw_data` with the published files at the linked revision. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Source data](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Nitrogen source | Experiments | PP_0656 | PP_0657 | AatJ (PP_1071) |
| --- | --- | ---: | ---: | ---: |
| Glycine (N) | set27IT056, set27IT057 | 0.009, -0.025 | -0.128, -0.024 | 0.340, 0.359 |
| L-Alanine (N) | set27IT046, set27IT047 | -0.089, 0.082 | 0.021, -0.068 | 0.028, 0.034 |
| L-Arginine (N) | set27IT036, set27IT037 | -0.025, 0.020 | 0.106, -0.164 | 0.274, 0.086 |
| L-Asparagine (N) | set27IT052, set27IT053 | 0.305, 0.253 | -0.121, 0.017 | -0.237, -0.346 |
| L-Aspartate (N) | set27IT038, set27IT039 | 0.188, -0.028 | 0.072, -0.212 | -0.442, -0.644 |
| L-Cysteine (N) | set27IT048, set27IT049 | -0.016, -0.122 | -0.211, -0.060 | 0.137, 0.228 |
| L-Glutamine (N) | set27IT044, set27IT045 | 0.150, 0.011 | -0.104, 0.107 | -0.455, -0.243 |
| L-Histidine (N) | set27IT062, set27IT063 | 0.235, 0.049 | -0.005, -0.081 | 0.028, 0.086 |
| L-Isoleucine (N) | set27IT066, set27IT067 | 0.089, 0.260 | -0.103, 0.054 | 0.164, 0.024 |
| L-Leucine (N) | set27IT068, set27IT069 | 0.203, 0.310 | 0.118, 0.194 | 0.182, 0.200 |
| L-Lysine (N) | set27IT050, set27IT051 | 0.180, 0.162 | 0.055, 0.031 | 0.235, 0.082 |
| L-Methionine (N) | set27IT058, set27IT059 | 0.490, -0.086 | 0.196, -0.077 | -0.364, -0.114 |
| L-Ornithine (N) | set27IT042, set27IT043 | -0.075, 0.008 | -0.181, 0.016 | 0.049, -0.107 |
| L-Phenylalanine (N) | set27IT064, set27IT065 | -0.069, 0.233 | -0.138, -0.117 | 0.024, -0.188 |
| L-Proline (N) | set27IT054, set27IT055 | -0.047, 0.021 | 0.017, 0.015 | 0.163, 0.139 |
| L-Serine (N) | set27IT072, set27IT073 | -0.022, 0.054 | 0.023, -0.193 | 0.126, 0.045 |
| L-Threonine (N) | set27IT070, set27IT071 | 0.127, 0.074 | -0.019, -0.021 | -0.041, -0.009 |
| L-Valine (N) | set27IT060, set27IT061 | 0.029, -0.129 | -0.075, -0.075 | 0.054, -0.088 |
