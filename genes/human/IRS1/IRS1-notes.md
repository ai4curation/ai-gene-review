# IRS1 notes

## Research inputs

Falcon and Perplexity deep research were unavailable in this environment, so this review was curated from the cached
UniProt record, cached GOA rows, PTHR10614 metadata, Reactome records, the local PANTHER 19.0 tree extract and
primary papers already present under `publications/`. Transferred PTHR10614 IBA rows were checked against
`IRS1-phylo.yaml` before deciding PAINT-derived cellular-component calls.

## Curation summary

IRS1 is the canonical insulin-receptor substrate scaffold. The retained core centers on PTB-domain recruitment to the
phosphorylated insulin or IGF1 receptor and subsequent docking of SH2 effectors: the insulin receptor NPEY motif is
needed for IRS1 binding [source: PMID:7537849 "mutational analysis of the Asn-Pro-Glu-Tyr (NPEY) motif within the juxtamembrane domain of the IR showed the importance of the Asn, Pro, and Tyr residues to both SHC and IR substrate 1 (IRS-1) binding"], and insulin stimulation phosphorylates IRS1 and allows it to bind PI3K [source: PMID:1648180 "During insulin stimulation, the IRS-1 protein undergoes tyrosine phosphorylation and binds phosphatidylinositol 3-kinase"].

Unlike IRS2, direct human adipocyte evidence places an IRS1 pool at the plasma membrane and caveolae [source: PMID:15182363 "Part of insulin receptor substrate 1 (IRS1), the immediate downstream signal mediator, was colocalized with the insulin receptor in the plasma membrane and caveolae"]. UniProt curates an experimental human IRS1 cytoplasmic pool from
PMID:19639489; the Reactome cytosol location rows are therefore kept as non-core exact-cytosol calls by the CYTOPLASM
fallback, while direct receptor-proximal plasma-membrane and caveolar evidence better captures the core location of
IRS1 adaptor signaling.

Glucose-metabolic rows were kept narrow. PMID:16814735 supports IRS1 in human myoblast glucose metabolism [source: PMID:16814735 "IRS-1 and Akt2 were required for myoblast differentiation and glucose metabolism"], but the cached abstract does not
resolve glycogen biosynthesis, fatty-acid beta-oxidation or whole-organism glucose homeostasis as direct IRS1 processes.
Positive regulation of D-glucose import across the plasma membrane is retained as a non-core IRS1 output based on
PMID:7493946 [source: PMID:7493946 "The formation of a multiprotein signaling complex involving the insulin receptor, PTP1D, and IRS-1 enhances cellular glucose uptake"].
