# PDGFRA review notes

## Search scope

No provider deep-research file exists for this gene, so the literature work was done directly:

- Read the UniProt record (P16234) FUNCTION, SUBCELLULAR LOCATION and FT lines, and the PANTHER/PAINT tree extract (`PDGFRA-phylo.yaml`, from `just phylo`).
- Read the cached abstracts (and full text where cached) of every PMID in the GOA file. Publications missing after `just fetch-gene` (rate-limited) were fetched with `just fetch-pmid`.
- Fetched and read extra sources for transferred annotations: PMID:29237719 (mouse Pdgfra Golgi and cilium IDA behind the ISS/IEA rows) and PMID:11788434 (rat paper behind the nucleus/cytoplasm ISS rows).
- QuickGO: checked the definitions and status of GO:0005021, GO:0160185, GO:0007202 (obsolete), GO:0090331 and GO:0042803, and the mouse (P26618) annotations behind the Golgi, cilium, microvillus and nucleus projections.
- Read the Reactome summaries of the seven ER membrane events (R-HSA-9672158, -9672159, -9672162, -9672163, -9672173, -9672174, -9672178).

## Key findings

- PDGFRA is the alpha PDGF receptor: binds PDGF-A, -B and -C chains [PMID:2542288 "an alpha-subunit that can bind either a B- or an A-chain of PDGF, and a beta-subunit that can bind only a B-chain"]; PDGF-C is an alpha-receptor ligand [PMID:10806482 "Here we identify a new PDGF, PDGF-C, which binds to and activates the PDGF alpha-receptor."]. All six GO:0005018 rows match the subunit, and every PDGF-binding IPI partner (PDGF-A, PDGF-B, PDGF-C) is a ligand the alpha receptor is known to bind.
- Platelets carry the alpha but not the beta receptor, and autocrine PDGF inhibits thrombin-induced aggregation [PMID:8188664 "Preincubation of platelets with PDGF inhibited thrombin-induced platelet aggregation"]. The GO:0070527 platelet aggregation IMP row is therefore corrected laterally to negative regulation of platelet aggregation (GO:0090331).
- VEGF-A binds and activates PDGFRA and PDGFRB in MSCs lacking VEGF receptors [PMID:17470632 "VEGF-A binds to both PDGFRalpha and PDGFRbeta and induces tyrosine phosphorylation"]. GO:0005021 (an RTK term for VEGF) is literally true for this one study, so it is kept as non-core.
- The seven ER membrane rows come from Reactome events on oncogenic extracellular-domain mutants trapped in internal compartments [Reactome:R-HSA-9672174 "trapping them in the endoplasmic reticulum"]. Wild-type PDGFRA only transits the ER, so these are marked as over-annotations.
- The nucleus ISS/IEA rows rest on a rat paper (abstract only; the abstract does not mention localization) and a mouse IDA not read here, so they are UNDECIDED.
- GO:0160185 phospholipase C activator activity (term created in 2024; the related old process term GO:0007202 is obsolete) describes PLC-gamma activation by receptor binding and phosphorylation; kept as non-core.
- IBA rows: all are from PDGFRA-clade or class III RTK nodes with PDGFRA inside the seed clade or a self-seed; no PAINT losses; none challenged.
