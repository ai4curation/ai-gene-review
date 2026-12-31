# Pyridoxal kinase in P. falciparum 3D7

## Vitamin B6 salvage

Wrenger et al. measured phosphate transfer by recombinant PfPdxK. Their abstract reports “K(m) values for the B6 vitamers pyridoxine and pyridoxal and for ATP”. Table I also reports turnover of pyridoxamine. Müller et al. identify the “natural substrates pyridoxal and pyridoxamine” and attribute the natural-vitamer values in their Table 1 to the earlier assay. These measurements establish substrate use during catalysis. They do not measure equilibrium binding. [PMID:15590634, Table I](https://doi.org/10.1074/jbc.M412475200) · [PMID:19197387, Table 1 and Discussion](https://doi.org/10.1371/journal.pone.0004406)

Pyridoxal phosphorylation supplies PLP directly. Müller et al. describe the role of PdxK as “to activate B6 vitamers salvaged from the host”. Their PfPdxK-GFP fusion had an “even distribution in the parasite's cytosol (Fig. 4A)”. The reaction corresponds to the existing vitamer phosphorylation step. [PMID:19197387, abstract and Figure 4A](https://doi.org/10.1371/journal.pone.0004406) · [Vitamin B6 module, pdxk_step](../../../modules/vitamin_b6_plp_metabolism.yaml)

The singlet-oxygen IDA cites Wrenger et al. Figure 3 measures the two de novo synthase genes, summarized in the abstract as “an elevated transcriptional level of pdx1 and pdx2”. Figure 4 includes pdxK in a separate developmental series. The stage comparison supplies no PdxK-specific stress evidence. [PMID:15590634, Figures 3 and 4](https://www.sciencedirect.com/science/article/pii/S0021925819630206)

## Protein identity and source annotations

QuickGO assigns 15 positive rows to C6KT01 (PF3D7_0616000, taxon 36329). On 25 December 2026 the UniProtKB accession reported deletion from the Ensembl sequence source. A UniProtKB search for the locus in proteome UP000001450 returned no entry, and UniParc UPI0000085683 listed no active UniProtKB cross-reference. UniSave version 97 (release 2026_03, 2 September 2026), UniParc, and RefSeq XP_966146.1 have identical 497-residue sequences. Their SHA-256 digest, computed from the uppercase residues without a newline, is `3fc9295b11be6994661aa98c6fb47c8d8bcfabdf06ace37cf39074e6ba2d9ac3`. C6KT01 identifies the rows under review. [QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=C6KT01) · [UniSave](https://rest.uniprot.org/unisave/C6KT01?format=txt&versions=97) · [UniParc](https://www.uniprot.org/uniparc/UPI0000085683) · [RefSeq](https://www.ncbi.nlm.nih.gov/protein/XP_966146.1)

NCBI places PF3D7_0616000 on chromosome 6. The chromosome sequencing paper describes how “we assign Gene Ontology terms to the predicted gene products”. The two ISS rows have empty WITH/FROM fields. [NCBI Gene 3885897](https://www.ncbi.nlm.nih.gov/gene/3885897) · [PMID:12368867](https://pubmed.ncbi.nlm.nih.gov/12368867/)

## PAINT coverage

PANTHER 19.0 places PfPdxK at PTN000829868 in PTHR10534:SF2. PAINT propagates kinase activity, PLP salvage, and cytosol from PTN000056594. Each seed set spans its bacterial and eukaryotic branches. There are five steps and no duplication between the IBD node and the recipient. The recipient rows name eight activity seeds, four salvage seeds, and three cytosol seeds. The family activity IBD also lists RGD:1566085, which is absent from the recipient's WITH/FROM. [Recipient placement](PDXK-phylo.yaml) · [Family IBD rows](../../../interpro/panther/PTHR10534/PTHR10534-paint.tsv) · [Family review](../../../interpro/panther/PTHR10534/PTHR10534-review.yaml)

All three IBA terms already reach this accession. The follow-up for GOA and PAINT is to retain the link to PF3D7_0616000 if the retired UniProtKB identifier is replaced.

## Structural and localization evidence

Wrenger et al. explicitly proposed “a cytosolic localization of Pdx1, Pdx2, and PdxK” from targeting-sequence analysis. Müller et al. tested localization with an overexpressed PfPdxK-GFP fusion. Figure 4A shows an “even distribution in the parasite's cytosol”. [PMID:15590634, Results, p. 5244](https://doi.org/10.1074/jbc.M412475200) · [PMID:19197387, Figure 4](https://doi.org/10.1371/journal.pone.0004406.g004)

Gao et al. identify “AMP-PNP and PL” in the active site of recombinant 3D7 PfPdxK. Figure 3C resolves one Mg²⁺ at the nucleotide site, coordinated by Asp318, water and the nucleotide analogue. UniProt annotates residues 318, 348 and 386 as Mg²⁺-binding features from the same structure. The figure identifies Asp318 as the direct protein ligand. The PANTHER alignment covers 272 of the 497 parasite residues. The internal repeat-rich insertion described in Figure 1 accounts for much of the coverage difference. UniProt places the kinase domain at residues 312–464. [6SU9](https://www.rcsb.org/structure/6SU9) · [Gao et al., Figures 1–3](https://doi.org/10.3390/cryst9100534) · [PANTHER alignment](PDXK-phylo.yaml) · [UniProt record](PDXK-uniprot.txt)
