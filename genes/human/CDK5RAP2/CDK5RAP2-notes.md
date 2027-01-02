# CDK5RAP2

CDK5RAP2 is a pericentriolar matrix protein that recruits γ-tubulin ring complexes to centrosomes. It helps organize interphase microtubules and mitotic spindle poles. A separate EB1 interaction targets CDK5RAP2 to growing microtubule ends.

Primary evidence [PMID:17959831](https://pubmed.ncbi.nlm.nih.gov/17959831/): “The binding of CDK5RAP2 is required for gammaTuRC attachment to the centrosome but not for gammaTuRC assembly.”

## Experimental evidence and annotation decisions

Disrupting the CDK5RAP2 interaction with γ-tubulin complexes impairs centrosomal anchoring. This experiment distinguishes failure to attach a preassembled complex from failure to synthesize it. [PMID:17959831](https://pubmed.ncbi.nlm.nih.gov/17959831/)

The microtubule-organizing-center assays distinguish CDK5RAP2 from its partner Cep169 and support a functional consequence of losing centrosomal γ-tubulin. [PMID:26485573](https://pubmed.ncbi.nlm.nih.gov/26485573/)

## ClinGen reassessment of primary microcephaly

In families with recessive primary microcephaly, Bond and colleagues identified CDK5RAP2 and CENPJ variants in different forms of the disorder [PMID:15793586](https://pubmed.ncbi.nlm.nih.gov/15793586/) (abstract). The patient in the cerebral organoid study carried compound heterozygous truncating CDK5RAP2 variants. Premature neuronal differentiation offers one explanation for reduced progenitor expansion [PMID:23995685](https://pubmed.ncbi.nlm.nih.gov/23995685/) (Results, Figures 6–7). This finding supports the neurogenesis annotations without assigning a dedicated neuronal fate activity to the protein.

### What the ring experiments measure

Attachment, assembly and activation can be separated experimentally. Disrupting centrosomal attachment leaves assembled rings available [PMID:17959831](https://pubmed.ncbi.nlm.nih.gov/17959831/). The isolated γ-TuNA segment increases nucleation by purified rings, whereas a binding-defective mutant fails to do so [PMID:21135143](https://pubmed.ncbi.nlm.nih.gov/21135143/) (purified γ-TuRC assay). Structural analysis places CM1 dimers at multiple external sites involving GCP2 and MZT2 [PMID:39321809](https://pubmed.ncbi.nlm.nih.gov/39321809/) (abstract). These experiments identify the assembled target of GO:0140496. They do not resolve binding to isolated γ-tubulin. The GO:0000931 record uses colocalizes_with, consistent with the centrosomal SMYLE assembly [PMID:29162697](https://pubmed.ncbi.nlm.nih.gov/29162697/) (abstract).

### Distinct sites and cell-cycle effects

The CM2-like region mediates targeting through pericentrin and AKAP450. Calmodulin binding is dispensable for targeting [PMID:20466722](https://pubmed.ncbi.nlm.nih.gov/20466722/) (abstract). An earlier centrosome cohesion study saw no apparent CEP68 interaction [PMID:18042621](https://pubmed.ncbi.nlm.nih.gov/18042621/). Later co-immunoprecipitation recovered CEP68 with CEP215 and PCNT [PMID:25503564](https://pubmed.ncbi.nlm.nih.gov/25503564/) (Figures 1D and 2B). This establishes association within an assembly while leaving direct contact unresolved. Recruitment via centriole satellites [PMID:26297806](https://pubmed.ncbi.nlm.nih.gov/26297806/) and restraint of premature disengagement concern different stages of duplication.

The PTHR46930 tree places human PTN002490881 below PTN005326468 without an intervening duplication for all 11 IBA rows. Human experiments support EB1-dependent tip tracking and bundling. The authors report variation of the binding motif in rodents [PMID:19553473](https://pubmed.ncbi.nlm.nih.gov/19553473/) (abstract), so conservation of microtubule organization does not require identical tip recruitment in every species. LRRK1-dependent phosphorylation provides a separate link to spindle orientation [PMID:26192437](https://pubmed.ncbi.nlm.nih.gov/26192437/).

### Limits of the interaction evidence

The grouped P51654, Q8N158 and Q9Y625 record [PMID:29162697](https://pubmed.ncbi.nlm.nih.gov/29162697/) needs partner-level evidence beyond the cached abstract. The reviewed Q96SN8 Subunit section supports LGALS3BP and the SMYLE assembly in the other two contexts. It also records CDC20 [PMID:19282672](https://pubmed.ncbi.nlm.nih.gov/19282672/). Association in a complex can be indirect. For Cep169 see Figure 1C [PMID:26485573](https://pubmed.ncbi.nlm.nih.gov/26485573/) and for CCDC66 see Figure 2E [PMID:35849559](https://pubmed.ncbi.nlm.nih.gov/35849559/).

For the neural centrosome study [PMID:35709258](https://pubmed.ncbi.nlm.nih.gov/35709258/), the cached abstract lacks the partner list. The [IntAct query for Q96SN8](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:Q96SN8?format=tab27&firstResult=0&maxResults=2000) returned 315 rows. Matching both publication and partner in either orientation identified anti-bait co-immunoprecipitation of RELA (Q04206, EBI-46449866) and CEP68 (Q76N32, EBI-46444397). Both records are positive. The latter is a multi-partner recovery. Neither demonstrates a binary binding mechanism. The Reactome cytosol records identify reaction compartments, with independent immunofluorescence support for a cytosolic pool.

This reassessment used manual source review. No provider-generated report was available in the gene directory.

### Follow-up on the microtubule assay and partner identifiers

In the reconstitution experiments of [PMID:38424271](https://pubmed.ncbi.nlm.nih.gov/38424271/) (Figure 8d–e), CDK5RAP2 required EB3 for detectable recruitment and associated with shafts as well as ends. The core binding assignment is conditional on an end-binding partner. Direct binding to EB1 and recruitment by EB3 are separate observations.

The [PANTHER 19.0 placement](CDK5RAP2-phylo.yaml) supports descent without intervening duplication. The precise origin of EB-dependent bundling and tracking remains uncertain. Variation of a short binding motif alone does not demonstrate loss of those activities or justify moving the Bilateria node without ortholog assays.

UniProt identifies [P23258](https://www.uniprot.org/uniprotkb/P23258/entry) as TUBG1. Conversely, [P51654](https://www.uniprot.org/uniprotkb/P51654/entry), [Q8N158](https://www.uniprot.org/uniprotkb/Q8N158/entry) and [Q9Y625](https://www.uniprot.org/uniprotkb/Q9Y625/entry) are glypicans. The potential GPC/GCP transposition concerns the With/From values in the grouped IPI row. The abstract of [PMID:29162697](https://pubmed.ncbi.nlm.nih.gov/29162697/) does not settle the mapping. The three checks request inspection of the original identifiers without assigning replacement accessions.
