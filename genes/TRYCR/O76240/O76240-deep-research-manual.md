# Manual deep research: Trypanosoma cruzi AdoMetDC (O76240)

Automated deep research was unavailable for this review. The primary Perplexity
run failed with missing template variables, and the fallback provider was not
configured. The notes below summarize the cached primary literature, the
O76240 UniProtKB record, and the existing PANTHER PTHR11570 family review.

## Core activity

T. cruzi AdoMetDC was cloned independently from genomic DNA and cDNA and the
recombinant enzyme was assayed in E. coli. Persson et al. expressed the coding
region and found that "the recombinant protein underwent autocatalytic
cleavage, generating a 33-34 kDa alpha subunit and a 9 kDa beta subunit" and
that "The encoded protein catalysed the decarboxylation of AdoMet (Km 0.21 mM)
and was stimulated by putrescine but inhibited by the polyamines, weakly by
spermidine and strongly by spermine." [PMID:9677309]. Kinch et al. cloned a
cDNA encoding the same activity and reported that "T. cruzi AdoMetDC expressed
and purified from E. coli is auto-catalytically processed into two subunits of
32 kDa (alpha) and 10 kDa (beta)" and that "The catalytic activity of the
purified recombinant enzyme is activated by the addition of putrescine to the
reaction." [PMID:10413038].

## Prozyme activation

Willert and Phillips established that the low-activity T. cruzi AdoMetDC
homodimer is allosterically activated by the inactive AdoMetDC paralog prozyme.
The full-text paper states that "S-adenosylmethionine decarboxylase (AdoMetDC)
from T. cruzi forms a heterodimer with prozyme, an inactive homolog that arose
by gene duplication of the canonical enzyme uniquely in the trypanosomatids"
and that "The T. cruzi AdoMetDC/prozyme heterodimer is 110-fold more active
than homodimeric AdoMetDC." The same heterodimer is further activated by
putrescine, so O76240 is best read as the catalytic subunit of the
prozyme-regulated trypanosomatid AdoMetDC enzyme rather than as a conventional
standalone AdoMetDC homodimer [PMID:19523496].

## Pathway context

AdoMetDC produces decarboxylated SAM. Willert and Phillips describe the direct
route by writing that "AdoMetDC catalyzes the decarboxylation of
S-adenosylmethione to form dcAdoMet, which then serves as the amino propyl donor
for the formation of spermidine from putrescine (Scheme 1)" [PMID:19523496].
The spermine row seeded by InterPro/PANTHER is plausible for the eukaryotic
AdoMetDC family as a whole, but these T. cruzi papers do not demonstrate an
active spermine biosynthetic branch. The review therefore accepts spermidine
biosynthesis and marks spermine biosynthesis as over-annotated pending direct
support for a T. cruzi spermine synthase.

## PANTHER and PAINT

The local PANTHER PTHR11570 review cleanly distinguishes catalytic AdoMetDCs
from trypanosomatid prozyme. It places O76240 in PTHR11570:SF0, the catalytic
subfamily, while the inactive trypanosome prozyme is PTHR11570:SF2. PAINT has
Eukaryota-level IBDs for cytosol, AdoMetDC activity, spermidine biosynthesis
and spermine biosynthesis at PTN000170807, and an IKR loss of GO:0004014 at
PTN000902589. TriTrypDB currently has no terminal IBA export, so O76240 has
TreeGrafter/InterPro IEA rows but no IBA rows for the PAINT-backed terms.
