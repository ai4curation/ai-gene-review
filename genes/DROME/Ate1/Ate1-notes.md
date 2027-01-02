# Ate1 (Drosophila melanogaster, UniProtKB:O96539) — Curation Notes

## Orthology, Isoforms, and Conserved Catalytic / [Fe-S] Motifs
- *Drosophila melanogaster* `Ate1` (`CG9204`, `FBgn0025720`, `UniProtKB:O96539`, `484` aa canonical Isoform B `O96539-1`, sequence version `3`) sits at leaf `PTN000483028` inside `PANTHER:PTHR21367:SF1` under the eukaryotic `PTN000482992` / metazoan `PTN002328111` / ecdysozoan `PTN000483023` lineage (`Ate1-phylo.yaml`).
- Although Kwon et al. 1999 ([PMID:9858543]) initially reported a single *Drosophila* transcript, subsequent full-length cDNA and genome reannotation studies ([PMID:12537569]; [PMID:12537572]; Picaud et al. 2001) identified four alternatively spliced isoforms (`B` `O96539-1`, `A` `O96539-2` lacking aa 175–181, `C` `O96539-4`, and `D` `O96539-5` with mutually exclusive internal exon substitution at aa 239–288), representing an independent emergence of internal exon splicing analogous to mammalian exons 7A/7B (`Ate1-uniprot.txt`).
- Pairwise structural-motif alignment (`interpro/panther/PTHR21367/PTHR21367-bioinformatics/RESULTS.md`) confirms complete retention of:
  - All four N-terminal `[Fe-S]` cluster-ligating cysteines (`Cys16`, `Cys19`, `Cys64`, `Cys65`; `PANTHER:PTHR21367#fe4s_cluster`, matching `O95260` `Cys23/Cys26/Cys71/Cys72`; `GO:0051536` `ISS`, [PMID:36709327]).
  - The arginyl-donor-pocket glutamate (`Glu350`; `PANTHER:PTHR21367#arg_donor_pocket`, matching `O95260` `Glu387`; [PMID:39068213]).
  - The GNAT catalytic `Tyr-Lys` dyad (`Tyr381`, `Lys382`; `PANTHER:PTHR21367#catalytic_yk_dyad`, matching `O95260` `Tyr418/Lys419`; [PMID:39068213]).

## Provider and Database Defect Audit
1. **FlyBase gene description (`Ate1-deep-research-flybase.md`, `FB:FBgn0025720`)**:
   - Verbatim text: `"Arginyltransferase 1 (Ate1) encodes a putative arginyltransferase involved in protein arginylation based on orthology."`
   - Assessment: `relevance: MEDIUM`, `correctness: VERIFIED`. Concise and accurate orthology-based summary; does not yet mention the conserved N-terminal `[Fe-S]` cluster ([PMID:36709327]) or the four alternatively spliced isoforms (`Ate1-uniprot.txt`).
2. **UniProt (`Ate1-uniprot.txt`, `UniProtKB:O96539`)**:
   - `CC:FUNCTION` states: `"Does not arginylate cysteine residues (By similarity)."`
   - Defect (`OUTDATED_STATEMENT`, `CHECK`): Propagated by similarity from the 1999 unoxidized Cys-beta-gal yeast assay ([PMID:9858543]), which predates the discovery that metazoan ATE1 arginylates oxidized N-terminal cysteine (`CysO2H`/`CysO3H`; [PMID:16222293]).
3. **`GO:0071596` (`IMP`, `PMID:30002129`)**:
   - Cached `publications/PMID_30002129.md` has `full_text_available: false`, and its abstract characterizes `Öbek` (the *Drosophila* N-terminal asparagine amidohydrolase homolog) in subperineurial glial ploidy without mentioning `Ate1`. Per repository curation policy, this row is marked `UNDECIDED` (`full_text_unavailable: true`) until full text can confirm the genetic experiment on `Ate1`.
