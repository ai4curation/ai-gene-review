# SG1f / Saglin notes

SG1f encodes Saglin, a female salivary-gland and saliva protein from Anopheles
gambiae. UniProt has no PANTHER family cross-reference for F7IW82, so the
absence of IBA annotations is a family-classification gap rather than a
candidate PAINT propagation gap.

Automated deep research could not be generated in this checkout:
`just deep-research-falcon ANOGA SG1f --fallback perplexity-lite` reported that
only the `claude_code` provider was available. I therefore treated the UniProt
entry and the four SG1f/Saglin papers named by UniProt as the evidence base:
PMID:11087838 first identified a 100-kDa salivary-gland antibody target whose
antibody reduced Plasmodium yoelii salivary-gland invasion; PMID:18093000
identified that target as the disulfide-linked 50-kDa-subunit homodimer Saglin;
PMID:19148273 showed that Saglin directly binds Plasmodium TRAP domain A and
that Saglin RNAi reduces P. falciparum salivary-gland invasion; and
PMID:30602380 found that Saglin is not detected in distal lateral lobes and that
distal-lateral expression of A. gambiae Saglin in An. stephensi does not improve
P. falciparum infection.

The GO annotation kept here is the existing UniProtKB-SubCell
`GO:0005576 extracellular region` row, which matches the signal peptide and
curated secreted location. The review also proposes a new
`GO:0140272 exogenous protein binding` row for direct Saglin binding to
Plasmodium TRAP. I did not add `GO:0051851 host-mediated perturbation of
symbiont process`: Ghosh et al. support an SG1f-dependent component of
sporozoite invasion in A. gambiae, but O'Brochta et al. argue against Saglin as
a general essential Plasmodium salivary-gland receptor, and EBP/TROSPA reviews
have kept analogous vector receptor activities at the molecular-function level.
