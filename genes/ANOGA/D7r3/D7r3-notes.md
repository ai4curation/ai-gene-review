# D7r3 notes

## Manual review

Automated Falcon deep research was already present and was used as a recall
checklist. Exact annotation support was traced back to the UniProtKB/Swiss-Prot
entry and cached primary records, especially the Calvo et al. short-D7 binding
paper.

D7r3 is a VectorBase no-IBA candidate in the PTHR11857 OBP/PBP-related family.
The current family metadata has D7 salivary proteins and canonical
odorant-binding proteins together, but no cached PAINT table or family review
exists for PTHR11857 in this checkout. The visible automated-annotation failure
for this gene is therefore the broad InterPro `IPR006170` PBP/GOBP mapping to
odorant binding, which does not fit D7r3 even though the fold assignment itself
is real.

Calvo et al. directly assayed recombinant A. gambiae short D7 proteins and
reported that "four of these five short D7 proteins and the D7 long form bind
serotonin with high affinity, as well as histamine and norepinephrine"
[PMID:16301315]. That paper supports redirecting the `GO:0005549` odorant
binding row toward serotonin and histamine binding.
