# IRS4 notes

## Research inputs

Falcon and Perplexity deep research were unavailable in this environment, so this review was curated from the cached
UniProt record, cached GOA rows, PTHR10614 metadata, Reactome records and primary papers already present under
`publications/`. The PAINT SQLite release was not locally available, so transferred PTHR10614 cellular-component rows
were judged from the row evidence and were not given an explicit tree-loss interpretation.

## Curation summary

IRS4 is the smaller, membrane-associated IRS paralog. Human HEK293 evidence localizes a large IRS4 pool to the
cytoplasmic side of the plasma membrane [PMID:9553137, "a large portion of the IRS-4 was located at the cytoplasmic
surface of the plasma membrane"], and insulin stimulation makes IRS4 the predominant phosphotyrosine protein in those
cells [PMID:9553137, "IRS-4 was the predominant insulin-elicited phosphotyrosine protein in these cells."]. The direct
insulin-receptor-binding row is still unresolved because the cached evidence supports insulin responsiveness but not a
direct IRS4-INSR binding assay.

The IRS4 PI3K/AKT entry intentionally differs from IRS1 and IRS2. UniProt curates IRS4 as promoting AKT1 and BAD
phosphorylation during insulin stimulation "without activation of RPS6KB1 or the inhibition of apoptosis"; the core
summary now records that narrower branch instead of presenting IRS4 as a fully interchangeable IRS1/IRS2 adaptor.

The only cytosol row is the PANTHER IBA projection. Direct human data instead place a large IRS4 pool on the
cytoplasmic face of the plasma membrane, so cytosol was left `UNDECIDED` pending an explicit PTHR10614 PAINT tree
review.
