# SG1f / Saglin notes

SG1f encodes Saglin, a female salivary-gland protein from Anopheles gambiae.
UniProt has no PANTHER family cross-reference for F7IW82, so the absence of IBA
annotations is a family-classification gap rather than a candidate PAINT
propagation gap.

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
`GO:0005576 extracellular region` row. The exact localization is conflicted:
UniProt preserves Okulate et al.'s saliva finding, whereas O'Brochta et al.
localized Saglin to the basal surface of medial-lobe cells and to an
intracellular compartment in proximal-lateral-lobe cells. The medial-lobe basal
surface is still compatible with extracellular region, without requiring broad
secretion into saliva. The review also proposes a new `GO:0140272 exogenous
protein binding` row for direct Saglin binding to Plasmodium TRAP. I did not add
a broad Plasmodium salivary-gland invasion biological-process term: Saglin is
the mosquito protein that Plasmodium TRAP acts on, and the RNAi and antibody
phenotypes establish that SG1f can be necessary for efficient invasion, not that
SG1f carries out part of the parasite invasion process. `GO:0051851
host-mediated perturbation of symbiont process` would also have the wrong
direction because it describes a host perturbing a symbiont process.
