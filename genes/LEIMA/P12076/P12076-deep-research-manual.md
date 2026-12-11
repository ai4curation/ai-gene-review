# Manual literature and family synthesis for L. major HSP70.1

Automated Perplexity deep research was unavailable for `LEIMA P12076`, so this file records the manual literature and PAINT synthesis used for the review.

## Identity and primary literature

UniProtKB:P12076 is the Swiss-Prot representative for *Leishmania major* HSP70.1. UniProt links the reviewed entry to TriTrypDB `LmjF.30.2460`, records the product as "Heat shock 70-related protein 1, mitochondrial", places it in PANTHER family `PTHR19375`, carries the broad Hsp70 InterPro signatures `IPR043129`, `IPR012725`, `IPR018181`, `IPR029048`, `IPR029047`, and `IPR013126`, and records a 1..20 mitochondrial transit peptide.

PMID:8314893 sequenced the cognate *L. major* gene and raised specific antibodies against its encoded product. The cached abstract states that the predicted ORF shares Hsp70-family features, including conserved residues implicated in ATP binding and an N-terminal sequence characteristic of a mitochondrial targeting signal, and that antibodies recognize a constitutive 65 kDa molecule that localizes to the mitochondrion in all parasite life-cycle stages.

PMID:27371955 re-analyzed the trypanosomatid HSP70 family. Its phylogeny placed the five *L. major* chromosome 30 genes `LmjF.30.2460-90` and `LmjF.30.2550` in a strongly supported cluster with human mitochondrial HSPA9 and proposed the names `LmjF_HSPA9A-E`. P12076/`LmjF.30.2460` lacks the C-terminal acidic poly-glutamine stretch diagnostic for the other chromosome-30 HSPA9 proteins, but the authors still defined it as the first representative of the mitochondrial HSPA9 subfamily by phylogeny rather than as a cytosolic HSPA1/HSPA2/HSPA3 member or an ER HSPA5/BiP member.

## PTHR19375 and missing IBA

P12076 belongs to the Hsp70/DnaK PANTHER family `PTHR19375`. The cached PTHR19375 PAINT slice includes ancestral positive IBD rows at `PTN000452648` for `GO:0016887` ATP hydrolysis activity, `GO:0031072` heat shock protein binding, and `GO:0044183` protein folding chaperone, and positive IBD rows at the mitochondrial Hsp70 branch `PTN000452554` for `GO:0005739` mitochondrion and `GO:0016226` iron-sulfur cluster assembly.

The seeded P12076 GOA snapshot contains only InterPro2GO and UniProtKB-SubCell IEA rows, with no GO-Central IBA rows from PTHR19375. Unlike zero-IBA *L. donovani*, LEIMA does receive IBA rows for other genes; P12076's absence of GO-Central IBA is therefore best treated as a candidate accession-scope PAINT/GOA query rather than a taxon-level export gap or a disagreement with the cached PTHR19375 node placements.

The review adds `GO:0140662` as an ATP-dependent refinement of the missing PAINT-supported protein folding chaperone row because the PTHR19375 family-root placement is sound for a canonical mitochondrial Hsp70, ATP hydrolysis is already supported, and the chaperone function is not already covered by the InterPro2GO seed rows. It does not add `GO:0016226` or `GO:0031072`: those PAINT assertions are useful leads, but the P12076-specific literature retrieved here does not directly assay a J-protein/Hsp40 interaction or iron-sulfur-cluster assembly for the chromosome-30 HSPA9 representatives.

The review adds `GO:0005759` mitochondrial matrix as an IC row. The N-terminal transit peptide, HSPA9/Ssc1 phylogenetic placement, and soluble Hsp70 chaperone architecture point to a mitochondrial matrix protein under the root-organelle policy's sub-compartment inference standard, even though the retrieved *L. major* primary assay resolves only the root mitochondrion term.

## Existing annotations

- `GO:0005524` ATP binding: accept. P12076 carries the Hsp70 ATPase/NBD InterPro signatures, and PMID:8314893 reports conserved residues implicated in ATP binding in the predicted ORF.
- `GO:0005739` mitochondrion: accept. UniProt records mitochondrial location and a transit peptide, PMID:8314893 localized the cognate product to mitochondria, and PMID:27371955 assigned `LmjF.30.2460` to the mitochondrial HSPA9 cluster.
- `GO:0006457` protein folding: accept. The term is broad but appropriate for a canonical Hsp70 chaperone; the precise molecular activity is captured by the added `GO:0140662` row.
- `GO:0016887` ATP hydrolysis activity: accept. PTHR19375 places ATP hydrolysis at the ancestral Hsp70-family node, and P12076 is a full-length Hsp70 member with the ATPase domain.
