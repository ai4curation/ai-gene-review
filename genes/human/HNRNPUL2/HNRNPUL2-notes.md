# HNRNPUL2 review notes

## 2026-12-05 manual review

Automated deep research was not available in this checkout: the attempted
`perplexity` provider was unavailable and only `claude_code` was exposed. I
therefore assembled the review manually from the fetched UniProt and GOA records
and the PTHR12381 PAINT/phylogenetic reports.

HNRNPUL2 has a narrower direct literature record than HNRNPU, but it is
directly assayed in the HNRNPUL1/2 DNA-damage paper. I kept the conserved
nuclear RNA-binding claim because PAINT places `GO:0003723` RNA binding at the
PTHR12381 root and the protein retains the HNRNP U-like SAP, SPRY and
AAA-domain architecture. The two human mRNA-interactome HDA rows are also
accepted by deference to the UniProt curator who could read their hit tables:
their abstract-only local caches describe the capture protocols but do not
expose the HNRNPUL2 hits. I left exact HPA nucleoplasm and Ensembl synapse
transfers `UNDECIDED`, because the cached rows do not expose HNRNPUL2-specific
evidence for those locations.

Polo et al. identified HNRNPUL1 and HNRNPUL2 as MRE11-RAD50-NBS1 binding
partners and reported that "hnRNPUL1 and -2 stimulate DNA-end resection and
promote ATR-dependent signaling and DSB repair by homologous recombination"
[PMID:22365830]. The paper shows HNRNPUL2 co-immunoprecipitation with MRN,
MRN-dependent HNRNPUL2 recruitment to damage sites, and defective RPA
phosphorylation/BLM recruitment after HNRNPUL2 depletion, so the DNA-end
resection role is a primary human HNRNPUL2 function rather than an unexamined
paralog inference.

`just paint-losses human HNRNPUL2` reported no IRD or IKR loss on the HNRNPUL2
lineage. I therefore retained the family-root `GO:0000380` alternative-splicing
node for HNRNPUL2: even though the single resolved zebrafish seed is not a
one-to-one HNRNPUL2 ortholog, PAINT asserted the function at the PTHR12381
root and has not recorded a loss on the HNRNPUL2 branch.

The NK-cell membrane-proteome row was also marked over-annotated. Its abstract
supports a high-throughput membrane-proteome detection, not a stable membrane
role for this nuclear HNRNP U-like RNA-binding paralog.
