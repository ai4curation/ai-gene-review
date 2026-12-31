# Thiamine-phosphate synthase in Plasmodium falciparum

PfThiE is PF3D7_0614000 on chromosome 6 of the 3D7 reference genome (UniProtKB C6KSY2). The current record identifies a ThiE/TenI domain at residues 18–235 of the 538-residue protein. [3D7 UniProt record](ThiE-uniprot.txt)

## Parasite enzyme evidence

Wrenger et al. identified the synthase and tested PfThiE in a bacterial complementation assay. The abstract specifies the parasite species and mutant host. It gives no parasite isolate, bacterial strain designation or PfThiE construct boundaries. Its two kinetic measurements concern the precursor kinases. [PMID:16497163](https://pubmed.ncbi.nlm.nih.gov/16497163/)

> In contrast, bacteria, fungi, plants and, as reported here, Plasmodium falciparum, possess a vitamin B1 biosynthesis pathway. The plasmodial pathway identified consists of the three vitamin B1 biosynthetic enzymes 5-(2-hydroxy-ethyl)-4-methylthiazole (THZ) kinase (ThiM), 4-amino-5-hydroxymethyl-2-methylpyrimidine (HMP)/HMP-P kinase (ThiD) and thiamine phosphate synthase (ThiE). Recombinant PfThiM and PfThiD proteins were biochemically characterised, revealing K(m)app values of 68 microM for THZ and 12 microM for HMP. Furthermore, the ability of PfThiE for generating vitamin B1 was analysed by a complementation assay with thiE-negative E. coli mutants.

## Scope of the three PAINT transfers

The 3D7 accession matches PTN001074447 in PTHR20857:SF23. PTN000466113 has three IBD assertions inherited by this leaf. For synthase activity and cytosol, yeast Thi6 is the single seed. It joins PfThiE at the eukaryotic speciation node. For thiamine biosynthesis, yeast Thi6 and E. coli ThiE bracket the root. No loss is recorded on the parasite lineage. All three transfers can be retained. The family review scopes synthase activity to SF15 and SF23 and distinguishes the SF22 TenI proteins. [Tree and alignment](ThiE-phylo.yaml) · [Family review](../../../interpro/panther/PTHR20857/PTHR20857-review.yaml)

The extra kinase activity in the yeast fusion has independent experimental support in yeast. The parasite paper above assigns the thiazole kinase step to PfThiM. The yeast fusion's kinase activity therefore supplies no basis for adding that activity to PfThiE. [PMID:7982968](https://pubmed.ncbi.nlm.nih.gov/7982968/)

> A recently isolated thi6 mutant, thi6-3, bearing a replacement of Glu370 by Lys370, showed a decrease in only Th-kinase activity, proving that the THI6 gene of S. cerevisiae encodes a structural gene of the thiamin biosynthetic bifunctional enzyme.

Cytosol remains an inference for the parasite. The yeast donor's IDA is recorded in the propagation review. A Europe PMC search on 26 December 2026 for (“PfThiE” OR “PF3D7_0614000”) AND (localization OR cytosol OR apicoplast) returned five records. None identified a direct PfThiE localization assay in its title or abstract. The bacterial complementation assay above cannot establish which compartment houses PfThiE. [Propagation review](ThiE-ai-review.yaml)

## GeneDB provenance

Both GeneDB ISS rows dated 2007-10-01 have empty With/From fields. Hall et al. describe the annotation procedure for a set of 3D7 chromosomes that includes chromosome 6. The two correction requests identify the individual GO terms so the original donors can be restored. [GOA snapshot](ThiE-goa.tsv) · [PMID:12368867](https://pubmed.ncbi.nlm.nih.gov/12368867/)

> During annotation, we assign Gene Ontology terms to the predicted gene products, and observe clustering of some malaria-specific terms to specific chromosomes.
