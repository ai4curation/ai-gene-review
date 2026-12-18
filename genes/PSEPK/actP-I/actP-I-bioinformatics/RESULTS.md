# Acetate fitness of the three KT2440 ActP paralogs

PP_1743 insertions reduced fitness in both replicates at both 5 and 20 mM acetate.
PP_2797 and PP_3272 insertion scores remained within 0.2 of zero in all four acetate samples.

| Experiment | Acetate (mM) | PP_1743 | PP_2797 | PP_3272 |
| --- | ---: | ---: | ---: | ---: |
| set1IT084 | 20 | -0.936 | 0.005 | 0.074 |
| set1IT085 | 20 | -1.272 | -0.065 | 0.109 |
| set1IT086 | 5 | -1.549 | -0.013 | 0.000 |
| set1IT087 | 5 | -2.067 | -0.181 | 0.044 |

The measurements are pooled transposon fitness scores from the aerobic potassium acetate conditions in set 1 of the Borchert et al. KT2440 compendium. They measure relative growth within a mixed population. A near-zero score can reflect compensation or a substrate absent from the experiment. The 20 mM pooled phenotype of PP_1743 differs from the wild-type-like growth of the isolated deletion at 20 mM acetate in Henríquez et al., Fig. 5C. The assays differ in design and neither measures acetate flux through the isolated protein. [Fitness compendium](https://pubmed.ncbi.nlm.nih.gov/38323821/), [individual deletion study](https://doi.org/10.1128/spectrum.02923-22)

Run `python acetate_fitness.py` in this directory to reproduce the table from the pinned release. For a local copy of the same release, pass `--data-dir` with the directory containing `updated_sample_table.csv` and `rb_tn_Seq_332.csv`. The script joins samples by experiment name and genes by locus tag. [Source data at the pinned revision](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

An independent KT2440 deletion series provides another comparison. At 5 g/L acetate, the single, double and triple ActP deletion strains grew similarly to wild type. The triple mutant also grew across the range examined for wild type. These individual-strain growth curves constrain how essential the carriers are under the tested conditions. They leave open transport activity at lower concentrations and the origin of the PP_1743 competitive fitness effect. [Doctoral thesis, Figure 33](https://publications.rwth-aachen.de/record/1035095/files/1035095.pdf#page=139)
