# KMP-11 - Trypanosoma cruzi - manual deep research

Automated deep research was attempted with the Perplexity provider on
2026-12-05, but only the `claude_code` provider was configured in this runtime
and the `agentapi` command was not available. This file records the manual
fallback used for the KMP-11 review.

## Synthesis

KMP-11/Q9U6Z1 is a reviewed 92-amino-acid *Trypanosoma cruzi* KMP11-family
protein. The cloned *T. cruzi* locus is present as four head-to-tail gene units,
and the encoded protein was detected by western blotting and immunoelectron
microscopy in cytoskeletal preparations. The same abstract reports that KMP-11
protein synthesis, but not steady-state KMP-11 mRNA, is strongly down-regulated
after vinblastine treatment, suggesting translational control connected to
microtubule perturbation.

The second primary *T. cruzi* paper mapped KMP-11 antigenic determinants. Its
abstract supports KMP-11 as an immunodominant parasite antigen and identifies a
C-terminal linear determinant that is recognized with high specificity by sera
from Chagas disease patients. That is evidence for host immune recognition of
KMP-11 rather than evidence that the parasite protein executes a defense
response or a cell-population-proliferation program.

Recent work on procyclic *T. brucei* KMP11 used immunofluorescence,
ultrastructure expansion microscopy, and proteomics to place KMP11 across a
network of cytoskeletal structures, including the flagellum attachment zone,
paraflagellar rod, flagellar connector, microtubule quartet,
flagellar-pocket-collar/hook-complex region, and tripartite attachment complex.
The same study assayed the conserved *T. cruzi* p197 alpha-helical domain and
found that it can preserve KMP11 association in the *T. brucei* system. That
paper reinforces the view that KMP11 is a conserved kinetoplastid cytoskeletal
protein, but its localization and loss-of-function experiments are in *T.
brucei*, not in Q9U6Z1 itself.

Q9U6Z1 has Pfam PF03037 and InterPro IPR004132 entries for the KMP11 family, but
no UniProt PANTHER cross-reference; `just fetch-gene` also reported no PANTHER
family. KMP-11 is therefore not an example where a PANTHER family exists and a
zero-IBA taxon fails to receive its propagated annotations.
