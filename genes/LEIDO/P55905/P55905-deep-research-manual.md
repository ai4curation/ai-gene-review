# P55905 manual deep-research fallback

## Literature

The only PMID linked from the UniProt record is Joshi, Dwyer and Nakhasi 1993 (PMID:8479459), the cDNA study that isolated L. donovani clone A41 from an axenic-amastigote cDNA library and reported that its predicted open reading frame was similar to a Bacillus subtilis spore-germination gene, `gerC`. The cached record is abstract-only and does not directly assay COQ5 methyltransferase activity, ubiquinone production, or mitochondrial localization.

## Family and computational evidence

UniProt curates P55905 as a mitochondrial 2-methoxy-6-polyprenyl-1,4-benzoquinol methylase by HAMAP/UniRule, with EC 2.1.1.201, Rhea 28286, ubiquinone biosynthesis, and a peripheral matrix-side mitochondrial inner-membrane location. The same record places P55905 in PTHR43591:SF24, the UbiE/COQ5 and MenG quinone C-methyltransferase subfamily.

The reviewed PTHR43591 family file treats GO:0008168 methyltransferase activity as family-wide but too broad for SF24 proteins that have a specific quinone methyltransferase call. Its local PAINT snapshot records PTN001297884 IBD rows for both GO:0008425 2-methoxy-6-polyprenyl-1,4-benzoquinol methyltransferase activity and GO:0006744 ubiquinone biosynthetic process.

`just paint-losses LEIDO P55905` reported that P55905 is not a leaf of the current PTHR43591 tree, so the absent L. donovani GO-Central IBA row should be handled as a candidate accession-scope or taxon-scope lead rather than as evidence that PAINT pruned the COQ5 activity from this lineage.

## Synthesis

The automated annotations are internally consistent for a mitochondrial Leishmania COQ5 ortholog. The specific EC/Rhea/UniRule GO:0008425 row should be accepted as the core molecular function, GO:0006744 should be accepted as the pathway it serves, and the mitochondrial inner-membrane and extrinsic-component rows should both be accepted from HAMAP/UniRule localization. GO:0008168 and GO:0042181 are correct ancestors of the accepted activity and pathway, but too general now that the COQ5 reaction and ubiquinone biosynthesis are asserted directly.
