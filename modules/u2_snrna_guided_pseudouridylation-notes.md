# U2 guide and H/ACA core records

## What the yeast experiments establish

Ma and colleagues identified the 5′ pocket of the budding yeast guide and tested the requirement for snR81 in a deletion strain. [source: PMID:15962000 "Remarkably, sequence comparison indicated a perfect match between the guide sequence in the 5′ pocket and the sequence surrounding U42 of yeast U2 snRNA, positioning U42 perfectly at the pocket for pseudouridylation (see Figure 6D )."] [source: PMID:15962000 "As shown in Figure 9 , the formation of both Ψ42 in U2 (panel U2, lane 8) and Ψ1051 in 25S rRNA (panel 25S, lane 8) was abolished in the snR81-deletion strain (compare lane 8 with 6)."]

The yeast guide and protein perturbations tested the activity of the whole particle. [source: PMID:15962000 "Using the snR81-deletion strain, Nhp2p- or Cbf5p-conditional depletion strain, and a cbf5 mutation strain, we further demonstrated that the pseudouridylase activity is dependent on snR81 snoRNP in vivo."] In a separate biochemical study, Li and colleagues reconstituted the yeast protein core with an H/ACA RNA. [source: PMID:22085967 "We reconstituted functional Saccharomyces cerevisiae H/ACA RNPs with recombinant proteins Cbf5, Nop10, Gar1, and Nhp2 and a two-hairpin H/ACA RNA; determined the crystal structure of a Cbf5, Nop10, and Gar1 ternary complex at 1.9 Å resolution; and analyzed the structure-function relationship of the yeast complex."]

Yeast U2 also has two inducible sites with different enzymes. [source: PMID:21131909 "Here, we demonstrate that pseudouridylation of Saccharomyces cerevisiae U2 snRNA can be conditionally induced. While only Ψ35, Ψ42 and Ψ44 are detected in U2 under normal conditions, nutrient deprivation leads to additional pseudouridylation at positions 56 and 93."] [source: PMID:21131909 "Detailed analyses have shown that Pus7p, a single polypeptide pseudouridylase known to modify U2 at position 35 and tRNA at position 13, catalyses Ψ56 formation, and that snR81 RNP, a box H/ACA RNP known to modify U2 snRNA at position 42 and 25S rRNA at position 1051, catalyses Ψ93 formation."]

## Guide identity and Iowa II protein assignments

The 201-nucleotide RNAcentral record and the S288C SNR81 locus have identical RNA sequences after converting genomic T to U. SNR81 is SGD:S000081375 (YNCO0006W). The RNAcentral identifier in the module specifies this yeast guide. [SGD locus](https://www.yeastgenome.org/locus/S000081375) · [RNAcentral sequence](https://rnacentral.org/rna/URS00003377F1/559292)

The following lines occur verbatim in both UniProtKB records of each pair, checked 2026-12-25. The yeast accessions identify subunits of the assayed complex. The Iowa II accessions identify candidates for those roles.

**Cbf5**. Budding yeast [P33322](https://rest.uniprot.org/uniprotkb/P33322.txt) and Iowa II [Q5CU83](https://rest.uniprot.org/uniprotkb/Q5CU83.txt) ([cgd3_3850 review](https://github.com/ai4curation/ai-gene-review/pull/9629)).

```text
DR   PANTHER; PTHR23127:SF0; H_ACA RIBONUCLEOPROTEIN COMPLEX SUBUNIT DKC1; 1.
```

**Nop10**. Budding yeast [Q6Q547](https://rest.uniprot.org/uniprotkb/Q6Q547.txt) and Iowa II [A3FQB7](https://rest.uniprot.org/uniprotkb/A3FQB7.txt) ([cgd1_530 review](https://github.com/ai4curation/ai-gene-review/pull/9725)).

```text
DR   PANTHER; PTHR13305:SF0; H_ACA RIBONUCLEOPROTEIN COMPLEX SUBUNIT 3; 1.
```

**Gar1**. Budding yeast [P28007](https://rest.uniprot.org/uniprotkb/P28007.txt) and Iowa II [Q5CRR6](https://rest.uniprot.org/uniprotkb/Q5CRR6.txt) ([cgd5_1760 review](https://github.com/ai4curation/ai-gene-review/pull/9713)).

```text
DR   PANTHER; PTHR23237:SF6; H_ACA RIBONUCLEOPROTEIN COMPLEX SUBUNIT 1; 1.
```

**Nhp2**. Budding yeast [P32495](https://rest.uniprot.org/uniprotkb/P32495.txt) and Iowa II [Q5CV05](https://rest.uniprot.org/uniprotkb/Q5CV05.txt) ([cgd3_760 review](https://github.com/ai4curation/ai-gene-review/pull/9734)).

```text
DR   OrthoDB; 5364946at2759; -.
DR   OMA; AADYKEM; -.
```

The two Nhp2 records share a eukaryotic OrthoDB group and an OMA group. Their broader PANTHER L7Ae family also contains proteins with other RNA partners.

## Origin and limits of the snRNA inference

QuickGO records an electronic GO:0031120 annotation for Iowa II Q5CU83 from TreeGrafter, GO_REF:0000118, with PTN001138283. The PANTHER 20.0 mapping (2026-12-15) names a process shared by snRNA substrates. It specifies no U2 site or guide. [QuickGO record](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ5CU83&goId=GO%3A0031120) · [TreeGrafter mapping](https://data.pantherdb.org/ftp/downloads/paint/20.0/2026-12-15/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR23127:AN122	PTHR23127:SF0  GO:0000495;GO:0009982;GO:0031118;GO:0031120;GO:0031429;GO:1990481;  PC00071;	PTN001138283
```

Europe PMC, 2026-12-25, title/abstract search: `(TITLE_ABS:"Cryptosporidium" AND TITLE_ABS:(pseudouridylation OR pseudouridine OR snR81) AND TITLE_ABS:("U2" OR spliceosomal)) OR TITLE_ABS:"cgd3_3850"`. The search returned zero records for a site-resolved Iowa II U2 assignment. A sequence-family assignment alone cannot distinguish U2 from another snRNA substrate.
