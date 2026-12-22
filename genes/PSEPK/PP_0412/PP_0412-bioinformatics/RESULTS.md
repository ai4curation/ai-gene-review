# Substrate evidence for the PP_0411–PP_0414 ABC transporter

Li et al. identified PP_0411–PP_0414 among the strongly induced proteins during growth of wild-type KT2440 on 1,4-butanediol. They refer to this operon as a spermidine/putrescine transporter. The reported deletion had no detectable effect on growth on 1,4-butanediol. The results describe the deletion as PP_0411–14, whereas Table 1 lists the strain as ΔPP_0411–13. The experiment therefore cannot resolve a PP_0414-specific phenotype. The study measured protein abundance and growth. It did not measure uptake of a polyamine or diol by this complex. [Li et al., Results and Table 1](https://doi.org/10.3389/fmicb.2020.00382)

## Insertion fitness

The table reports the deposited KT2440 gene fitness scores for every single-substrate carbon- or nitrogen-source sample in the Borchert compendium annotated with 4-aminobutyric acid (GABA), β-alanine, spermidine or putrescine dihydrochloride. Run `python fitness.py` from this directory to regenerate it. The script joins experiment names in the sample metadata to the corresponding columns of the normalized fitness matrix at a fixed source revision. PP_0411 is the ATPase neighbor. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Source tables](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Experiment | Condition | PP_0411 | PP_0412 | PP_0413 | PP_0414 |
| --- | --- | ---: | ---: | ---: | ---: |
| set7IT042 | 4-Aminobutyric 10 mM (C) | -4.525 | -3.090 | -2.865 | -3.654 |
| set27IT014 | 4-aminobutyric (N) | -0.107 | -0.181 | -0.317 | -0.055 |
| set27IT015 | 4-aminobutyric (N) | -0.181 | -0.128 | -0.354 | -0.219 |
| set27IT040 | Beta-alanine (N) | -1.136 | -1.217 | -1.251 | -1.497 |
| set27IT041 | Beta-alanine (N) | -1.268 | -1.307 | -1.374 | -1.220 |
| set28IT027 | spermidine (N) | 0.003 | 0.093 | -0.012 | 0.033 |
| set28IT028 | spermidine (N) | -0.126 | -0.009 | -0.050 | -0.060 |
| set29IT006 | Putrescine (N) | 0.046 | -0.079 | 0.012 | 0.236 |
| set29IT007 | Putrescine (N) | -0.034 | 0.050 | -0.153 | -0.013 |

All four locus scores were negative in the single GABA carbon-source sample and in both β-alanine nitrogen-source samples. The GABA nitrogen-source scores were closer to zero, as were the putrescine and spermidine nitrogen-source scores. These comparisons concern distinct growth conditions. The four genes lie in the same operon, so polar effects may contribute to their common fitness pattern. Neither the pattern nor its absence in another condition establishes which compound binds the receptor or crosses the membrane.

## ATPase reference sequence

The PP_0411 evidence comes from UniProt Q88QS7, entry version 156 (4 November 2026), sequence version 1. The archived bytes have SHA-256 `2b3e0b77dcbed44b9d92196fc9e57460bf74ca7ef3236e9fcd25da2b0bc9a04a`. The versioned copy identifies the source used for the PotA domain and ATP-binding feature even if a later PP_0411 review uses another release. [UniSave entry version 156](https://rest.uniprot.org/unisave/Q88QS7?format=txt&versions=156)
