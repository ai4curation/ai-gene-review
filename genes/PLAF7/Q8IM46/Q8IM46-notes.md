# Q8IM46 notes

## Scope

Q8IM46 (PF3D7_1404800, formerly PF14_0045) is a reviewed 954 aa
P. falciparum 3D7 protein with a predicted N-terminal signal peptide and one
predicted coiled coil. `just fetch-gene PLAF7 Q8IM46` seeded one GeneDB row,
`GO:0043657 host cell`, from Heiber et al. 2013.

I used the accession as the review slug because the UniProt record has only
ORF names, not a stable gene symbol.

## Literature

- Heiber et al. found PF14_0045 in a transcription-profile screen for
  PEXEL-negative exported protein candidates. An N-terminal PF14_0045 fragment
  fused to GFP accumulated at mobile parasite-peripheral foci and sometimes in
  foci inside the host erythrocyte
  [PMID:23950716, "PF14_0045-GFP showed mobile foci at the parasite periphery"].
- The evidence for export is suggestive but weaker than for the confirmed PNEPs
  in the same paper. PF14_0045 was the only exported candidate truncated for the
  GFP experiment, and attempts to raise antiserum for endogenous localization
  had not succeeded [PMID:23950716, "this was the only exported candidate
  truncated due to size"].
- The coiled-coil vaccine-candidate paper cited by UniProt synthesized a
  PF14_0045 peptide, but the cached main text does not map that peptide to a
  Q8IM46-specific localization or molecular activity. I therefore did not use
  PMID:17653272 as GO evidence.

## Curation decisions

- The single host-cell row was kept as non-core. The 2013 GFP screen can support
  broad infected-host-cell localization, but not a more specific host-cell
  cytosol, Maurer's-cleft or PVM annotation.
- No molecular-function or biological-process term is supported. The review
  leaves `core_functions` empty and records the missing full-length localization,
  direct activity and biological role as a knowledge gap.

## PANTHER and PAINT follow-up

`just paint-losses PLAF7 Q8IM46` reported:

```text
No PANTHER family in Q8IM46-uniprot.txt; losses not checked.
```

Q8IM46 has no PANTHER family and no IBA rows. A useful upstream question is
whether PF3D7_1404800 has classifiable Plasmodium orthologs that could form a
PANTHER family; there is no current PTN node to seed or repair.
