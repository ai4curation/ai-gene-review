# IRS4 notes

## Research inputs

Falcon and Perplexity deep research were unavailable in this environment, so this review was curated from the cached
UniProt record, cached GOA rows, PTHR10614 metadata, Reactome records, the local PANTHER 19.0 tree extract and
primary papers already present under `publications/`. Transferred PTHR10614 IBA rows were checked against
`IRS4-phylo.yaml` before deciding PAINT-derived cellular-component calls.

## Curation summary

IRS4 is the smaller, membrane-associated IRS paralog. Human HEK293 evidence localizes a large IRS4 pool to the
cytoplasmic side of the plasma membrane [source: PMID:9553137 "a large portion of the IRS-4 was located at the cytoplasmic surface of the plasma membrane"], and insulin stimulation makes IRS4 the predominant phosphotyrosine protein in those
cells [source: PMID:9553137 "IRS-4 was the predominant insulin-elicited phosphotyrosine protein in these cells."]. The direct
insulin-receptor-binding row is still unresolved because the cached evidence supports insulin responsiveness but not a
direct IRS4-INSR binding assay.

The IRS4 PI3K/AKT entry intentionally differs from IRS1 and IRS2. UniProt curates IRS4 as promoting AKT1 and BAD
phosphorylation during insulin stimulation "without activation of RPS6KB1 or the inhibition of apoptosis"; the core
summary now records that narrower branch instead of presenting IRS4 as a fully interchangeable IRS1/IRS2 adaptor.

The only cytosol row is the PANTHER IBA projection. The PANTHER 19.0 extract roots that call at the family root from
distant IRS2 and FlyBase evidence, while direct human IRS4 data place a large IRS4 pool on the cytoplasmic face of the
plasma membrane, so the review marks exact cytosol as over-propagated for IRS4.
