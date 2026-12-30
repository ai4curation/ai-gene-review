# MRPS30 annotation decisions

## Why the subunit assignment matters

The intact human structure resolves the naming discrepancy. “Additionally, mS30 is shown to be present as a single copy in the mt-LSU and renamed to mL65 and two further homologs of bS18 to that observed in the mt-LSU are identified (Fig. S6).” Human Q9NP92 maps to chain s in this particle and in the isolated 39S particle 3J7Y. [PMID:25838379, Figure S6 discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4501431/) · [Chain mappings](MRPS30-bioinformatics/chains.tsv)

Reactome places Q9NP92 (R-HSA-5368258) in its 33-component 28S subunit and omits it from its 54-component 39S subunit. Eleven inner-membrane events inherit that assignment. InterPro entries IPR010793 and IPR039982 also retain 28S wording. Their GO mappings and entry descriptions are recorded separately. [Reactome subunits](MRPS30-bioinformatics/subunits.tsv) · [Event paths](MRPS30-bioinformatics/participants.tsv) · [InterPro records](MRPS30-bioinformatics/records.tsv) · [GO mappings](MRPS30-bioinformatics/mappings.tsv)

## What the two RNA assays show

The mitochondrial structures show a 16S rRNA interface. Human 3J7Y and 7QI4 have 83 and 85 distinct mL65 residue–16S nucleotide pairs within 4 Å. Gln277 approaches C2334 in both. In 7QI4 the nearest modeled mRNA atom is 104.25 Å away. [Measured contacts](MRPS30-bioinformatics/structure.txt) · [Chain and publication mappings](MRPS30-bioinformatics/chains.tsv)

Castello et al. described the assay population explicitly. “Employing two complementary protocols for covalent UV crosslinking of RBPs to RNA, we describe a systematic, unbiased, and comprehensive approach, termed \"interactome capture,\" to define the mRNA interactome of proliferating human HeLa cells.” Their primary Table S1 identifies MRPS30 after crosslinking and records no identification in the control. The transcript, compartment and binding site remain open. [PMID:22658674](https://pubmed.ncbi.nlm.nih.gov/22658674/) · [Primary Table S1 extract](MRPS30-bioinformatics/capture.tsv)

## Evidence for the apoptosis annotation

Sun et al. identified the origin of their construct and their test system. “A 52 kDa protein (p52) was purified from chicken embryos and its corresponding cDNA was cloned.” “Expression of p52 in mouse C3H10T1/2 fibroblasts caused apoptotic cell death, upregulation of transcription factor c-Jun and activation of c-Jun N-terminal kinase 1 (JNK1).” The experiment establishes a phenotype for the expressed avian protein in murine cells. [PMID:9524256](https://pubmed.ncbi.nlm.nih.gov/9524256/)

Carim et al. cloned the human homolog. Their discussion ends with “Further experiments should be undertaken to elucidate the putative apoptotic role of PDCD9 in humans.” The TAS row therefore overstates the human evidence in its cited paper. [PMID:10640817, printed page 88](https://diposit.ub.edu/server/api/core/bitstreams/1fb4343b-610e-46a3-83d3-82a0e3ac1e4e/content#page=28)
