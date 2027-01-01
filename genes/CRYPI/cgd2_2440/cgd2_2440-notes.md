# cgd2_2440, the Iowa II Trm112 homolog

## Identity and inference

A3FQ85 carries the Trm112 family signature IPR039127, the Trm112-like fold IPR005651 and the eukaryotic Trm112 subfamily assignment PTHR12773:SF0. UniProt flags the 130-residue Iowa II sequence as a fragment with a nonterminal first residue. The family assignment does not establish the complete N terminus or an exact partner interface. PubMed searches on 20 December 2026 for the locus, accession, or Cryptosporidium with Trm112 or TRMT112 returned no locus-specific report. [UniProt A3FQ85](https://www.uniprot.org/uniprotkb/A3FQ85/entry), [InterPro IPR039127](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR039127/)

The TreeGrafter assignment PTN000299385 is the eukaryotic speciation node in PTHR12773:SF0. It contains human TRMT112, budding yeast Trm112 and alveolate homologs, including Plasmodium PF3D7_1407500. The reference tree contains no Cryptosporidium leaf. In the August 2026 PAINT IBD file, tRNA methyltransferase activator activity is gained at the parent node PTN000299384 with human Q9UI30 as the experimental seed. The snapshot records methyltransferase activator activity but has no IBD entry for either of the two RNA methylation process terms. The two Iowa II process rows cite TreeGrafter and can be checked against independent partner assays. [PANTHER family topology](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR12773), [PAINT IBD assertions](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

The PF03966 model (Trm112p-like protein) matches residues 55–117 of the 130-residue A3FQ85 fragment. [InterPro alignment for A3FQ85](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF03966/protein/uniprot/A3FQ85)

In PANTHER 20, the Eukaryota speciation node PTN000299385 (PTHR12773:SF0) is a direct child of PTN000299384 (Archaea-Eukaryota). [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR12773)

The PAINT records identify different donors for activator activity and complex membership. The source fields below run through the assigning group. [PAINT IBD GAF, 28 August 2026](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

```text
PANTHER	PTN000299384	PTN000299384		GO:0141106	GO_REF:0000033	IBD	UniProtKB:Q9UI30	F			protein	taxon:	20240613	GO_Central
PANTHER	PTN000299384	PTN000299384		GO:0043528	GO_REF:0000033	IBD	SGD:S000005329	C			protein	taxon:	20240613	GO_Central
```

## What travels with the ortholog assignment

In budding yeast, Trm112 binds Bud23 directly and stabilizes it. Loss of Trm112 impairs installation of m7G1575 in 18S rRNA. Crystal structures show the interface between coactivator and enzyme. The methyltransferase active site belongs to Bud23. The homologous human WBSCR22–TRMT112 complex supports conservation beyond yeast. Iowa II has a Bud23-family protein (Q5CSH5, cgd1_2680). This is a plausible partner for A3FQ85, although neither the interaction nor the Iowa II nucleotide position has been measured. [PMID:22493060](https://pubmed.ncbi.nlm.nih.gov/22493060/), [PMID:25489090](https://pubmed.ncbi.nlm.nih.gov/25489090/), [PMID:25851604](https://pubmed.ncbi.nlm.nih.gov/25851604/), [UniProt Q5CSH5](https://www.uniprot.org/uniprotkb/Q5CSH5/entry)

For tRNA modification, yeast Trm112 supports Trm11 binding to its methyl donor and RNA substrate. Human TRMT112 also activates a different tRNA guanine methyltransferase, THUMPD3. These assays establish conservation of tRNA methyltransferase activation without fixing the same partner or modified guanosine in every organism. The Iowa II protein Q5CQ23 (cgd5_4420) shares the Trm11 subfamily PTHR13370:SF3 with yeast Q12463. That makes it a candidate partner, not an observed Iowa II complex. [PMID:27986851](https://pubmed.ncbi.nlm.nih.gov/27986851/), [PMID:34669960](https://pubmed.ncbi.nlm.nih.gov/34669960/), [UniProt Q5CQ23](https://www.uniprot.org/uniprotkb/Q5CQ23/entry)

## Which experiment underlies the PAINT gain?

QuickGO records a human IDA for Q9UI30 and GO:0141106 from the THUMPD3 study. Its IBA points to PTN000299384. The yeast P53738 experiment cited alongside the human ISS donor examines Trm11, which methylates tRNA at G10. The human assay examines THUMPD3, which modifies G6 and, in tryptophan tRNA, G7. Both support the cofactor role. Neither establishes a specific modified tRNA position in Iowa II. [Human GO annotation](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9UI30&goId=GO%3A0141106&goUsage=exact) · [Human assay](https://pubmed.ncbi.nlm.nih.gov/34669960/) · [Yeast assay](https://pubmed.ncbi.nlm.nih.gov/27986851/)

A separate PAINT gain at PTN000299384 records membership in the tRNA m2G10 methyltransferase complex. Its seed is yeast Trm112 (SGD:S000005329, P53738). SGD and ComplexPortal cite the same interaction experiment, which identified Trm11 and Trm112 in a complex in yeast. Iowa II Q5CQ23 and yeast Trm11 Q12463 both match PTHR13370:SF3. These observations support predicted complex membership in Iowa II while leaving the native interaction unmeasured. [Yeast interaction study](https://pubmed.ncbi.nlm.nih.gov/15899842/) · [Yeast complex annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P53738&goId=GO%3A0043528&goUsage=exact) · [Iowa II candidate partner](https://www.uniprot.org/uniprotkb/Q5CQ23/entry)

Trm112 partners also include protein methyltransferases. Figaro et al. found that the human homologs of Mtq2 and Trm112 methylate the translation termination factor eRF1 in vitro. The study provides comparative context for the breadth of the cofactor family. It contains no measurement of eRF1 methylation in Iowa II. [Figaro et al.](https://pubmed.ncbi.nlm.nih.gov/18539146/)
