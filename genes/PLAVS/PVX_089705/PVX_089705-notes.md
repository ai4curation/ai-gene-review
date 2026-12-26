# PVX_089705 | Get3 (ASNA1)

The Sal-1 sequence A5K5W9 and the experimentally studied 3D7 homolog Q8I1T8 both belong to PTHR10803:SF3. The “arsenical pump” alternative name reflects the larger ATPase family. The seven electronic Sal-1 rows concern ATP use, location and protein targeting. The sequence publication describes genome sequencing: “We sequenced the genome of P. vivax to shed light on its distinctive biological features, and as a means to drive development of new drugs and vaccines.” [PMID:18843361](https://pubmed.ncbi.nlm.nih.gov/18843361/) · [Family membership](../../../interpro/panther/PTHR10803/PTHR10803-entries.csv)

## What transfers from 3D7

Kumar et al. identified substrate and receptor interactions. “Western blots showing the co-association of recombinant PfGet3 (middle) with the Ni-NTA pulldown fractions of recombinant 6×his-PfBOS1 (red arrowhead; left) or 6×his-PfUSE1 (black arrowhead; left).” Their summary distinguishes candidate interactors from validated pairs. “In addition, our proximity labelling studies either definitively identified or shortlisted the other eligible GET constituents, and our in vitro association studies validated associations between PfGet3 and the corresponding homologs of Get4 and Get2 in P. falciparum.” The Get2 assay used its cytosolic domain. This supports membership of Get3 in the targeting complex during handoff. The composition of the native Sal-1 receptor is open. “Identification and validation of PfGet1 along with homologs of the plasmodial Get5/UBL4A/Bag6 forms the next challenge in our understanding of GET pathway in this parasite.” [PMID:34780541, Figures 4–6](https://pubmed.ncbi.nlm.nih.gov/34780541/)

The microscopy distinguishes a cytosolic pool from ER-associated puncta. “Western blot showing the expression of PfGet3 (arrowhead, top) at ~43-kDa in infected erythrocytes (3D7; right lane) but not in uninfected (UI; left lane) red blood cells.” “Live cell microscopy of PfGet3-GFP transgenic parasites further showed the presence of the diffused cytosolic fluorescence as well as punctate PfGet3-GFP spots in the perinuclear region, thus confirming the distribution profiles seen in the IFA images (Fig 3F).” The endogenous protein also showed partial overlap with ER markers. “In trophozoites and schizonts, the concentrated puncta of PfGet3 showed good colocalization with the ER chaperone PfBiP and the ER-resident parasite protease Plasmepsin V (Fig 3D) thereby suggesting that a fraction of PfGet3 was at the vicinity of the parasite ER.” These data support the proposed Sal-1 cytosolic location and transient ER association by orthology. [PMID:34780541, Figure 3](https://pubmed.ncbi.nlm.nih.gov/34780541/)

## Carrier activity and ATP turnover

Yeast reconstitution distinguishes the carrier from its receptor. “Here we show that Get3, the yeast homolog of the TA-interacting factor Asna1/Trc40, specifically recognizes TMDs of TA proteins destined for the secretory pathway.” “Get3-TA protein complexes are recruited for endoplasmic reticulum (ER) membrane insertion by the Get1/Get2 receptor.” These experiments and the 3D7 cargo associations support GO:0140597, currently named “protein carrier activity” (the repository term cache has “protein carrier chaperone”). [PMID:18724936](https://pubmed.ncbi.nlm.nih.gov/18724936/) · [GO:0140597](https://www.ebi.ac.uk/QuickGO/term/GO:0140597)

“Here we present crystal structures of yeast Get3 in 'open' (nucleotide-free) and 'closed' (ADP.AlF(4)(-)-bound) dimer states.” Rome et al. measured the effect of substrate on ATP turnover: “Further, upstream and downstream components actively regulate the Get3 ATPase cycle to ensure the precise timing of ATP hydrolysis in the pathway: the Get4/5 TA loading complex locks Get3 in the ATP-bound state and primes it for TA protein capture, whereas the TA substrate induces tetramerization of Get3 and activates its ATPase reaction 100-fold.” The Sal-1 entry assigns an ATP-binding segment at residues 44–51 by HAMAP. Its kinetics remain inferred. [PMID:19675567](https://pubmed.ncbi.nlm.nih.gov/19675567/) · [PMID:23610396](https://pubmed.ncbi.nlm.nih.gov/23610396/) · [UniProt features](PVX_089705-uniprot.txt)

## PANTHER and PAINT

PTN000849294 is the 3D7 Get3 leaf. TreeGrafter assigns ATP hydrolysis, GET complex membership and tail-anchored insertion at that leaf. Sal-1 has three corresponding electronic rows and no IBA. If Sal-1 enters the PAINT reference set, evaluate the ancestral gains for transfer. The catalytic term originates at PTN000085951 and the other two at PTN000085952. The scope of complex membership is the measured receptor contact in the homolog; it does not specify a Sal-1 Get1 identity. [Node records](../../../interpro/panther/PTHR10803/PTHR10803-paint.tsv) · [Donor trace](PVX_089705-bioinformatics/RESULTS.md)

Reproduce the trace from the repository root with the PANTHER 19.0 database and the 2026-08-28 TreeGrafter export. [TreeGrafter download](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```sh
uv run python genes/PLAVS/PVX_089705/PVX_089705-bioinformatics/trace_donor.py \
  /path/to/PANTHER19.0.sqlite /path/to/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz
```

Europe PMC returned the 3D7 study and its preprint on 2026-12-26 for `PVX_089705 OR A5K5W9 OR (TITLE_ABS:Plasmodium AND (TITLE_ABS:Get3 OR TITLE_ABS:ASNA1 OR TITLE_ABS:"tail-anchored proteins"))`. No direct Sal-1 experiment was identified. Falcon and its Perplexity fallback lacked credentials; the primary publications were checked directly.

## Get3 site comparison

Global alignment of the two repository UniProt sequences preserves the yeast ATP-binding loop and catalytic aspartate in Sal-1. Yeast CKRC aligns to VAHC in Sal-1, so the first zinc-coordinating cysteine is absent at the aligned site. The 3D7 study reports a separate substitution in its homolog. “Instead PF3D7_0415000 alignment displayed LxxC residues in which the first cysteine was replaced with leucine.” Zinc coordination remains unresolved in Sal-1. Reproduce the alignment with `uv run python genes/PLAVS/PVX_089705/PVX_089705-bioinformatics/compare_get3_sites.py`. [Alignment results](PVX_089705-bioinformatics/site_comparison.md) · [PMID:34780541, Fig. 2A](https://pubmed.ncbi.nlm.nih.gov/34780541/)
