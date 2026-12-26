# Aedes aegypti NNRE (AAEL002874, Q17GW6)

## Reaction and physiological process

NNRE interconverts the R and S hydrates of NADH and NADPH. The S-specific dehydratase can then restore the original reduced nucleotide. The biochemical evidence comes from eukaryotic orthologs. PMID:21994945, “We also show that eukaryotic proteins homologous to the N-terminal domain of YjeF (apolipoprotein A-1-binding protein (AIBP) in mammals, YNL200C in yeast) catalyze the epimerization of the S and R forms of NAD(P)HX, thereby allowing, in conjunction with the energy-dependent dehydratase, the repair of both epimers of NAD(P)HX.” The ATP cost belongs to the second enzyme. PMID:21994945, “We report the molecular identification of the eukaryotic dehydratase that repairs these nucleotides and show that this enzyme (Carkd in mammals, YKL151C in yeast) catalyzes the dehydration of the S form of NADHX and NADPHX, at the expense of ATP, which is converted to ADP.” [Primary biochemical study](https://pubmed.ncbi.nlm.nih.gov/21994945/)

On 26 December 2026 Europe PMC returned zero hits for `"AAEL002874" OR "Q17GW6"`. A separate search combining *Aedes aegypti* or yellow fever mosquito in the title or abstract with NAXE, NNRE, NADHX, NADPHX or NAD(P)H-hydrate epimerase also returned zero. The reviewed UniProtKB record assigns both reactions by family evidence. The process proposed here is the contribution of the epimerase to cofactor repair. An exact-term QuickGO check on 26 December 2026 found GO:0110051 on human Q8NCW5 (IEA) and mouse Q8K4Z3 (ISO and IEA). This documents how GO uses the process term on epimerases. The biological evidence for the Aedes inference is the coupled reaction in PMID:21994945. [QuickGO comparator query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q8NCW5%2CQ8K4Z3&goId=GO%3A0110051&goUsage=exact)

## Sequence and targeting

The current mosquito protein (Q17GW6 sequence version 2, 232 residues) and the 229-residue Anopheles protein Q7Q0G5 share 184 identities across 229 paired residues. Human Q8NCW5 (sequence version 2, 288 residues) and Q17GW6 share 131 identities across 228 paired residues. These counts use global BLOSUM62 alignments to Q17GW6, with gap-open −10 and gap-extension −0.5. The two alignments were joined on the Aedes sequence to compare the three proteins. In the alignment, human Q8NCW5 Asn120, Asp123, Asp185, Lys193 and Ser221 correspond to Aedes Q17GW6 Asn63, Asp66, Asp127, Lys135 and Ser163. The three predicted potassium contacts and both positions in the substrate-binding regions retain the human residue. The homologous sites are features inferred by similarity. No Aedes mutagenesis or ion-dependence assay was found.

After the initiating methionine, Aedes residues 2–4 (KYL) align to human NAXE residues 58–60. The current Q17GW6 model lacks the extension containing the predicted human mitochondrial transit peptide (residues 1–47). UniProt flags the submitted EAT45889.1 prediction as erroneous and marks its EMBL cross-reference ALT_SEQ. The 311-residue EAT45889.1 translation contains the entire 232-residue Q17GW6 sequence at positions 80–311, preceded by 79 residues. This exact suffix match places the disagreement at the translation start. It leaves open whether Aedes expresses a longer product and whether it enters mitochondria. [Submitted translation](https://www.ncbi.nlm.nih.gov/protein/EAT45889.1)

Mammalian targeting is isoform dependent. PMID:24611804, “The Aibp gene encodes two different proteins, which we show to be targeted to the mitochondria (mAIBP) and the cytosol (cAIBP).” The fractionation results identify both pools in mammals. PMID:24611804, “Quantification of the NAD(P)HX dehydratase and epimerase activities in rat tissues, performed after partial purification, indicated that both enzymes are widely distributed, with total activities of ≈3-10 nmol/min per g of tissue. Liver fractionation by differential centrifugation confirmed the presence of the dehydratase and the epimerase in the cytosol and in mitochondria.” The available data leave mitochondrial import of the mosquito protein unresolved. [Mammalian localization study](https://pubmed.ncbi.nlm.nih.gov/24611804/)

## PAINT coverage and mapping sources

PANTHER release 19.0 has no Q17GW6 leaf. The graft node PTN001408856 is the Anopheles gambiae leaf AGAP003324 (Q7Q0G5, AN177, SF10), below the eukaryotic gain at PTN000325829. The family review questions broad propagation of catalytic activity across the YJEFN3 duplication (SF12) and mitochondrial targeting outside the mammalian seed subfamily (SF11). The mosquito SF10 catalytic assignment has separate substrate and sequence support. For its location the graft ultimately rests on the mouse Naxe seed. [PTHR13232 family review](../../../interpro/panther/PTHR13232/PTHR13232-review.yaml)

**Candidate PAINT request.** When Aedes enters the reference set, verify the placement of Q17GW6 in SF10 and consider propagating GO:0052856 from the existing eukaryotic gain. Evaluate mitochondrial targeting separately. The project diagnostic found zero Aedes IBA annotations and identified Anopheles as the nearest represented mosquito. [VectorBase coverage diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

The TreeGrafter 19.0 release gives this exact mapping in PAINT_Annotations/PAINT_Annotatations_TOTAL.txt. [Release archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

```text
PTHR13232:AN177	PTHR13232:SF10  GO:0005739;GO:0052856;  	PTN001408856
```

The EC and Rhea source mappings resolve both substrate pairs to the epimerase term. [GO ec2go](https://current.geneontology.org/ontology/external2go/ec2go) and [GO rhea2go](https://current.geneontology.org/ontology/external2go/rhea2go)

```text
EC:5.1.99.6 > GO:NAD(P)HX epimerase activity ; GO:0052856
RHEA:32215 > GO:NAD(P)HX epimerase activity ; GO:0052856
RHEA:32227 > GO:NAD(P)HX epimerase activity ; GO:0052856
```
