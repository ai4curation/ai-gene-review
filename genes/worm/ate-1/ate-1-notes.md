# ate-1 (Caenorhabditis elegans, UniProtKB:P90914) — Curation Notes

## Orthology and Conserved Catalytic / [Fe-S] Motifs
- *Caenorhabditis elegans* `ate-1` (`K07A1.9a`, `WBGene00010615`, `UniProtKB:P90914`, `485` aa, sequence version `2`) is the single nematode arginyl-tRNA--protein transferase ortholog at leaf `PTN001085675` inside `PANTHER:PTHR21367:SF1` under Ecdysozoa (`PTN000483023`, joining *Drosophila* `Ate1` `O96539`) and Bilateria (`PTN000482995`, 39.4% sequence identity over 416 aligned columns to human `ATE1` `O95260`; `ate-1-phylo.yaml`).
- WormBase does not provide a hand-written `MOD_provided_gene_description` for `WBGene00010615` (`mod_description_deep_research` cleanly skipped `worm ate-1`), and no direct functional or biochemical papers on *C. elegans* `ate-1` exist in PubMed/GOA.
- Pairwise structural-motif alignment (`interpro/panther/PTHR21367/PTHR21367-bioinformatics/RESULTS.md`) confirms strict conservation of:
  - All four N-terminal `[Fe-S]` cluster-ligating cysteines (`Cys17`, `Cys20`, `Cys99`, `Cys100`; `PANTHER:PTHR21367#fe4s_cluster`, matching `O95260` `Cys23/Cys26/Cys71/Cys72`; `GO:0051536` `ISS`, [PMID:36709327]).
  - The arginyl-donor-pocket glutamate (`Glu346`; `PANTHER:PTHR21367#arg_donor_pocket`, matching `O95260` `Glu387`; [PMID:39068213]).
  - The GNAT catalytic `Tyr-Lys` dyad (`Tyr377`, `Lys378`; `PANTHER:PTHR21367#catalytic_yk_dyad`, matching `O95260` `Tyr418/Lys419`; [PMID:39068213]).
