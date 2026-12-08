# SMIM7 curation notes

## Setup

- `just fetch-gene IXOSC B7QIN3 --uniprot-id B7QIN3 --alias SMIM7` created the
  SMIM7 seed review, GOA and UniProt files.
- The Perplexity deep-research provider was unavailable in this environment
  (`Provider 'perplexity' not available. Available: claude_code`), so this note
  records the manual literature and database review rather than a provider
  artifact.
- `just paint-losses IXOSC SMIM7` reported no IRD or IKR loss on the B7QIN3
  lineage.
- `just phylo IXOSC SMIM7` could not run because
  `.cache/panther_release/PANTHER19.0.sqlite` is absent in this checkout. The
  review has no IBA rows, so there is no row-level PAINT node to judge.

## Literature and database triage

B7QIN3 is a reviewed 74-amino-acid *Ixodes scapularis* SMIM7-family protein
encoded by `ISCW013552`. UniProt curates a predicted C-terminal transmembrane
helix at residues 53-73, assigns the entry to InterPro `IPR037659`, Pfam
`PF27938`, PANTHER `PTHR28622` and PANTHER subfamily `PTHR28622:SF1`, and
curates no molecular function or biological process for the protein.

The local InterPro fetch for PANTHER `PTHR28622` returned ten reviewed SMIM7
family members: *I. scapularis* B7QIN3, human Q9BQ49, zebrafish A5PLC9, mouse
Q5RKS2, rat B0BN70, bovine Q3SZ97, mandarin fish Q2KKX7, two *Xenopus laevis*
paralogs and *X. tropicalis* Q6P317. A live UniProt check on 2026-12-08 found
that every reviewed PTHR28622 member carried only `GO:0016020` membrane and no
specific molecular-function, biological-process or membrane-subcompartment GO
annotation.

PubMed searches for `B7QIN3`, `ISCW013552`, `SMIM7`, `small integral membrane
protein 7`, `C19orf42` and `RP11-909N17.2` found no direct publication on the
*I. scapularis* protein. The retrieved papers are large-scale human cDNA or
chromosome-sequencing records for SMIM7/C19orf42, incidental cancer-prognosis
mentions of the human locus or the overlapping long noncoding RNA
RP11-909N17.2, and a sheep genome-wide-association paper. None assayed SMIM7
molecular function or localization, and none provides evidence for a tick GO
annotation.

No candidate PAINT request is recorded because PTHR28622 currently has no
experimentally anchored molecular-function, biological-process or specific
cellular-component annotation to propagate beyond the broad membrane location.
