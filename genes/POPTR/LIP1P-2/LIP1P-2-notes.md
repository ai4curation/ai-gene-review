# LIP1P-2 notes

- Reviewed existing GOA annotations against `LIP1P-2-uniprot.txt` and GOA provenance.
- Core interpretation: Chloroplastic radical SAM lipoyl synthase that inserts sulfur atoms into octanoylated lipoyl domains to produce protein-bound lipoate.
- Poplar cofactor, reaction and ligand-feature record: [file:POPTR/LIP1P-2/LIP1P-2-uniprot.txt].

## Evidence for SAM binding and plastidial lipoylation

For LIP1P-2, the cofactor note identifies exchangeable SAM on the catalytic iron-sulfur cluster. The annotated reaction consumes two SAM molecules per octanoyl substrate. The NEW binding row therefore uses IC with GO:0016992. The reference structure distinguishes that cluster from the auxiliary sulfur-donating cluster. [source: PMID:25100160 "The cluster required for reductive SAM cleavage conserves the features of the radical SAM superfamily, but the auxiliary cluster is bound by a CX4CX5C motif unique to lipoyl synthase."]

The functional assays were on the Arabidopsis and tomato enzymes. Yasuno and Wada identified the Arabidopsis plastidial cDNA, demonstrated complementation and observed chloroplast targeting. [source: PMID:12062419 "In this study, Arabidopsis thaliana LIP1p cDNA for a plastidial form of lipoic acid synthase has been identified. We show that it encodes a lipoic acid synthase by demonstrating its ability to complement an Escherichia coli mutant lacking lipoic acid synthase activity. We also show that LIP1p is targeted to chloroplasts."] The tomato YFP fusions distinguished the two organellar forms. [source: PMID:32244096 "In line with bioinformatic predictions, we determine that yellow fluorescent protein tagged versions of SlLIP1 and SlLIP1p are mitochondrially- and plastidially-localised, respectively."]

QuickGO on 2026-12-28 returned GO:1904047 for all five same-role comparators (QueE, two MoaA proteins and two PqqE proteins) and for neither poplar paralog. For the two imported GO:0009107 rows, the ontology records inconsistent usage as the reason for retirement and GO:0009249 as the replacement. [QuickGO obsoletion record](https://www.ebi.ac.uk/QuickGO/term/GO:0009107)
