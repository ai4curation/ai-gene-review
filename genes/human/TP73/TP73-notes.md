# TP73 notes

Automated deep research was unavailable during this pass, so this file records a
manual synthesis from the cached UniProt record, the seeded GOA rows, Reactome
events, the PTHR11447 PAINT cache, and the cached primary papers cited below.

## Core molecular role

TP73 is a p53-family sequence-specific DNA-binding transcription factor with
TAp73 and DeltaNp73 isoform classes. UniProt describes the major biological
contrast: "Isoforms containing the transactivation domain are pro-apoptotic,
isoforms lacking the domain are anti-apoptotic and block the function of p53 and
transactivating p73 isoforms." TP73 activates p53-family response elements in
target promoters: the WNT4 paper showed that the WNT4 promoter carries two
p63/p73 response elements [source: PMID:16343436 "Luciferase analysis showed that the WNT4 promoter harbors two p63/p73 response elements"], and the DRAGO paper
reported p73-dependent transcriptional control of a DNA-damage-responsive
p53-target gene [source: PMID:24652652 "We show that DRAGO expression is regulated both at transcriptional-through p53 (and p73) and methylation-dependent control-and post-transcriptional levels by miRNAs"].

TP73 is a tetrameric transcription factor. The oligomerization-domain paper
found that the p63 and p73 oligomerization domains "independently fold into
stable homotetramers" [PMID:10373484], and the p73 DNA-binding-domain structure
paper established that the "quaternary structure of the p73 DNA-binding domain"
is required as a scaffold for transactivation [PMID:22474346].

## DNA-damage apoptosis

The seeded TP73 DNA-damage and p53-class apoptosis terms are well supported.
Yuan et al. showed that ABL1/c-Abl binds and phosphorylates p73 after ionizing
radiation and that this regulation is needed for ionizing-radiation-induced
apoptosis [source: PMID:10391251 "p73 participates in the apoptotic response to DNA damage"]. Gong et al. put p73 downstream of a mismatch-repair-dependent
cisplatin response rather than in the repair reaction itself
[source: PMID:10391249 "c-Abl and p73 are components of a mismatch-repair-dependent apoptosis pathway which contributes to cisplatin-induced cytotoxicity"]. PLK1 and PLK3 are direct kinase regulators:
PLK1 associates with p73, phosphorylates Thr-27 and inhibits pro-apoptotic
activity [source: PMID:18174154 "Plk1 (polo-like kinase 1) associates with p73, phosphorylates p73 at Thr-27, and thereby inhibits its pro-apoptotic activity"],
and PLK3 likewise interacts with and phosphorylates p73 to block pro-apoptotic
activity "Plk3 inhibits pro-apoptotic activity of p73 through physical interaction and phosphorylation" (PMID:19490146).

## Ciliated-cell differentiation

TP73 also has a direct developmental transcriptional role in multiciliated-cell
differentiation. The 2021 human genetics study found homozygous loss-of-function
TP73 variants in affected individuals and assayed their respiratory epithelial
cells, concluding that TP73 loss causes a mucociliary clearance disorder through
defective multiciliated-cell differentiation [source: PMID:34077761 "Our data demonstrate that autosomal-recessive deleterious variants in the TP53 family member TP73 cause a mucociliary clearance disorder due to a defect in MCC differentiation"].

## Interactions and locations

TP73 is primarily nuclear for its core transcriptional functions. UniProt
curates "Nucleus" and also notes "Cytoplasm"; the Reactome cytosol rows capture
a regulated shuttling and degradation pool, including ITCH-mediated
polyubiquitination of TP73 [source: Reactome:R-HSA-8956684 "The E3 ubiquitin-protein ligase ITCH polyubiquitinates TP73 (p73), targeting it for degradation"] and a
translocation event [source: Reactome:R-HSA-8957241 "TP73 (p73) possesses both a nuclear localization signal (NLS) and a nuclear export signal (NES) and can shuttle between the nucleus and the cytosol"].

The GOA file contains many IntAct or AP-MS rows for bare `GO:0005515` protein
binding. They include mechanistic regulators such as MDM2/MDMX, CABLES1, ITCH,
YAP1, Aurora-A, RUNX2, NEDD4 and WWOX, but the bare term is still
uninformative. WWOX rows and the YAP1 WW-tandem row with mapped PPxY/WW-domain
support are refined to `GO:0050699`; rows that only expose a broad physical
association are removed row by row while retaining their row-specific
`supporting_entities`.

## PANTHER

`just paint-losses human TP73` reported no IRD or IKR loss on TP73's lineage.
The PTHR11447 PAINT rows for chromatin, nucleus, Pol II cis-regulatory
sequence-specific DNA binding, Pol II-specific DNA-binding transcription factor
activity, promoter-specific chromatin binding, positive regulation of
transcription by RNA polymerase II, regulation of apoptotic process, and
p53-class intrinsic apoptotic signaling therefore do not conflict with a current
PAINT loss.
