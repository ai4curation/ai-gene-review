# TP63 notes

Automated deep research was unavailable during this pass, so this file records a
manual synthesis from the cached UniProt record, the seeded GOA rows, Reactome
events, the PTHR11447 PAINT cache, and the cached primary papers cited below.

## Core molecular role

TP63 is a p53-family, zinc-coordinating, sequence-specific DNA-binding
transcription factor. UniProt summarizes the shared role succinctly: TP63
"Acts as a sequence specific DNA binding transcriptional activator or
repressor" and notes that isoform structure changes transactivation and
autoinhibition. Early cloning showed that TP63 encodes multiple TA and DeltaN
products with different abilities to transactivate p53 reporters, induce cell
death, or act dominant-negatively [source: PMID:9774969 "the p63 gene encodes multiple isotypes with remarkably divergent abilities to transactivate p53 reporter genes and induce apoptosis"]. Ghioni et al. further separated activation and
repression domains and showed that the SAM-containing C terminus can repress a
heterologous promoter [source: PMID:12446784 "Fusion of SAM to the GAL4 DNA-binding domain repressed a heterologous promoter"].

Direct gene-regulatory examples in the seeded annotations include WNT4
[source: PMID:16343436 "Luciferase analysis showed that the WNT4 promoter harbors two p63/p73 response elements"], JAG1/JAG2 and Notch pathway activation
[source: PMID:11641404 "we identified a p63-binding site in the second intron of the JAG1 gene, which can directly interact with the p63 protein in vivo, as assessed by a chromatin immunoprecipitation assay"], VDR in human mesenchymal stem cells
[source: PMID:22521434 "p63 gene knockdown by siRNA eliminated the effects of HGF on VDR gene expression"], and DSG1 after UVB exposure [source: PMID:24594668 "reduced binding of the p63 transcription factor to previously unreported enhancer regulatory regions of the Dsg1 gene"].

TP63 also binds DNA as a homotetramer. UniProt states "Binds DNA as a
homotetramer"; the first oligomerization study found that p63 and p73
oligomerization domains "independently fold into stable homotetramers"
[PMID:10373484], and later structural work resolved p63 DNA-binding-domain
dimers on p53-family response elements [source: PMID:21464285 "In both structures, each half-site binds a p63DBD dimer"].

## Biology represented in process rows

TP63's best-supported organismal role is transcriptional control of epithelial
development, morphogenesis and stratification. The prostate-development paper is
abstract-only in the cache but connects human basal-cell expression to a mouse
loss-of-function phenotype [source: PMID:11106548 "p63 is required for prostate development and support the hypothesis that basal cells represent and/or include prostate stem cells"]. The seeded epidermal rows are inherited from mouse and
fit the UniProt synthesis: "The ratio of DeltaN-type and TA*-type isoforms may
govern the maintenance of epithelial stem cell compartments and regulate the
initiation of epithelial stratification from the undifferentiated embryonal
ectoderm."

The apoptosis and DNA-damage rows are also real but isoform- and
cell-type-specific. The original cloning paper showed that TP63 isoforms differ
in death-inducing activity [source: PMID:9774969 "multiple products with transactivating, death-inducing, and dominant-negative activities"], and Reactome
models TP63 with TP73 in promoter-binding events for canonical p53-family
pro-apoptotic target genes such as BAX, BBC3/PUMA, TP53I3/PIG3, FAS, PERP and
GSDME.

TP63 is strongly nuclear. The p63-specific SC1 antiserum detected p63alpha and
DeltaNp63alpha isoforms in cell lines and tissues [source: PMID:10657951 "both p63alpha and the N-terminal truncated form of p63alpha (DeltaNp63alpha) were found in a range of cell lines"], and UniProt curates "Nucleus" with primary support from
PMID:12446779 and PMID:10657951. The Reactome nucleoplasm rows represent
DNA-bound promoter events and protein interactions in nuclear transcriptional
complexes; the cached summaries do not carry explicit event compartments, so
their review reasons carry the compartment inference instead of inventing a
Reactome compartment quote.

## Interaction rows

The GOA file contains many IntAct or AP-MS rows for bare `GO:0005515` protein
binding. These are mostly low-context physical interactions or proteome-scale
screens and should be removed under the generic-protein-binding policy. More
informative existing terms cover a few recurrent interaction classes:
homotetramerization/identical binding, p53 binding, MDM2/MDM4-family binding,
and WW-domain binding.

The STXBP4 IPI row's cached PMID:19451233 record is abstract-only, but the PMC
full text maps the interface in Figure 2B: "The WW domain of Stxbp4 and the
PPPPY motif of ΔNp63 are required for Stxbp4 interaction with p63."

## PANTHER

`just paint-losses human TP63` reported no IRD or IKR loss on TP63's lineage.
The PTHR11447 PAINT rows for chromatin, nucleus, Pol II cis-regulatory
sequence-specific DNA binding, Pol II-specific DNA-binding transcription factor
activity, promoter-specific chromatin binding, positive regulation of
transcription by RNA polymerase II, regulation of apoptotic process, and
p53-class intrinsic apoptotic signaling therefore do not conflict with a current
PAINT loss.
