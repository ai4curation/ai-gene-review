# CYFIP1 evidence notes

CYFIP1 was reviewed as the human SF4 member of PTHR12195, balancing two separable conserved roles: RAC1-coupled WAVE regulatory complex control of Arp2/3-dependent actin remodeling, and CYFIP1-eIF4E-FMRP translational repression.

Falcon deep research with the configured Perplexity fallback was attempted for CYFIP1 on 2026-12-12, but both providers were unavailable in the local environment. The review instead used the fetched UniProt/GOA records, cached GOA PMIDs, cached Reactome entries, the pre-existing CYFIP2 review and fresh PANTHER/PAINT extracts for PTHR12195.

## WAVE regulatory complex

The WRC role is directly supported by the human Sra1/CYFIP1 structure and reconstitution work. PMID:21107423 places Sra1/Cyfip1 in the pentameric WRC with Nap1/Hem-2, Abi and HSPC300, describes WRC stimulation by Rac GTPase, reports a 2.3 A structure, and uses Sra1-containing WRC to connect Rac binding to Arp2/3 activation at the plasma membrane. PMID:19363480 independently reconstituted recombinant human WRC and showed that Rac1-GMPPNP activates WRC toward Arp2/3 in a nucleotide-dependent fashion without dissociating the complex. Reactome R-HSA-2029465 likewise records CYFIP1/CYFIP2 as WRC subunits that directly bind RAC1:GTP, supporting the cytosolic WRC rows without assigning WAVE or ARP2/3 enzymatic activity to CYFIP1.

Generic `GO:0005515 protein binding` rows to NCKAP1 were removed when the paper only supports WRC membership, because `GO:0031209 SCAR complex` and `GO:0031267 small GTPase binding` are the informative claims. The two Arabidopsis 2004 papers and the 2014 C. elegans axon-branching paper are abstract-only in the local cache and do not expose the exact human CYFIP1/NCKAP1 target table rows, so those bare IPI assertions were left UNDECIDED rather than turned into wrong-gene accusations.

## FMRP/eIF4E translational repression

CYFIP1 differs from CYFIP2 in this family review. PMID:18805096 reports that CYFIP1/Sra1 directly binds eIF4E through a 4E-BP-like domain, forms a brain CYFIP1-eIF4E-FMRP complex, increases FMRP affinity for eIF4E, represses FMRP target-mRNA translation, and dissociates from eIF4E at synapses after BDNF or DHPG stimulation. That directly supports the CYFIP1 `translation repressor activity`, `negative regulation of translation`, `translation repressor complex` and eIF4E-binding refinement. In the PANTHER tree the GO:0006417 root IBD is seeded only by mouse Cyfip1 and is stopped by an IRD on the CYFIP2-containing Euteleostomi sibling, so the family review asks PAINT to move that IBD to the CYFIP1/SF4 Euteleostomi node instead of leaving it at the eukaryotic root.

## Localization and contextual neuronal rows

The UniProt subcellular-location synthesis transfers ruffle, lamellipodial, perinuclear and synaptosomal pools from mouse Cyfip1. Because the review also accepts Reactome cytosol rows, both broad eukaryotic cytoplasm rows are marked `TOO_GENERAL` under the cytoplasm policy. The CRMP2 source supports a contextual Sra-1/WAVE1 role in axon outgrowth through a transport pathway, not a new autonomous CYFIP1 motor or microtubule activity. The fragile-X expression-profiling paper supports a molecular link between CYFIP1 and FMR1 in autism-associated lymphoblastoid cells, but not a direct cognition process assay; that row is left `UNDECIDED` pending full-text support.

## High-throughput localization and degranulation rows

CYFIP1's curated functions are intracellular WRC and translational-repression functions. B-cell and prostatic-fluid exosome proteomics and Reactome neutrophil degranulation events therefore do not establish a lumenal extracellular or granule role for CYFIP1, so those rows are marked as over-annotations. The focal-adhesion HDA source cache does not expose the exact CYFIP1 peptide/table row, so the focal-adhesion row remains undecided rather than being rejected.
