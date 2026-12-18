# DctA paralogs in Pseudomonas putida KT2440

PP_1188 insertions had a fitness score of −2.767 on 10 mM succinate. PP_2056 scored +0.077 and PP_2255 scored −0.167 in the same population. The release contains one matching aerobic succinate carbon-source experiment. Transposon fitness measures competitive growth and can reflect downstream effects. A near-zero score allows for compensation or activity under different conditions. The two aspartate experiments supplied nitrogen and provide no direct measurement of amino acid transport. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/)

| Experiment | Nutrient | PP_1188 | PP_2056 | PP_2255 |
| --- | --- | ---: | ---: | ---: |
| set10IT043 | Succinate, 10 mM carbon source | −2.767 | +0.077 | −0.167 |
| set27IT038 | L-aspartate, 10 mM nitrogen source | −0.240 | −0.048 | −0.223 |
| set27IT039 | L-aspartate, 10 mM nitrogen source | −0.221 | +0.028 | −0.331 |

## Sequence and phylogeny

PP_1188 shares 80.9% full-length identity with the characterized Pseudomonas aeruginosa PA1183 carrier. PP_2056 shares 53.0% identity with PA1183 and PP_2255 shares 48.4%. The pairwise global alignments used BLOSUM62, a gap opening score of −10 and an extension score of −0.5. The denominator includes all alignment columns.

| KT2440 protein | P. aeruginosa PA1183, Q9I4F5 | E. coli DctA, P0A830 | B. subtilis DctA, P96603 |
| --- | ---: | ---: | ---: |
| PP_1188 | 356/440 (80.9%) | 320/440 (72.7%) | 242/441 (54.9%) |
| PP_2056 | 232/438 (53.0%) | 229/437 (52.4%) | 211/437 (48.3%) |
| PP_2255 | 212/438 (48.4%) | 211/436 (48.4%) | 183/437 (41.9%) |

In PANTHER 19.0, PP_1188 grafts to PTN002450823, the PA1183 leaf. PP_2056 grafts to PTN001735365, the Xanthomonas campestris XCC3346 leaf. PP_2255 grafts to PTN002450817, the P. aeruginosa PA0119 leaf. PA0119 and PA1183 are separated by the duplication at PTN008676267. Valentini et al. disrupted PA1183. Their growth results concern that copy. [Valentini et al., Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3165536/)

All three grafts inherit the fumarate, succinate, malate:proton and L-aspartate assertions from PTN000238506, seeded by E. coli DctA (P0A830). Inner membrane and transmembrane transporter assertions trace to PTN001735301. The common ancestry favors a shared transport mechanism. Each substrate call also depends on how well the donor's substrate range transfers to that paralog. [PAINT assertions, 19.0](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

Run `python compare_dct.py` in this directory for the fitness and alignment tables. The script matches experiments by nutrient, oxygen and nutritional role, then selects genes by locus tag. Use `--data-dir` to read local copies of the two release CSVs. From the project environment, add `--panther-db PATH --ibd-gaf PATH` to print each graft, ancestral path and original assertions using the repository's PANTHER 19.0 release database and the 2026-08-28 PAINT snapshot. The three versioned UniProt flat files supply the homolog sequences. [Pinned fitness data](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

The two L-aspartate nitrogen-source scores for PP_1188 were −0.240 and −0.221. PP_2056 scored −0.048 and +0.028, and PP_2255 scored −0.223 and −0.331. These conditions do not assign aspartate uptake to an individual DctA carrier.
