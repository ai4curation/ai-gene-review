# PbExo review notes

## Scope

- Reviewed `A0A509AFJ3` / `EXO_PLABA`, PlasmoDB `PBANKA_0301700`, a reviewed
  Swiss-Prot P. berghei record for exonuclease/flap endonuclease PbExo.
- `just fetch-gene PLABA EXO` could not resolve a UniProt entry by the `EXO`
  symbol because the UniProt record has no `GN   Name=` line, so the record was
  seeded by accession with `just fetch-gene PLABA EXO --uniprot-id A0A509AFJ3`.
- `just deep-research-falcon PLABA EXO` failed because the Falcon provider was
  unavailable (`agentapi not found in PATH`; available provider: `claude_code`).
  No provider deep-research file was written.

## PMID:38888125

- Chatterjee et al. cloned recombinant `PbExo (PBANKA_0301700, 115-453 amino
  acids)` from P. berghei ANKA DNA and compared it with P. falciparum PfExo.
- The paper directly showed that PbExo efficiently cleaves 5'-recessed dsDNA
  and 5'-flap substrates.
- PbExo binds 1 nt-gapped dsDNA by EMSA, but needs higher concentrations than
  PfExo and cleaves that substrate very poorly.
- PbExo lacks the P. falciparum LCR, lacks [4Fe-4S], cannot cleave ssDNA in the
  5'-3' direction, and cannot process blunt-end DNA.
- PbExo cleaves RNA in RNA-DNA hybrids (PMID:38888125, Results, Fig. S7E/F).
  The review proposes `GO:0004540` RNA nuclease activity by IDA. The definition
  of `GO:0004523` requires internal cleavage yielding 5'-phosphomonoesters.
  The assay measured product lengths and polarity. Those results leave the
  cleavage mechanism and terminal chemistry open. The IBA row for zebrafish
  fen1 documents a comparator in another species.
- Direct apicoplast localization is shown for PfExo with anti-PfExo and the
  PfHU apicoplast marker. PbExo carries a similarity-based Swiss-Prot
  apicoplast assignment, so the GO:0020011 row was accepted as an IEA row rather
  than promoted to an experimental annotation.
- Four direct knockout attempts for PbExo failed. The paper interprets this as
  evidence that the protein is possibly essential for blood-stage propagation;
  the review records this in the description and knowledge gap but does not add
  a biological-process term for growth.

## GOA row decisions

- `GO:0008409` 5'-3' exonuclease activity: accepted from direct PbExo cleavage
  of 5'-recessed dsDNA.
- `GO:0017108` 5'-flap endonuclease activity: accepted from direct PbExo
  cleavage of 5'-flap substrates.
- `GO:0003677` DNA binding: kept as non-core because PbExo binds at least 1
  nt-gapped dsDNA but the binding is a substrate interaction.
- `GO:0020011` apicoplast: accepted by similarity to directly localized PfExo.
- `GO:0003824` and `GO:0140097`: too general beside the specific nuclease
  activities.
- `GO:0033567` DNA replication, Okazaki fragment processing: marked as
  over-annotated. The PfExo/PbExo enzyme activities and PfExo-PfPrex interaction
  make Okazaki fragment maturation plausible, but Chatterjee et al. framed the
  in vivo role as a model, not a directly tested process.

## PANTHER and PAINT

- PbExo is assigned to PANTHER `PTHR42646:SF2`; QuickGO has no IBA rows for
  this P. berghei protein because the current GO IBA export omits the PLABA
  taxon.
- PANTHER 19 treeinfo for `PTHR42646` identifies the P. falciparum reference
  leaf `PTN008447238` (O96139, PF3D7_0203900). PbExo has a sequence-family
  assignment and no reference leaf in this tree. The PfExo leaf is a starting
  point for evaluating ancestral nodes.
- Candidate PAINT request after the direct annotations are in place: review
  PTHR42646/SF2 for 5'-3' exonuclease and 5'-flap endonuclease propagation into
  the Plasmodium/apicomplexan lineage, while avoiding a family-wide assertion of
  `GO:0033567` until an apicoplast Okazaki-fragment role is shown directly.
