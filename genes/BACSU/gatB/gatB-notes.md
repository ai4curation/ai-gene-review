# BACSU gatB: biochemical and native-context review

GatB is the synthetase subunit of the GatCAB tRNA-dependent amidotransferase in Bacillus subtilis; it activates and amidates the tRNA-bound amino-acid side chain using ATP. Both glutamyl-tRNA(Gln) and aspartyl-tRNA(Asn) can feed the indirect pathways in this organism, which also retains a direct AsnS route.

The subunit contributes to the assembled catalytic complex. Ordinary relationship strings did not determine the action; the weaker contributes_to flag was respected where present.

PMID:9342321 directly localizes glutamine hydrolysis to GatA coexpressed with GatC, shows the assembled heterotrimer is most active, and finds GatC supports GatA expression/stability. The recombinant proteins were expressed in E. coli; operon disruption tested native Bacillus. PMID:9789001 tests Bacillus transamidation on Deinococcus tRNA and has an outdated discussion assumption that Bacillus lacks ND-AspRS; PMID:26804570 subsequently demonstrates the contrary.

GO:0070681 is currently obsolete; its explicit ontology comment warns against automatic reassignment to initial tRNA charging. GatCAB modifies an already esterified amino acid, so GO:0019988 is used for direct participation. GO:0006450 is not restricted to ribosomal factors: PMID:34225495 provides independent mechanistic evidence connecting GatCAB stability to fidelity in mycobacteria. Target-species extrapolation is qualified, not labeled as a native assay.

All original payloads and flags are preserved; no NEW annotations added. Actual Falcon/fallback and FEBA attempts failed; no source report or negative fitness phenotype fabricated. Normal publication caching succeeded.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-14)

- **Tree placement (`gatB-phylo.yaml`)**: *B. subtilis* `gatB` (`UniProtKB:O30509`) is leaf `PTN000183865` in `PTHR11659:SF0`, 8 speciation steps (`0` duplications, path length `2.096`) below the `LUCA` speciation node `PTN000183793` (`143` leaves in `121` species across `3` subfamilies).
- **`GO:0050567` (`glutaminyl-tRNA synthase (glutamine-hydrolyzing) activity`, `contributes_to`, `ACCEPT`, `NO_FAILURE_CORE`)**: Single-seed transfer at `PTN000183793` from 1:1 mitochondrial ortholog human `QRSL1`/`GATB` (`UniProtKB:O75879`, 20 steps below `PTN000183793`; `38%` identity over `472` aligned columns spanning `99%` of *B. subtilis* GatB), matching direct biochemical characterization of *B. subtilis* GatCAB [source: PMID:9342321 "The enzyme furnishes a means for formation of correctly charged Gln-tRNA Gln through the transamidation of misacylated Glu-tRNA Gln"].
- **`GO:0070681` (`obsolete glutaminyl-tRNAGln biosynthesis via transamidation`, `MODIFY` -> `GO:0019988`, `TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`)**: Propagated at `PTN000183793` from 1:1 mitochondrial `PTHR11659:SF0` seeds `UniProtKB:O75879` (`38%` identity over `472` aligned columns) and `SGD:S000000176` (*S. cerevisiae* `PET112`, `31%` identity over `466` aligned columns); phylogeny supports conserved GatCAB charged-tRNA transamidation, and the retired pathway-variant term is replaced by live `GO:0019988` `charged-tRNA amino acid modification`.
