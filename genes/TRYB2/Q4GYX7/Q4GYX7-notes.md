# Canonical histone H3 of Trypanosoma brucei

## Structural identity

UniProtKB Q4GYX7 represents seven chromosome 1 loci. The H3 sequence in the recombinant particle is Tb927.1.2430. [PMID:37427792](https://pubmed.ncbi.nlm.nih.gov/37427792/) “Plasmids encoding histones from T. brucei brucei (protein sequences corresponding to H2A: Tb927.7.2820, H2B: Tb927.10.10480, H3: Tb927.1.2430 and H4: Tb927.5.4170) were received as a gift from the Janzen lab (31).” The H3–H4 dimers associate through H3 to form the central tetramer. [PMID:37427792](https://pubmed.ncbi.nlm.nih.gov/37427792/) “Within the H3-H4 tetramer, amino acid substitutions affecting steric packing between H3–H3 and the H3–H4 interface likely alter the stability of the T. brucei tetramer and octamer.” [PMID:37427792](https://pubmed.ncbi.nlm.nih.gov/37427792/) “The T. brucei NCP forms a characteristic coin-like shape, compacting and bending DNA around the core of the histone octamer (Figure 1D).”

In 8COM, H3 chain A Arg66 (Q4GYX7 Arg67) contacts DNA chain J DA 17 (NH2–OP1, 2.50 Å). Chain E Lys61 (Q4GYX7 Lys62) contacts DNA chain I DC 19 (NZ–OP1, 2.97 Å). These two distances are measurements of the deposited coordinates. The chain alignments begin at displayed residue 2. The alignment and atom records below use PDB author identifiers. [8COM coordinates](https://files.rcsb.org/download/8COM.cif.gz)

```text
1  1 8COM A 1 ? 132 ? Q4GYX7 2   ? 133 ? 1   132
5  1 8COM E 1 ? 132 ? Q4GYX7 2   ? 133 ? 1   132
ATOM 234   N NH2   . ARG A 1 66  ? 114.439 158.040 141.274 1.00 82.86  ? 66  ARG A NH2   1
ATOM 9829  O OP1   . DA  J 6 90  ? 115.750 160.123 140.843 1.00 113.21 ? 17  DA  J OP1   1
ATOM 2920  N NZ    . LYS E 1 61  ? 134.405 112.853 103.091 1.00 96.18  ? 61  LYS E NZ    1
ATOM 7113  O OP1   . DC  I 5 92  ? 133.099 110.493 101.858 1.00 138.88 ? 19  DC  I OP1   1
```

## H3 in the nucleus

Goos et al. assayed procyclic Lister 427 nuclei and searched a TREU927 protein database. [PMID:28727848](https://pubmed.ncbi.nlm.nih.gov/28727848/) “Nuclei of procyclic Trypanosoma brucei Lister 427 cells were purified in four independent experiments essentially as described in [10,16].” [PMID:28727848](https://pubmed.ncbi.nlm.nih.gov/28727848/) “The trypanosome protein database TREU927 version 8.0 (11,567 entries) was downloaded from www.tritrypdb.org [18].” The independent immunoblot also detected H3. [PMID:28727848](https://pubmed.ncbi.nlm.nih.gov/28727848/) “In addition, histone H3 was detected by western blot (lower panel, H3).” The S1B nuclear proteome sheet identifies a group of seven H3 products. Below are cells B1:F1 and B643:F643. The peptide group cannot distinguish the seven individual loci. [PMID:28727848, supplementary S1 workbook](https://doi.org/10.1371/journal.pone.0181884.s002)

```text
Protein.IDs	pvalue_nuc_vs_wce	NES	NES calculated by imputation (no WCL)	Product.Description
Tb927.1.2550;Tb927.1.2530;Tb927.1.2510;Tb927.1.2490;Tb927.1.2470;Tb927.1.2450;Tb927.1.2430	0.0209014236523087	2.03506171088461		histone H3, putative
```

Halliday et al. used endogenous fluorescent fusions in TREU927-derived procyclic SmOxP9 cells. [PMID:30550896](https://pubmed.ncbi.nlm.nih.gov/30550896/) “T. brucei procyclic form SmOxP9 [80] cells (derived from TREU 927, expressing T7 RNA polymerase and tetracycline repressor) were grown in SDM-79 media (Life Technologies) with 10% (v/v) FCS (Life Technologies).” [PMID:30550896](https://pubmed.ncbi.nlm.nih.gov/30550896/) “Our tagging approach introduces the mNeonGreen [16] open reading frame into the endogenous locus of the target gene to allow expression of a protein with an amino (N) or carboxyl (C) fluorescent tag.” The T. brucei images are in Fig. 2. [PMID:30550896](https://pubmed.ncbi.nlm.nih.gov/30550896/) “Reference protein localisations for procyclic trypomastigote form T. brucei. Widefield fluorescence images for each protein are laid out in the same format: Left, an overlay of the phase contrast (grey), mNG fluorescence (green) and Hoechst DNA stain (magenta) and right, the mNG fluorescence in greyscale.” Table 1 links nucleoplasm to the N-terminal fusion of Tb927.1.2430, alongside its Leishmania ortholog in the next column. [PMID:30550896](https://pubmed.ncbi.nlm.nih.gov/30550896/) (Table 1, structure, location, GO ID, protein, terminus, T. brucei ID and L. mexicana ID)

```text
Nucleus	nucleoplasm	GO:0005654	H3	N	Tb927.1.2430	LmxM.10.0990
```

 [PMID:30550896](https://pubmed.ncbi.nlm.nih.gov/30550896/) “A nucleoplasm protein localisation gives a nuclear lumen signal that is excluded from the nucleolus.”

All seven TrypTag locus records report nucleoplasm. The call for Tb927.1.2510 is C-terminal. The three dated GeneDB IDA rows identify no individual image. The fluorescent distribution does not distinguish soluble H3 from chromosome-bound H3. [TrypTag data and PMID:36804636](https://pubmed.ncbi.nlm.nih.gov/36804636/)

Tb927.1.2430 | N | [{"localisation": "nucleoplasm"}]
Source: https://tryptag.org/database/Tb927.1.2430.json

Tb927.1.2450 | N | [{"localisation": "nucleoplasm"}]
Source: https://tryptag.org/database/Tb927.1.2450.json

Tb927.1.2470 | N | [{"localisation": "nucleoplasm"}]
Source: https://tryptag.org/database/Tb927.1.2470.json

Tb927.1.2490 | N | [{"localisation": "nucleoplasm"}]
Source: https://tryptag.org/database/Tb927.1.2490.json

Tb927.1.2510 | C | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}]
Source: https://tryptag.org/database/Tb927.1.2510.json

Tb927.1.2530 | N | [{"localisation": "nucleoplasm"}]
Source: https://tryptag.org/database/Tb927.1.2530.json

Tb927.1.2550 | N | [{"localisation": "nucleoplasm"}]
Source: https://tryptag.org/database/Tb927.1.2550.json

## Chromatin marks

The H3K4me3 chromatin map comes from anti-H3K4me3 ChIP in a Dot1B-null line. [PMID:20347883](https://pubmed.ncbi.nlm.nih.gov/20347883/) “We therefore generated a specific antibody to T. brucei H3K4me3 and performed chromosome immunoprecipitation and high-throughput sequencing.” [PMID:20347883](https://pubmed.ncbi.nlm.nih.gov/20347883/) “We thus pursued all further experiments using a Dot1B null strain.” [PMID:20347883](https://pubmed.ncbi.nlm.nih.gov/20347883/) “We show that H3K4me3 is enriched at the start of polycistronic transcription units at divergent strand-switch regions and at other sites of RNA polymerase II transcription reinitiation.” This maps a histone modification at transcription start regions. The enrichment by itself does not demonstrate that H3 initiates transcription.

The methyltransferase assays used canonical recombinant T. brucei nucleosomes. [PMID:38503750](https://pubmed.ncbi.nlm.nih.gov/38503750/) “Kinetic progression of individual H3K76 methylation species was monitored by quantitative MS for Δ42-DOT1A and full-length DOT1A (Fig. 2d and Supplementary Figs. 3 and 4). Reactions were performed with 0.125 μΜ enzyme and 1.0 μM of the recombinant T. brucei canonical nucleosome as the substrate.” [PMID:38503750](https://pubmed.ncbi.nlm.nih.gov/38503750/) “In higher eukaryotes, a single DOT1 histone H3 lysine 79 (H3K79) methyltransferase processively produces H3K79me2/me3 through histone H2B mono-ubiquitin interaction, while the kinetoplastid Trypanosoma brucei di-methyltransferase DOT1A and tri-methyltransferase DOT1B efficiently methylate the homologous H3K76 without H2B mono-ubiquitination.” Mature H3 Lys4 and Lys76 are displayed Q4GYX7 Lys5 and Lys77, respectively. The reviewed sequence is version 1 and the UniProt chain PRO_0000462861 spans residues 2–133. [UniProt Q4GYX7, chain and PTM features](https://www.uniprot.org/uniprotkb/Q4GYX7/entry)

The mitotic timing of the methyl mark is relevant to the chromosome-alignment annotation. [PMID:16916638](https://pubmed.ncbi.nlm.nih.gov/16916638/) “Trypanosoma brucei has two homologs, DOT1A and DOT1B, which are responsible for dimethylation and trimethylation of H3K76, respectively (K76 in T. brucei is synonymous to K79 in other organisms). K76 dimethylation is only detectable during mitosis, whereas trimethylation occurs throughout the cell cycle.” The experiment measures histone modification and cell-cycle timing.

## Phosphate ion binding

The affinity experiment used polymeric phosphate in cell lysate. [PMID:30230089](https://pubmed.ncbi.nlm.nih.gov/30230089/) “In this work, using polyP as bait we identified > 25 putative protein targets in cell lysates of both Trypanosoma cruzi and Trypanosoma brucei.” [PMID:30230089](https://pubmed.ncbi.nlm.nih.gov/30230089/) “A Mascot search against T. brucei Lister 427 database led to the identification of 35 potential polyP-binding proteins identified in both experiments performed, from which 28 have been annotated as putative proteins with a predicted function, and 7 appear as hypothetical proteins (Table 1).” Table 1 identifies the Lister 427 database hit as “histone H3, putative”, Tb427.01.2430. The directly checked table row is reproduced below. Enrichment by this bait does not establish that H3 binds a free phosphate ion. [PMID:30230089, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6281790/#T1)

```text
58/69	histone H3, putative	Tb427.01.2430	133	11.60
```

## PAINT donors and the kinetochore

The chromosome alignment annotation draws on canonical H3 in fission yeast and CID in fly. [PMID:20929775](https://pubmed.ncbi.nlm.nih.gov/20929775/) “Here, we show that the phosphorylation of histone H3-threonine 3 (H3-pT3) mediated by Haspin cooperates with Bub1-mediated histone 2A-serine 121 (H2A-S121) phosphorylation in targeting the CPC to the inner centromere in fission yeast and human cells.” [PMID:20929775](https://pubmed.ncbi.nlm.nih.gov/20929775/) “H3-pT3 promotes nucleosome binding of survivin, whereas phosphorylated H2A-S121 facilitates the binding of shugoshin, the centromeric CPC adaptor.” The fly fusion-cell experiment uses CID as the centromeric landmark. [PMID:17534428](https://pubmed.ncbi.nlm.nih.gov/17534428/) “To confirm that these three proteins were bona fide components of the Drosophila kinetochore, we generated D-mel cell lines stably expressing EGFP fusions of dmMis12, dmNuf2 and dmNdc80. For each cell-line the localization of the fusion protein was determined relative to the known centromeric protein CID/CENP-A at different cell cycle stages.” In T. brucei the relevant targeting machinery includes KIN-A and KKT8. [PMID:38564240](https://pubmed.ncbi.nlm.nih.gov/38564240/) “Here, we identify two orphan kinesins, KIN-A and KIN-B, as bona fide CPC proteins in Trypanosoma brucei, the kinetoplastid parasite that causes African sleeping sickness.” [PMID:38564240](https://pubmed.ncbi.nlm.nih.gov/38564240/) “We show that the C-terminal unstructured tail of KIN-A interacts with the KKT8 complex at kinetochores, while its N-terminal motor domain promotes CPC translocation to spindle microtubules.”

The kinetochore assembly gain draws on centromeric H3 variants. The GOA row includes fission yeast Cnp1 (PomBase:SPBC1105.17) among seven donors. The committed PAINT gain dated 20260828 contains six and omits Cnp1. Both sets are variant-specific. In the donor experiment, mistargeting CENP-A recruited a subset of kinetochore proteins. [PMID:11682612](https://pubmed.ncbi.nlm.nih.gov/11682612/) “To test this hypothesis, we experimentally mistargeted CENP-A to non-centromeric regions of chromatin and determined whether other centromere-kinetochore components were recruited.” [PMID:11682612](https://pubmed.ncbi.nlm.nih.gov/11682612/) “CENP-A-containing non-centromeric chromatin assembles a subset of centromere-kinetochore components, including CENP-C, hSMC1, and HZwint-1 by a mechanism that requires the unique CENP-A N-terminal tail.” In T. brucei the primary studies identify a different recruitment pathway. [PMID:24582333](https://pubmed.ncbi.nlm.nih.gov/24582333/) “Here, we report the identification of 19 kinetochore proteins (KKT1-19) in Trypanosoma brucei. The majority is conserved among kinetoplastids, but none of them has detectable homology to conventional kinetochore proteins.” [PMID:36129769](https://pubmed.ncbi.nlm.nih.gov/36129769/) “We also show that the divergent polo boxes of KKT3 are sufficient to recruit KKT2 in trypanosomes. Furthermore, we demonstrate that the divergent polo boxes of KKT2 interact directly with KKT1 and that KKT1 interacts with KKT6.” The authors report the taxonomic limit of the sequence comparison. [PMID:24582333](https://pubmed.ncbi.nlm.nih.gov/24582333/) “Their genome sequences have so far failed to reveal any CENP-A homolog (Lowell and Cross, 2004; Berriman et al., 2005), suggesting that kinetoplastids assemble kinetochores without CENP-A, possibly using a distinct set of proteins.” These results distinguish a CENP-A-specific recruitment role from the structural function demonstrated for Q4GYX7. [PTHR11426 source gains](../../../interpro/panther/PTHR11426/PTHR11426-paint.tsv)

The UniProt location mappings cited by the electronic nucleus and chromosome rows are reproduced below. [UniProt location export](https://rest.uniprot.org/locations/stream?query=%28id%3ASL-0191%20OR%20id%3ASL-0468%29&format=tsv&fields=id,name,gene_ontologies)

```text
Subcellular location ID	Name	Gene Ontologies
SL-0191	Nucleus	GO:0005634:nucleus
SL-0468	Chromosome	GO:0005694:chromosome
```

The automated research providers returned no report. The review uses the primary papers, supplementary workbook, deposited structure and tagged-locus records directly.
