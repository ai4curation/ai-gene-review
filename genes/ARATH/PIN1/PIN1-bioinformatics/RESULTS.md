# Which BIG gene were the fusion fragments of Modrego et al. 2023 cloned from?

## Question

The GOA row `PIN1 located_in ER body` (GO:0010168, IDA, PMID:36398993, assigned by
TAIR) cites a paper on the tomato *rosette* mutant, which maps to the tomato BIG gene
(Solyc02g089260). The only ER-body observation in the paper is the localisation of a
fusion of the C-terminal region of "the BIG protein" to mScarlet-i, expressed in
Arabidopsis cotyledons. The text of the paper cached in this repository
(`publications/url_https___oup.silverchair-cdn.com_article-minimal_6833154.md`) does not
say whether the BIG fragments come from the tomato gene or from Arabidopsis BIG
(At3g02260). The answer decides which gene product the observation belongs to.

## Method

The Materials and Methods print three cloning primers, two for fragment III and one for
fragment VI. `big_primer_match.py` checks that the three primers occur verbatim in the
cached text of the paper and then searches both strands of the two coding sequences for
the longest exact match of each primer.

- Arabidopsis BIG: `AT3G02260.1-cds.fa`, coding sequence of the canonical transcript
  AT3G02260.1 (TAIR10).
- Tomato BIG: `Solyc02g089260.4.1-cds.fa`, coding sequence of mRNA-Solyc02g089260.4.1
  (assembly SL4.0), which Ensembl Plants lists as the one-to-one ortholog of AT3G02260.

Both files were downloaded on 2026-12-04 from the Ensembl REST service
(`https://rest.ensembl.org/sequence/id/<id>?type=cds`, Ensembl release 116, Ensembl
Genomes 63). The script uses the standard library only:

```
python big_primer_match.py > output.txt          # from this folder
python big_primer_match.py --download            # fetch the two sequences again first
```

## Output (verbatim, `output.txt`, run 2026-12-04)

```
primers found verbatim in the cached paper text: 3 of 3

sequence	cds_length_nt	primer	primer_length	longest_exact_match	strand	unmatched_5prime_nt	unmatched_3prime_nt	cds_start_1based	cds_end_1based	codon_of_start	in_frame	nt_from_match_start_to_cds_end
Arabidopsis BIG, AT3G02260.1	15297	fragment III, first primer	22	22	+	0	0	5224	5245	1742	yes	10074
Arabidopsis BIG, AT3G02260.1	15297	fragment III, second primer	25	20	-	5	0	8348	8367	2783	no	6950
Arabidopsis BIG, AT3G02260.1	15297	fragment VI primer	21	21	+	0	0	14539	14559	4847	yes	759
tomato BIG, Solyc02g089260.4.1	15315	fragment III, first primer	22	9	+	1	12	9178	9186	3060	yes	6138
tomato BIG, Solyc02g089260.4.1	15315	fragment III, second primer	25	8	+	1	16	4034	4041	1345	no	11282
tomato BIG, Solyc02g089260.4.1	15315	fragment VI primer	21	11	+	7	3	768	778	256	no	14548
```

## Interpretation

All three primers match the coding sequence of Arabidopsis BIG and none matches tomato BIG.

- The first primer of fragment III and the primer of fragment VI match the Arabidopsis
  coding sequence over their whole length, on the coding strand and in frame.
- The second primer of fragment III matches the opposite strand with its 20 nucleotides
  at the 3' end; the five unmatched nucleotides are at its 5' end, where cloning primers
  carry added sequence.
- In tomato BIG the longest exact matches are 9, 8 and 11 nucleotides and none includes
  the 3' end of a primer, so they are chance matches.
- The primer of fragment VI starts at the first nucleotide of codon 4847. The coding
  sequence has 5,098 codons and a stop codon, so the primer lies 759 nucleotides before
  its end and the sequence from the primer to the stop codon encodes 252 residues. The
  paper localises "the 251-aa C-terminal region"; fragment VI is the last of the six
  fragments and fits that description to within one residue. The difference of one
  residue was not resolved here.

The fragments with primers were therefore amplified from the Arabidopsis BIG gene
(At3g02260, UniProtKB:Q9SRU2). Fragment VI is taken to be the C-terminal region whose
fusion the paper localises to the endoplasmic reticulum and to ER bodies, because it is
the last of the six fragments and its primer lies where a C-terminal fragment of that
size begins. The ER-body observation concerns a fragment of Arabidopsis BIG.

## Limits

- Fragments I, II, IV and V were synthesised and have no primers in the text; they are
  not covered. Only fragment VI matters for the ER-body result.
- Supplementary Table S1 of the paper, which lists the fusions, was not read.
- The search is for exact matches. It shows which gene the primers were designed on, not
  the sequence of the finished constructs.
