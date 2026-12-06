# PEX5 / A0A3S7X906 manual deep research

Automated deep research was attempted for `LEIDO PEX5` with the Perplexity
provider, but the local deep-research command could only find the `claude_code`
provider and exited without writing a provider report. The PEX5 review was
therefore grounded manually in the cached UniProt record, the cached primary
literature, and the local PTHR10130 PAINT slice.

## GO-focused synthesis

PEX5 is the L. donovani receptor for C-terminal PTS1 motifs on glycosomal
matrix proteins. Jardim et al. cloned `LdPEX5`, found a TPR-containing
625-residue receptor, purified recombinant LdPEX5, and showed direct binding
to the PTS1-containing glycosomal cargo xanthine phosphoribosyltransferase
but not to the same cargo after PTS1 deletion [PMID:10788481]. The same
abstract reports predominantly cytosolic LdPEX5 by confocal microscopy, which
fits PEX5's role as a soluble cycling receptor that recognizes cargo before
membrane docking.

The PEX5 docking partner is LdPEX14. Purified recombinant LdPEX5 and LdPEX14
bound each other in vitro, and preloading LdPEX5 with a PTS1 peptide increased
the apparent affinity of this interaction [PMID:12387850]. A follow-up paper
showed that the kinetoplastid LdPEX5-LdPEX14 interface did not require the
three canonical LdPEX5 WXXXY/F motifs and instead mapped the necessary LdPEX5
region to residues 290-323 [PMID:15929724].

The 2024 fluorescence-polarization screen was direct, modern biochemical
confirmation of the PTS1 receptor activity. Phan et al. purified the LdPEX5
C-terminal TPR domain and measured nanomolar to submicromolar binding to
PTS1 peptides derived from xanthine phosphoribosyltransferase, galactokinase
and phosphofructokinase [PMID:38675653]. The inhibitor hits are relevant drug
discovery context, but they do not define an additional endogenous molecular
function for LdPEX5.

## PAINT note

A0A3S7X906 is in PANTHER family `PTHR10130:SF0`. The cached PTHR10130 PAINT
table places `GO:0000268 peroxisome signal sequence receptor activity`,
`GO:0030674 protein-macromolecule adaptor activity`, `GO:0005778 peroxisomal
membrane`, `GO:0005829 cytosol`, `GO:0016560 protein import into peroxisome
matrix, docking` and `GO:0016561 protein import into peroxisome matrix,
translocation` at `PTN000014838`, the Eukaryota node for the PEX5 family. GOA
currently provides L. donovani with UniProt/TreeGrafter IEA rows, but no
GO-Central IBA rows, so those six terms are recorded as a candidate PAINT/GOA
coverage request for TriTrypDB.
