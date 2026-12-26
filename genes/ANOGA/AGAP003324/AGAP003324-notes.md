# Anopheles gambiae NNRE (AGAP003324, Q7Q0G5)

## Reaction and repair

The mosquito NNRE is predicted to interconvert the R and S hydrates of both NADH and NADPH. The yeast enzyme YNL200C and mammalian AIBP supply the S epimers to the repair dehydratase. PMID:21994945, “We also show that eukaryotic proteins homologous to the N-terminal domain of YjeF (apolipoprotein A-1-binding protein (AIBP) in mammals, YNL200C in yeast) catalyze the epimerization of the S and R forms of NAD(P)HX, thereby allowing, in conjunction with the energy-dependent dehydratase, the repair of both epimers of NAD(P)HX.” ATP consumption belongs to the dehydratase step. PMID:21994945, “We report the molecular identification of the eukaryotic dehydratase that repairs these nucleotides and show that this enzyme (Carkd in mammals, YKL151C in yeast) catalyzes the dehydration of the S form of NADHX and NADPHX, at the expense of ATP, which is converted to ADP.” [Primary biochemical study](https://pubmed.ncbi.nlm.nih.gov/21994945/)

Human loss-of-function evidence independently connects NAXE to repair of the damaged cofactor pool. Cyclic NADHX accumulation is a marker of failed repair; the modeled NNRE substrates are the R and S hydrates. PMID:27616477, “NAXE levels were undetectable in fibroblasts from affected individuals of two families. In these fibroblasts we measured highly elevated concentrations of the toxic metabolite cyclic-NADHX, confirming a deficiency of the mitochondrial NAD(P)HX repair system.” [Patient fibroblast study](https://pubmed.ncbi.nlm.nih.gov/27616477/)

Europe PMC returned zero records on 26 December 2026 for `"AGAP003324" OR "Q7Q0G5" OR "AGAMI1_001839"`. A search for *Anopheles gambiae* in the title or abstract together with NNRE, NAXE, NADHX, NADPHX or NAD(P)H-hydrate epimerase also returned zero. No mosquito activity or localization experiment was identified.

## PAINT evidence and sequence comparison

PANTHER 19.0 places Q7Q0G5 at PTN001408856 in PTHR13232:SF10. Its path from the eukaryotic gain PTN000325829 has eleven steps and no duplication. The activity seeds span yeast and mammals. The experimentally characterized yeast ortholog P40165 is also in SF10. The human, mouse and rat seeds are in SF11. The reviewed family's uncertainty over substrate specificity in the YJEFN3 branch (SF12) does not extend to the mosquito on that basis. [Family review](../../../interpro/panther/PTHR13232/PTHR13232-review.yaml)

Human NAXE Asn120, Asp185 and Ser221 align to Anopheles Asn60, Asp124 and Ser160 at the three predicted potassium contacts. Human Asp123 and Lys193 align to Anopheles Asp63 and Lys132 in the two predicted substrate-binding segments. Coordinates are canonical UniProt positions (Q8NCW5 sequence version 2 and Q7Q0G5 version 4). The PTHR13232 release-19 alignment was mapped back to each full-length sequence. All five pairs resolve unambiguously in alignment columns 74, 147, 179, 77 and 155, respectively. These are predicted contacts and binding regions. Retention supports the activity inference without establishing the role of each residue experimentally.

The mitochondrial gain rests on one mouse seed. The PANTHER alignment gives 54% identity across 208 aligned residues to mouse Naxe, covering 91% of the mosquito sequence and 74% of the mouse sequence. A separate global alignment (BLOSUM62, gap open −10, extension −0.5) compared the complete mosquito sequence to both mammalian sequences. After the initiating methionine, Anopheles residues 2–4 (KYL) align to residues 52–54 in mouse Naxe and residues 58–60 in human NAXE. The mosquito model lacks the extension that contains the predicted human mitochondrial transit peptide at residues 1–47. Orthology supports the enzymatic comparison, while the missing extension makes the localization transfer uncertain.

Mammalian targeting depends on the isoform. PMID:24611804, “The Aibp gene encodes two different proteins, which we show to be targeted to the mitochondria (mAIBP) and the cytosol (cAIBP).” Rat tissue assays and liver fractionation identify both mitochondrial and cytosolic activity. PMID:24611804, “Quantification of the NAD(P)HX dehydratase and epimerase activities in rat tissues, performed after partial purification, indicated that both enzymes are widely distributed, with total activities of ≈3-10 nmol/min per g of tissue. Liver fractionation by differential centrifugation confirmed the presence of the dehydratase and the epimerase in the cytosol and in mitochondria.” Whether native NNRE enters Anopheles mitochondria and acts there remains open. [Mammalian localization study](https://pubmed.ncbi.nlm.nih.gov/24611804/)

## Electronic mappings

Both reaction mappings and the EC mapping point to the same activity. [GO rhea2go](https://current.geneontology.org/ontology/external2go/rhea2go) and [GO ec2go](https://current.geneontology.org/ontology/external2go/ec2go)

```text
EC:5.1.99.6 > GO:NAD(P)HX epimerase activity ; GO:0052856
RHEA:32215 > GO:NAD(P)HX epimerase activity ; GO:0052856
RHEA:32227 > GO:NAD(P)HX epimerase activity ; GO:0052856
```
