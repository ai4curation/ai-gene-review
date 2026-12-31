# Human GUCD1

NEDD4-1 binds GUCD1 and controls its stability. GUCD1 is the substrate in this relationship. [source: PMID:24743017 "A yeast two-hybrid interaction assay, aimed at identifying any relevant interaction partners of GUCD1, revealed direct interactions with NEDD4-1 (E3 ubiquitin protein ligase neural precursor cell expressed, developmentally downregulated gene 4), resulting in control of GUCD1 stability."]

The rat cAMP and regeneration annotations derive from changes in expression. Ensembl transfers the rat IEP rows to the human ortholog. [source: PMID:24743017 "Quantitative real-time PCR analysis of Gucd1 from RNA samples prepared from livers of rats at different times after dibutyryl-cyclic AMP (dbcAMP) injection."] [source: PMID:24743017 "Here, by examining different rat and human tissues as well as cell lines, we characterized a highly conserved gene, guanylyl cyclase domain containing 1 (GUCD1), whose modulation occurs in liver regeneration and cell cycle progression in vitro."]

Two human carcinoma studies report migration rescue on microRNA-perturbed backgrounds. In Hep3B, GUCD1 inhibition reversed the increase in migration caused by the miR-370 inhibitor. Neither study isolates the effect of GUCD1 in an unperturbed migration assay. [source: PMID:30799589 "First, to confirm whether GUCD1 is a functional regulator of miR-370, GUCD1 overexpression plasmids were transfected into miR-370 overexpressed HCCLM3 cells."] [source: PMID:30799589 "Subsequently, transwell assay was conducted, and the results demonstrated that GUCD1 restoration could dramatically abrogate the suppressive effects of miR-370 on HCCLM3 cell invasion and migration (Fig. 6B)."] [source: PMID:30799589 "Similarly, GUCD1 inhibition in miR-370-suppressed Hep3B cells could reverse the facilitating functions in Hep3B cell invasion and migration induced by miR-370 inhibitor (Fig. 6C and D)."] [source: PMID:32943922 "Transwell assay revealed that miR-29a-3p caused a remarkable inhibition in the migration and invasion of SNU-387 and Huh7 cells, but the upregulation of GUCD1 rescued the influences (Figure 6L and M)."]

The published correction changes the article title only. Figures 6 and 7 are unaffected. [source: PMID:30900430 "we made a mistake in the title"]

The marker changes after GUCD1 restoration support a link to the mesenchymal phenotype in HCCLM3 cells. [source: PMID:30799589 "The results demonstrated that expression of the EMT-related markers N-cadherin and vimentin were upregulated and that E-cadherin expression was decreased (Fig. 7A and B) in miR-370 overexpressed HCCLM3 cells transfected with GUCD1 overexpression plasmids."]

The two plant studies report cyclase activity in vitro. An enzymatic assay for human GUCD1 was not identified. [source: PMID:12482758 "Furthermore, purified recombinant AtGC1 has Mg(2+)-dependent GC activity in vitro and >3 times less adenylyl cyclase activity when assayed with ATP as substrate in the absence of GTP."] [source: PMID:35269814 "Using in vitro analysis, we demonstrated that recombinant BdGUCD1 is a protein with high guanylyl cyclase activity and lower adenylyl cyclase activity."]

Exact-term comparators for positive regulation of cell migration include human SDCBP and CPNE3 (IMP). [QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?goId=GO:0030335&goUsage=exact&taxonId=9606)

Manual literature search used GUCD1, C22orf13, LLN4, NEDD4, cyclase and liver regeneration. The external deep-research provider was unavailable.

The family membership table joins the PANTHER 19.0 tree leaves to the release node table. It can be reproduced from the database built by `just fetch-panther-release` with the following read-only query.

```sql
SELECT l.an, n.ptn, n.subfamily, l.accession
FROM leaf l JOIN node n USING (family, an)
WHERE l.family = 'PTHR31400' ORDER BY CAST(substr(l.an,3) AS INTEGER);
```

The organism column is the species code in each leaf identifier in PTHR31400-tree.nhx.
