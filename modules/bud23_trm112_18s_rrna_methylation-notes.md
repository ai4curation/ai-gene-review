# Bud23–Trm112 and small-subunit rRNA

## Stabilization, catalysis and assembly

In budding yeast, Figaro et al. found that “Trm112 interacts directly with Bud23 in vitro and that it is required for its stability in vivo.” Cells lacking Trm112 also lost the G1575 modification. [PMID:22493060](https://pubmed.ncbi.nlm.nih.gov/22493060/)

White et al. report that “Mutations in Bud23 that inactivated its methyltransferase activity complemented a bud23Delta mutant.” This separates the contribution of the protein to assembly from its methyltransferase activity. [PMID:18332120](https://pubmed.ncbi.nlm.nih.gov/18332120/)

The linked Zorbas PDF is the main article (DOI 10.1091/mbc.E15-02-0073). Figures 3, 6 and 8 appear on PDF pages 5, 8 and 10. Zorbas et al. tested three questions with different readouts in human cells and with the human proteins. In Figure 3A–C, TRMT112 copurified with tagged WBSCR22. The untagged partner alone did not purify on the column. The Results on PDF page 3 say that TRMT112 depletion “led to loss of WBSCR22 detection by Western blot” (Figure 3E). These measurements support stabilization of the catalytic subunit by its binding partner. [Zorbas et al., Figure 3](https://www.lafontainelab.com/wp-content/uploads/Zorbas2015s.pdf#page=5)

For G1639 of human 18S rRNA, the Results on PDF page 7 report that after WBSCR22 depletion “a substantial 62% reduction in methylation level was observed with both primers” (Figure 6B–C). The equivalent site in budding yeast is G1575. Bud23 transfers a methyl group from S-adenosyl-L-methionine to guanine N7. The reaction produces an N7-methylguanosine residue in 18S rRNA and S-adenosyl-L-homocysteine. [Zorbas et al., Figure 6](https://www.lafontainelab.com/wp-content/uploads/Zorbas2015s.pdf#page=8) · [Rhea reaction](https://www.rhea-db.org/rhea/54584)

In Figure 8, WBSCR22 depletion caused accumulation of the 18S-E precursor. Catalytically deficient WBSCR22 supported processing. Thus loss of the protein and loss of its methylation product have different consequences for 18S maturation. [Zorbas et al., Figure 8](https://www.lafontainelab.com/wp-content/uploads/Zorbas2015s.pdf#page=10)

## Iowa II candidates

The cgd1_2680 protein Q5CSH5 matches the Bud23 family IPR039769 and the Bud23 C-terminal domain IPR022238. Its UniProt record marks the 290-residue sequence as a fragment and annotates the C-terminal domain at 205–287. The cgd2_2440 protein A3FQ85 carries the Trm112 family signature IPR039127. Its N terminus is also flagged as incomplete. These features identify two candidate subunits. They do not establish their association or the coordinate of the modified base in Iowa II. [Q5CSH5 sequence record](https://www.uniprot.org/uniprotkb/Q5CSH5/entry) · [A3FQ85 sequence record](https://www.uniprot.org/uniprotkb/A3FQ85/entry)

These InterPro cross-references appear in the Iowa II UniProt entries dated 4 November 2026.

**Q5CSH5, cgd1_2680, entry version 79.** [UniProt flat file](https://rest.uniprot.org/uniprotkb/Q5CSH5.txt)

```text
DR   InterPro; IPR039769; Bud23-like.
DR   InterPro; IPR022238; Bud23_C.
```

**A3FQ85, cgd2_2440, entry version 56.** [UniProt flat file](https://rest.uniprot.org/uniprotkb/A3FQ85.txt)

```text
DR   InterPro; IPR039127; Trm112.
```

The PANTHER 19.0 budding yeast member record places P25627 (BUD23, SGD S000000643) in PTHR12734:SF0. O43709 and Q5CSH5 also belong to PTHR12734:SF0. P53738, Q9UI30 and A3FQ85 belong to PTHR12773:SF0.

Europe PMC title and abstract searches on 22 December 2026 returned no locus-specific study for cgd1_2680, Q5CSH5, cgd2_2440 or A3FQ85. A second search combining Cryptosporidium with Bud23, WBSCR22 or Trm112 also returned no hits. The two Iowa II gene reviews give the corresponding family placements. [Bud23 gene review](https://github.com/ai4curation/ai-gene-review/blob/ea920d3b5467903dfeec6925ce3fb2142497d26d/genes/CRYPI/cgd1_2680/cgd1_2680-ai-review.yaml) · [Trm112 gene review](https://github.com/ai4curation/ai-gene-review/blob/fc7ad4dbbec7b1aecf97c64c6c79fe820d8e42ee/genes/CRYPI/cgd2_2440/cgd2_2440-ai-review.yaml)
