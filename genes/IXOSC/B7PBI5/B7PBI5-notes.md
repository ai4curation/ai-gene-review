# NNRD / B7PBI5 manual review notes

`just deep-research IXOSC B7PBI5 --provider perplexity` failed because the
local deep-research wrapper reported `Provider 'perplexity' not available`;
the wrapper only listed `claude_code`, which this lane is not using for a
sub-worker.

UniProt names B7PBI5 as the reviewed Ixodes scapularis ATP-dependent
(S)-NAD(P)H-hydrate dehydratase and maps it to HAMAP MF_01965, PANTHER
PTHR12592 and PTHR12592:SF0
[file:genes/IXOSC/B7PBI5/B7PBI5-uniprot.txt, "DR   HAMAP; MF_01965; NADHX_dehydratase; 1."],
[file:genes/IXOSC/B7PBI5/B7PBI5-uniprot.txt, "DR   PANTHER; PTHR12592:SF0; ATP-DEPENDENT (S)-NAD(P)H-HYDRATE DEHYDRATASE; 1."].
The eukaryotic UniRule UR000375786 has oldRuleNum `MF_03157`, but the rule
condition set is HAMAP id `MF_01965`, taxon Eukaryota and not fragment; this
explains why B7PBI5's UniProt flatfile maps to `DR HAMAP; MF_01965` while its
rule-derived feature evidence uses `HAMAP-Rule:MF_03157`. The
bacterial/archaeal sibling UniRule UR000089076 uses the same HAMAP id with
Bacteria or Archaea taxon constraints and carries the ADP-dependent C-terminal
YjeF-family dehydratase reactions.

Web searches for `B7PBI5`, `B7PBI5 Ixodes scapularis`, `ISCW003308` and
`ISCI003308` did not identify a publication that assays the tick protein
itself; the curation evidence for B7PBI5 comes from UniProt/HAMAP, Rhea,
PANTHER/TreeGrafter and the conserved NAD(P)HX-repair biochemistry deorphaned
in CARKD/YKL151C homologs.

The most important primary literature is Marbaix et al. 2011, which identified
mammalian Carkd and yeast YKL151C as eukaryotic ATP-dependent dehydratases for
S-NADHX and S-NADPHX and showed that AIBP/YNL200C epimerizes the S and R forms
of NAD(P)HX [PMID:21994945].
