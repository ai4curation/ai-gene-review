# CPD curation notes

## 2026-12-09

- CPD is a type-I secretory-pathway and cell-surface M14 carboxypeptidase. PMID:29131831 expressed the human enzyme and E350Q/E762Q mutants, showing that domains I and II cleave C-terminal Lys/Arg while the double mutant is inactive.
- The current PAINT root metallocarboxypeptidase, peptide-metabolism and protein-processing IBD rows descend to CPD without an intervening loss. CPD itself is an experimental seed for `GO:0004181`.
- The old PINC `GO:0004185` serine-type carboxypeptidase TAS row conflicts with CPD's zinc-dependent M14 chemistry and the UniProt EC 3.4.17.22 assignment, so it is removed as a wrong specific peptidase class.
- CPD has a single-pass membrane anchor and its luminal domains cycle through the TGN, cell surface and endocytic vesicles. Existing plasma-membrane rows are kept, while generic `GO:0016020` membrane and the parotid-exosome high-throughput row are non-core.
- No CPD production GO-CAM is present in `gocams/index.tsv`, and the family has no multi-part module boundary that CPD would help define.
