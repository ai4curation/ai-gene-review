# anophelin notes

## Manual review

Automated deep research was attempted with `just deep-research-falcon ANOGA anophelin --fallback perplexity-lite`, but the configured Falcon and Perplexity providers were unavailable in this runtime. Manual review used the seeded GOA paper, two additional UniProt-cited thrombin-inhibitor papers, the UniProtKB/Swiss-Prot entry, and the VectorBase candidate table.

Anophelin/cE5 is a direct host thrombin inhibitor with no PANTHER cross-reference in UniProt, so this is a PANTHER family-classification gap rather than a terminal PAINT/IBA propagation gap. Ronca et al. measured progressive recombinant cE5 inhibition of thrombin and concluded that "cE5 is a specific inhibitor of thrombin" after screening fifteen tested serine proteases [PMID:22617725]. Pirone et al. refined the mechanism, reporting that A. gambiae cE5 is a salivary protein that "specifically, tightly, and quickly binds and inhibits thrombin" and that its Asp-31-Arg-62 central region is mainly responsible for thrombin binding and inhibition [PMID:28592490].

The existing GOA row is `GO:0140678 molecular function inhibitor activity` from the 2017 DisProt/PDB-supported paper. Because thrombin is a serine endopeptidase and the row's own PMID supports direct thrombin inhibition, the review modifies the row to `GO:0004867 serine-type endopeptidase inhibitor activity`.
