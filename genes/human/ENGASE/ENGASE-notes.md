# ENGASE evidence notes

## What the human assays measure

Suzuki and colleagues purified the enzyme from hen oviduct, used peptide sequences to identify the human gene, and expressed the human cDNA in COS-7 cells. Their substrate was radiolabeled glycoasparagine GP-IVB, Asn(Man4GlcNAc4). Soluble extracts gained approximately 100-fold activity. The “Assay for ENGase” subsection identifies the substrate, and Table 2 reports the activity of the transfected cell extracts. It leaves open how much native glycoprotein turnover the enzyme accounts for in cells. [Suzuki et al., 2002, methods and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC124980/)

Chantret and colleagues followed free oligosaccharides in human HepG2 cells. Silencing ENGASE delayed conversion of species with two reducing-end GlcNAc residues (fOSGN2) to species with one (fOSGN). The authors also detected a smaller contribution to free-glycan production over a one-hour chase. The knockdown separates the intracellular clearance reaction from the in vitro substrate assay. MAN2C1 further trims the glycan before lysosomal degradation. [Chantret et al., 2010, figures 1–3](https://doi.org/10.1371/journal.pone.0011734)

Hirayama and colleagues assayed purified human ENGASE on pyridylamino-labeled free glycans to help design a selective NGLY1 reporter. Table 1 reports relative activities of 100 for Man6, 72.5 for Man9 and 6.57 for the agalacto-biantennary glycan. These measurements establish biochemical substrate preference. The HepG2 experiment above establishes the intracellular consequence. [Hirayama et al., 2024, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11065741/#tbl1)

Yoshida and colleagues investigated Nrf1/NFE2L1 in the context of impaired NGLY1-dependent processing. ENGASE can leave a GlcNAc on glycosylated asparagine, providing a substrate for the ubiquitination machinery. The identity and contribution of endogenous protein substrates when NGLY1 is functional remain open. [Yoshida et al., 2024](https://pubmed.ncbi.nlm.nih.gov/39116872/)

## What the inherited process term means

The Gene Ontology defines GO:0006491 (N-glycan processing) as follows.

> The conversion of N-linked glycan (N = nitrogen) structures from the initially transferred oligosaccharide to a mature form, by the actions of glycosidases and glycosyltransferases. The early processing steps are conserved and play roles in glycoprotein folding and trafficking.

The GO record lists two direct parent relationships.

```obo
is_a: GO:0009101 ! glycoprotein biosynthetic process
relationship: part_of GO:0006487 ! protein N-linked glycosylation
```

[GO source record at the checked revision](https://github.com/geneontology/go-ontology/blob/0e10880d96fa430adb715a5d90724e0a3bb58c19/src/ontology/go-edit.obo#L65054-L65063) · [QuickGO term record](https://www.ebi.ac.uk/QuickGO/term/GO:0006491)

The GO:0006491 IBD at PTN004410260 cites two Arabidopsis proteins. TAIR assigns GO:0006491 by IDA to both At5g05460/ENGASE1 (F4JZC2, SF1) and At3g11040/ENGASE2 (Q9SRL4, SF6) from PMID:21796445. The study measured the substrate specificities of recombinant plant enzymes and the loss of single-GlcNAc free glycans in the double knockout. Cleavage of a glycan during degradation can occur while the glycan is free or attached to protein. Assigning a biosynthetic maturation role would require evidence that cleavage helps generate the mature glycoform. The human knockdown independently supports GO:0009313, oligosaccharide catabolic process. [Plant study](https://pubmed.ncbi.nlm.nih.gov/21796445/) · [GO:0006491](https://www.ebi.ac.uk/QuickGO/term/GO:0006491) · [GO:0009313](https://www.ebi.ac.uk/QuickGO/term/GO:0009313)

## Reactome event hierarchy

R-HSA-8853379 lists “mannosyl-glycoprotein endo-beta-N-acetylglucosaminidase activity of ENGASE [cytosol]” as the catalyst activity. Its outputs include GlcNAc (Man)9-5 and unfolded protein:GlcNAc, both in the cytosol. The direct parent is the ER calnexin/calreticulin cycle (R-HSA-532668). An unfolded protein is a substrate in this child event, and the modelled product remains unfolded. [Reaction](https://reactome.org/content/detail/R-HSA-8853379) · [Parent pathway](https://reactome.org/content/detail/R-HSA-532668)

## Family scope in PANTHER release 19.0

The SF4 leaves are cassava A0A2C9V476 (AN167, 734 residues) and castor bean B9S462 (AN168, 693 residues). Comparing their release alignment rows with human AN17 gives 187 identical residues across 612 jointly occupied columns for cassava and 196 across 608 for castor bean. These counts use the PTHR13246 alignment from the release SQLite store and exclude a column if either sequence has a gap. Cassava A0A2C9V476 also matches the GH85 Pfam domain PF03644. Neither SF4 sequence is an experimental PAINT seed. Broad sequence coverage supports the family assignment but leaves physiological substrate preference open. [Cassava protein](https://www.uniprot.org/uniprotkb/A0A2C9V476/entry)

The other side of the root from Eukaryota contains a single leaf, Q8CZ52 (AN1, SF1), with the GH85 domain PF03644 and InterPro TIM barrel IPR005201. InterPro links this family to the independently characterized Endo-D structure 2W91 from a different strain. This supports shared glycan-core hydrolysis across the root. It does not identify the cellular substrate pool for each member. [Q8CZ52](https://www.uniprot.org/uniprotkb/Q8CZ52/entry) · [Structure 2W91](https://www.rcsb.org/structure/2W91)
