# Evidence for Anopheles gambiae AGAP011299 (PGAP1)

## Native evidence

UniProt A0A1S4H698 links AGAP011299-PA to a 1,005-residue protein in the PEST reference proteome. The two publications on its UniProt record describe genome sequencing. The gene has four GOA rows, two ancestral IBA gains and two electronic mappings. There is no imported biological-process row. On 2026-12-31 neither Europe PMC search below found a MED-indexed abstract describing a mosquito PGAP1 assay. An unindexed experiment or one named only in the body of a paper could escape these searches.

- `(TITLE_ABS:(AGAP011299 OR A0A1S4H698) AND SRC:MED)`
- `TITLE_ABS:Anopheles AND TITLE_ABS:(PGAP1 OR "inositol deacylase" OR "inositol deacylation")`

The RuleBase function comment includes ER-associated degradation and quality control. Its experimental precedent concerns a particular misfolded yeast reporter. Fujita et al. report, “We have constructed a mutant form of the beta-1,3-glucanosyltransferase Gas1p (Gas1*p) as a model misfolded GPI-anchored protein.” They add, “Disruption of BST1, which encodes GPI inositol deacylase, caused a delay in the degradation of Gas1*p.” The endogenous mosquito substrates and their fates remain unknown. [Fujita et al., PMID:16319176](https://pubmed.ncbi.nlm.nih.gov/16319176/)

## Catalytic mechanism and orthology

The released PTHR15495 PAINT file dates both the deacylase and ER gains to PTN000398233 (Eukaryota). The target is PTN000398281. The route to this leaf contains only speciation events and no annotated loss. Both mammalian activity seeds join the mosquito at PTN000398236 (Bilateria). The rat and yeast ER seeds enclose it within their common ancestor PTN000398235 (Opisthokonts). The rat and human alignments each cover 882 columns, 88% of the mosquito protein. PANTHER release 19.0 places all three in SF7. The curated rat sequence, target domains and primary experiments provide additional checks on this assignment.

In the 2004 abstract, “Substitution of a conserved putative catalytic serine with alanine resulted in a complete loss of function, indicating that PGAP1 is the GPI inositol-deacylase.” The reviewed rat Pgap1 record identifies the tested residue as Ser174 and links the substitution to that paper. The reporter rescue in the separate human study used N-terminally FLAG-tagged wild-type and p.Leu197del human PGAP1 in deficient hamster CHO cells. “The wild-type PGAP1 cDNA rescued PI-PLC sensitivity (Figure 4A, left panels).” A purified Chaetomium thermophilum ortholog released fatty acid from a fluorescent GPI-anchored reporter made in human PGAP1-knockout cells. “Additionally, in an orthogonal thin-layer chromatography assay, the cPGAP1 reaction produced fatty acids (Fig. 1f).” [Tanaka et al., PMID:14734546](https://pubmed.ncbi.nlm.nih.gov/14734546/) · [Reviewed rat PGAP1](https://www.uniprot.org/uniprotkb/Q765A7/entry) · [Murakami et al., PMID:24784135](https://pubmed.ncbi.nlm.nih.gov/24784135/) · [Fungal PGAP1 study, PMID:38167496](https://pubmed.ncbi.nlm.nih.gov/38167496/)

Run the following from the checkout root with the repository's PANTHER 19.0 release available. The script maps the rat sequence position onto the family alignment, then maps the same column onto the complete human and mosquito sequences. The output uses one-based coordinates. In column 185, the rat and human sequences retain Ser174 and the mosquito sequence retains Ser167 in its predicted PGAP1 hydrolase domain. This identifies a candidate catalytic residue in the mosquito protein.

```sh
uv run python genes/ANOGA/AGAP011299/AGAP011299-bioinformatics/catalytic_serine.py |
  diff - genes/ANOGA/AGAP011299/AGAP011299-bioinformatics/catalytic_serine.tsv
```

The target UniProt feature table lists eight predicted helices and the PGAP1 membrane domain at residues 710–957. Rat Pgap1 has experimental ER membrane localization. Budding yeast Bst1 also resides predominantly in the ER. The organelle row identifies where anchor deacylation occurs and the membrane row identifies where the integral enzyme resides. [Tanaka et al., PMID:14734546](https://pubmed.ncbi.nlm.nih.gov/14734546/) · [Elrod-Erickson and Kaiser, PMID:8862519](https://pubmed.ncbi.nlm.nih.gov/8862519/)

## Process term and comparator checks

QuickGO exact-term searches on 2026-12-31 used `/services/annotation/search` with `goId=GO:0120574`, `goUsage=exact` and each UniProt gene product ID. Rat Pgap1 (Q765A7) carries the term by IMP from PMID:14734546. Human PGAP1 (Q75T13) has no exact process row. Human PGAP3 (Q96FM1), another anchor-remodeling enzyme, carries the term by IMP, including PMID:17021251 and PMID:24439110. PGAP2 (Q9UHJ9) also carries it by ISS. The positive rat query checks the proposed donor and shows that the exact search returns the expected result. Its experimental annotation, conserved catalytic site and ortholog assays support ISO on the mosquito. [QuickGO rat annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q765A7&goId=GO%3A0120574&goUsage=exact)

GO:0120574 covers modification after transfer of the GPI anchor to protein. Its is_a/part_of ancestors include protein maturation (GO:0051604). GO:0006506, GPI anchor attachment, does not appear in the is_a/part_of ancestors returned by QuickGO. The four imported rows describe locations or molecular activities. The GO-CAM index on main contained no rows for A0A1S4H698, Q765A7, Q75T13 or P43571. [GO:0120574 definition and hierarchy](https://www.ebi.ac.uk/QuickGO/term/GO:0120574)
