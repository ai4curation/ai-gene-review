# Gluconate uptake in KT2440

## Evidence for the two loci

Pause et al. assign the inner-membrane gluconate uptake step to PP_3417 and PP_0652 in Figure 1. Table 1 identifies the pair as “gluconate transporters (gntT, PP_3417 and PP_0652)”. Their KT-KG strain lacks both carriers and gluconokinase. The strain retaining the gluconate route (KT-GL) grew aerobically on glucose at a rate similar to wild type. These comparisons resolve the route. They cannot assign a rate or a requirement to either individual carrier. [Figure 1 and Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832537/)

The KT2440 iJN1463 model assigns the inner-membrane D-gluconate reaction GLCNt2rpp to PP_3417 or PP_0652. The reaction record lists gluconate and a proton in the periplasm on one side and in the cytoplasm on the other. The OR rule treats these proteins as alternative carriers. Proton coupling and reversibility are model assumptions for these loci. [BiGG reaction record](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/GLCNt2rpp)

Chen et al. measured glucose- and gluconate-responsive expression of gntT in KT2440. In the gcd mutant, which separates responses to glucose and its periplasmic oxidation product, gluconate strongly induced gntT and the adjacent gluconokinase gene gnuK. Table 1 identifies a GnuR binding peak at gntT. These experiments establish regulation of PP_3417. They did not measure substrate flux through the encoded protein or test regulation of PP_0652. [Figures 2–3 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11590683/)

## Locus-specific glucose fitness

For the matched 20 and 40 mM D-glucose carbon-source series in set 1 of Borchert et al., join the two locus rows of the published fitness matrix to the sample table by experiment name. All four samples used the same KT2440 insertion library under aerobic conditions. Values below are the deposited gene fitness scores. [Fitness matrix](https://github.com/fModules/putida-code/blob/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data/rb_tn_Seq_332.csv) · [Sample metadata](https://github.com/fModules/putida-code/blob/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data/updated_sample_table.csv)

| Experiment | D-glucose (mM) | PP_3417 | PP_0652 |
| --- | ---: | ---: | ---: |
| set1IT078 | 40 | -1.806 | -0.070 |
| set1IT079 | 40 | -1.588 | -0.178 |
| set1IT080 | 20 | -1.365 | 0.027 |
| set1IT081 | 20 | -1.311 | 0.059 |

Disruption of PP_3417 reduced fitness at both glucose concentrations. PP_0652 fitness stayed near zero in the same four samples. Glucose can yield gluconate by periplasmic oxidation. These pooled growth phenotypes distinguish the paralogs under the tested conditions but cannot identify a transported solute or rule out PP_0652 activity. The sample metadata contain no gluconate-only condition. [Borchert et al., original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10949508/)

## Comparison with a characterized member

Both KT2440 proteins match PANTHER PTHR30354:SF22, the subfamily of E. coli K-12 GntT (P39835). The broader IPR003474 family includes permeases with other substrates. Global pairwise alignment of each target to P39835 gave 206 identical positions out of 452 alignment columns for PP_3417 and 170 out of 467 for PP_0652. The alignments used the three deposited UniProt sequences, Biopython PairwiseAligner, BLOSUM62, gap opening −10 and extension −0.5, with terminal gaps included. [E. coli GntT, entry version 170](https://rest.uniprot.org/unisave/P39835?versions=170&format=txt) · [PANTHER family review](../../../../interpro/panther/PTHR30354/PTHR30354-review.yaml)

Porco et al. measured gluconate uptake by the E. coli GntT system. Daley et al. studied inner-membrane protein topology in E. coli, and the reviewed P39835 record attributes its inner-membrane localization to that study. Together these support a substrate and location hypothesis for SF22. The kinetic properties measured in E. coli cannot distinguish the KT2440 paralogs. [Porco et al.](https://doi.org/10.1128/jb.179.5.1584-1590.1997) · [Daley et al.](https://doi.org/10.1126/science.1109730)

## Reproduce the comparisons

Run these commands from the repository root. The first script joins the pinned Borchert fitness matrix to its sample metadata by experiment name and prints the table above. The second uses Biopython to align the three UniProt records in this PR.

```sh
uv run python genes/PSEPK/gntT/gntT-bioinformatics/glucose_fitness.py
uv run python genes/PSEPK/gntT/gntT-bioinformatics/carrier_identity.py
```
