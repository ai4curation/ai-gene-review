# PSEAE gatB: biochemical and native-context review

GatB is the synthetase subunit of the GatCAB tRNA-dependent amidotransferase in Pseudomonas aeruginosa PAO1; it activates and amidates the tRNA-bound amino-acid side chain using ATP. Its native aminoacyl-tRNA production role is conversion of Asp-tRNA(Asn) to Asn-tRNA(Asn). The purified complex can also use supplied heterologous Glu-tRNA(Gln), a biochemical capacity distinct from native substrate supply.

The subunit contributes to the assembled catalytic complex. Ordinary relationship strings did not determine the action; the weaker contributes_to flag was respected where present.

PMID:14729703 purified overproduced PAO1 enzymes in their homologous host, demonstrating native Asn routing and heterologous Glu-tRNA capability. PMID:25548166 reconstructs the dynamic tRNA-dependent transamidosome; this is not an assertion of permanent native assembly.

GO:0070681 is currently obsolete; its explicit ontology comment warns against automatic reassignment to initial tRNA charging. GatCAB modifies an already esterified amino acid, so GO:0019988 is used for direct participation. GO:0006450 is not restricted to ribosomal factors: PMID:34225495 provides independent mechanistic evidence connecting GatCAB stability to fidelity in mycobacteria. Target-species extrapolation is qualified, not labeled as a native assay.

All original payloads and flags are preserved; no NEW annotations added. Actual Falcon/fallback and FEBA attempts failed; no source report or negative fitness phenotype fabricated. Normal publication caching succeeded.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-14)

- **Tree placement (`gatB-phylo.yaml`)**: *P. aeruginosa* PAO1 `gatB` (`UniProtKB:Q9HVT7`, `PA4484`) is leaf `PTN002268306` in `PTHR11659:SF0`, 4 speciation steps (`0` duplications, path length `1.351`) below the `LUCA` speciation node `PTN000183793` (`143` leaves in `121` species across `3` subfamilies).
- **`GO:0050567` (`glutaminyl-tRNA synthase (glutamine-hydrolyzing) activity`, `contributes_to`, `KEEP_AS_NON_CORE`, `NO_FAILURE_NON_CORE`)**: Single-seed transfer at `PTN000183793` from 1:1 mitochondrial ortholog human `QRSL1`/`GATB` (`UniProtKB:O75879`, 20 steps below `PTN000183793`; `39%` identity over `474` aligned columns spanning `98%` of *P. aeruginosa* GatB); retained as non-core because PAO1 natively charges `Gln-tRNA(Gln)` via `GlnS` and uses GatCAB for `Asp-tRNA(Asn)` transamidation, while purified PAO1 GatCAB retains heterologous `Glu-tRNA(Gln)` transamidation capacity [source: PMID:14729703 "This is also the case for P. aeruginosa AdT, which finds in its host only Asp-tRNA Asn but which can transamidate B. subtilis Glu-tRNA Gln"].
- **`GO:0070681` (`obsolete glutaminyl-tRNAGln biosynthesis via transamidation`, `MODIFY` -> `GO:0019988`, `TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH` + `LINEAGE_OR_TAXON_MISMATCH`)**: Propagated at `PTN000183793` from 1:1 mitochondrial `PTHR11659:SF0` seeds `UniProtKB:O75879` (`39%` identity over `474` aligned columns) and `SGD:S000000176` (*S. cerevisiae* `PET112`, `32%` identity over `467` aligned columns), both marked `SUPPORTS_SOURCE_BUT_NOT_TARGET` because mitochondrial GatCAB genuinely runs the `Glu-tRNA(Gln)` transamidation route whereas *P. aeruginosa* PAO1 encodes `GlnRS` + discriminating `GluRS` and has no endogenous `Glu-tRNA(Gln)` substrate in vivo (PMID:14729703); `MODIFY` to live `GO:0019988` `charged-tRNA amino acid modification` captures PAO1 GatCAB's native `Asp-tRNA(Asn) -> Asn-tRNA(Asn)` side-chain transamidation.
