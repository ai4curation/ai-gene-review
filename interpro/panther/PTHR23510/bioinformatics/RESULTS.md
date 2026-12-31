# PTHR23510 classification

Run `python interpro/panther/PTHR23510/bioinformatics/classification.py` from the repository root and redirect stdout to `classification.tsv`. The input is the family’s reviewed-member CSV, the pinned PANTHER 19 release SQLite database and current UniProt records. The table includes the yeast protein assayed by Wang et al. and the YajR accession on the root PAINT row.

The human channel is Q8NHS3. The budding-yeast SF3 member P53748 is PUL3 (YNR062C). The yeast protein assayed in the human-channel study is YCR023C, accession P25351. Their distinct locus identifiers matter when evaluating chloride selectivity across SF3. [source: PMID:34910516 "The yeast CLN7 homolog, YCR023C (from Saccharomyces cerevisiae), is also predicted to have 12 membrane-spanning domains (Fig. 4E)."]

### Mouse experimental annotations used for transfer

From the repository root, run `python interpro/panther/PTHR23510/bioinformatics/mouse_sources.py` to regenerate `mouse_sources.tsv`. The query selects the exact GO term, mouse MFSD8 and MGI as the assigning group. MGI cites Danyukova et al. (PMID:29514215) for the maturation IMP and the separate PMID:35087090 for the mitochondrial IMP. The table identifies annotation provenance. The experimental results are assessed from the publications.
