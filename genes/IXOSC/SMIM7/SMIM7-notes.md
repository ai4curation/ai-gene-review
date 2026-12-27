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
paralogs and *X. tropicalis* Q6P317. A live UniProt REST query
`(xref:"PTHR28622") AND (reviewed:true)` on 2026-12-08 returned only broad
`GO:0016020` membrane for every reviewed PTHR28622 member, with no specific
molecular-function, biological-process or membrane-subcompartment GO annotation.
The same conclusion held in QuickGO `annotation/search` queries using
`geneProductId=UniProtKB:<accession>` for each of the ten accessions; B7QIN3,
Q9BQ49, B0BN70, Q3SZ97, Q2KKX7, Q68F00, Q6INP0 and Q6P317 returned one
`GO:0016020` row apiece, and A5PLC9 and Q5RKS2 returned `GO:0016020` plus only
root-aspect terms. QuickGO term-filtered queries with `goId=GO:0016020` found a
membrane row for all ten reviewed accessions, and positive-control queries on
human WDR12/Q9GZL7 returned 46 total QuickGO rows, including five
`GO:0070545` PeBoW complex rows.

A simple Kyte-Doolittle 19-residue window scan of B7QIN3 found the strongest
hydrophobic segment over residues 55-73, with a mean score of 2.29 overlapping
the UniProt 53-73 transmembrane feature, and found a weaker best N-terminal
window over residues 1-19 with a mean score of 1.80, above a permissive 1.6
threshold but below the common transmembrane-helix threshold of 2.0. That
low-stringency check supports UniProt's single C-terminal helix rather than a
two-pass hairpin. The charge distribution over residues 1-52 is roughly
balanced, so the positive-inside rule gives no independent topology signal.
Because residue 74 is the only residue after that predicted helix and UniProt
curates no signal peptide, SMIM7 has a tail-anchor-like architecture with its
residues 1-52 expected on the cytosolic side of the membrane.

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
