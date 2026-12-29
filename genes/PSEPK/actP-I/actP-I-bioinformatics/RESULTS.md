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

## PANTHER grafts

Both KT2440 grafts descend from the acetate IBD node PTN000213736. In PANTHER 19.0 the path from that node is PTN000213736 → PTN000213744 → PTN000213750 (ActP-II and ActP-III) → PTN002457446 (ActP-I). The generic transport IBDs are at the root, PTN005155964. The more deeply nested ActP-I graft has the highest reported identity to the E. coli acetate carrier (79%, compared with 68% for ActP-II and 59% for ActP-III). These graft positions trace the inherited annotation. Inferring the direction of substrate evolution would require ancestral substrate evidence beyond the placement of these three sequences. [Paralog sequence comparisons](https://doi.org/10.3390/microorganisms9081558)

To reproduce from the repository root with the PANTHER 19.0 release database installed, run the following. The GOA files name the grafts in the acetate IEA rows. The standard gene phylogeny extractor only emits files for IBA rows. [Family PAINT assertions](../../../../interpro/panther/PTHR48086/PTHR48086-paint.tsv)

```python
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease().tree("PTHR48086")
for graft in ("PTN000213750", "PTN002457446"):
    print([tree.ptn_of[node] for node in tree.lineage(tree.an_of[graft])])
```
