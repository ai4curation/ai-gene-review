# Human BEND4

## Human chromatin binding and transcription

Tagged BEND4 occupies genomic regulatory sites and promotes target expression in human AML cells. Sequence specificity and partner dependence remain open. The GOA mapping is InterPro:IPR018379 BEN domain > GO:DNA binding ; GO:0003677.

[PMID:42251161] “MV4-11 cells stably expressing BEND4-Myc or an empty vector control (GFP-Myc) were cultured under standard conditions.”

[PMID:42251161] “Consistent with this, our ChIP-seq analysis confirmed predominant but not exclusive promoter-proximal BEND4 binding (~ 35.7% within 1 kb of TSS), with additional occupancy at intronic and distal intergenic regulatory regions, and integration with RNA-seq data identified 96 high-confidence direct transcriptional targets.”

[PMID:42251161] “To identify genes directly regulated by BEND4, we integrated ChIP-seq targets with RNA-seq differentially expressed genes and identified 96 overlapping genes as potential direct transcriptional targets of BEND4 (Fig. 5F).”

[PMID:42251161] “Consistent with the expression pattern of BEND4, these genes were significantly downregulated in THP-1 BEND4-KD cells (Fig. 5G) and upregulated in MV4-11 BEND4-OE cells (Fig. 5H), confirming their direct transcriptional regulation by BEND4.”

[PMID:42251161] “Indeed, ChIP-seq profiling confirmed strong BEND4 enrichment around peak summits relative to input (Fig. S13A), with read density sharply centered at peak summits across all called peaks (Fig. S13B), and predominant binding at promoter-proximal regions (Fig. S13C), indicating a primary role in promoter-associated transcriptional regulation.”

[PMID:35144965] “We found that many human BEN domains (including from NACC1, NACC2, BANP, BEND4, and BEND7) bore clear similarities in their overall predicted tertiary structures (Fig. 7A).”

## Mouse comparison

Mouse Bend4 interacts with Oct4 and occupies regions bordering open chromatin during differentiation. A Bend4 BEN-domain perturbation affects the Stella reporter. The study distinguishes Bend4 from the separately assayed Bend5.

[PMID:34731408] “Similar to Bend5, Flag-tagged mouse Bend4 could also co-IP with GST-tagged Oct4 (Fig. 5A).”

[PMID:34731408] “Stella-GFP mESCs stably expressing Flag-tagged Bend4 or Bend5 were cultured in EpiLC-inducing media.”

[PMID:34731408] “When we superimposed ATAC-seq and Flag ChIP-seq peaks at the Stella locus, we found Bend5/Bend4-binding peaks to concentrate near the boundaries of open and closed chromatin (Fig. 7A, red box).”

[PMID:34731408] “As shown in Fig. 5G, disrupting the Bend4 BEN domain led to markedly reduced numbers of GFP+ cells, suggesting that Bend5 regulation of Stella expression was dependent on the BEN domain of Bend4.”

## Repair

Yao et al. report increased DNA repair and binding to Ku80. The abstract does not give a double-strand-break-specific endpoint or an NHEJ reporter result. The broad positive repair term reflects the authors’ conclusion. The comet assay and Ku80 IP are the outstanding figure checks.

[PMID:38926248] “To understand the function and mechanism of BEN domain-containing protein 4 (BEND4) in pancreatic cancer, eight cell lines and a total of 492 cases of pancreatic neoplasia samples were included in this study.”

[PMID:38926248] “Mechanistically, BEND4 involves non-homologous end joining signaling by interacting with Ku80 and promotes DNA damage repair.”

## Localization and context

Vero-cell imaging and the human chromatin data support a nuclear pool. The single HPA036850 antibody has an Approved grade and supplies a finer staining pattern. Independent evidence for the fibrillar center is lacking. The reported tumor-cell network phenotype does not establish angiogenesis.

[PMID:35221871] “Immunofluorescence microscopy analysis of wild-type and mutant BEND4 expressing Vero cells showed nuclear and cytoplasmic localization.”

[PMID:35221871] “Wild-type BEND4 displayed a network-like distribution, whereas mutant BEND4 showed a juxtanuclear distribution pattern.”

[file:genes/human/BEND4/BEND4-source-observations.md] “Mainly localized to the nucleoli fibrillar center. In addition localized to the nucleoplasm and cytosol.”

[file:genes/human/BEND4/BEND4-source-observations.md] “<verification type="reliability">approved</verification>”

[PMID:43191416] “Functionally, BEND4 overexpression enhanced VM capacity in parental LNCaP cells and restored the reduced VM capacity observed in PSMA KO LNCaP cells (Figure 4D,E).”

## Domain and isoform limits

The BEND3 structure is a paralog comparison. In the human BEND4 Swiss-Prot record, the displayed BEN feature spans 390–498. Isoforms 2 and 5 lack residues 442–534, while isoform 3 changes part of the domain. Binding activities have not been assigned individually to these truncated forms.

[PMID:35144965] “We obtained a high-resolution structure of BEND3-BD4 bound to its preferred binding site, which reveals how BEND3 identifies cognate DNA targets and shows differences with one of its non-DNA-binding BEN domains (BD1).”

[file:genes/human/BEND4/BEND4-uniprot.txt] “FT   VAR_SEQ         442..534
FT                   /note="Missing (in isoform 2 and isoform 5)"”

## Coverage

Manual literature search in Europe PMC for BEND4, CCDC4, BEN domain and DNA binding, with primary reports checked for construct and species. The Perplexity provider was unavailable. The GO-CAM index contains no Q6ZU67 hit. QuickGO comparator checks found positive transcriptional regulation on LEF1 and EP300, nucleus on fellow BEN proteins BANP and BEND3, chromatin binding on CREBBP and EP300, and positive regulation of DNA repair on BRCA1 and ABRAXAS1. The NHEJ module describes Ku end binding, while BEND4 remains a candidate accessory factor.

## Ontology and assay boundaries

QuickGO is_a/part_of ancestor checks on 2026-12-27 place GO:0003682 (chromatin binding) and GO:0003677 (DNA binding) on separate branches under binding. GO:0031490 (chromatin DNA binding) descends from both and requires contact with DNA in chromatin. Human ChIP directly detects chromatin association. The core uses the binding activity and the nuclear location. A standalone GO:0000785 component row would rest on the same occupancy observation and was not added. GO:0045944 is a narrower polymerase-specific transcription claim. GO:2001034 falls under GO:2000781 and both descend from GO:0045739. The pancreatic abstract supports the last term.
