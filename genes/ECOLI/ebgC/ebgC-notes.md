# ebgC (P0AC73) — Evolved beta-galactosidase subunit beta

## Why this gene was picked up

Reviewed with the rest of the *ebg* locus during the Claude Conjectures triage
(`projects/CLAUDE_CONJECTURES.md`, conjecture 32). The conjecture page itself is
AI-generated and not peer reviewed and supports nothing here. EbgC matters to
that lead only indirectly, but decisively: the reported cleavage of
galactosyl-hydroxylysine required the **EbgA–EbgC complex**, with EbgA alone
giving no product.

## What is established

EbgC is the small (beta) subunit of the second beta-galactosidase of *E. coli*
K-12, 149 residues. Two facts, both from the same paper:

- The subunit ratio in the functional aggregate is 1:1
  [source: PMID:1540130 "The ratio of ebgA-gene product of ebgC-gene product in the functional aggregate of ebg beta-galactosidases was determined to be 1:1"],
  and the quaternary structure is alpha4beta4
  [source: PMID:1540130 "strongly suggests an alpha 4 beta 4 quaternary structure for the enzyme"].
- UniProt's curated FUNCTION line is candid about the rest: "Required for full
  activity of the EbgA enzyme. Exact function not known."

So EbgC is a required, non-catalytic subunit of a cytoplasmic glycosidase complex
whose own molecular contribution is undetermined. That is the whole of what is
known, and it is a genuine biological gap rather than an uncurated one — the
"exact function not known" has stood since 1992.

## The two IBA rows

GOA carries exactly two annotations, both IBA from PANTHER, and both trace to a
**single seed, UniProtKB:P0AF96 — TabA, the "toxin-antitoxin biofilm protein"**,
which `just phylo ECOLI ebgC` (PANTHER 19.0) reports as a **paralog** of EbgC at
**21% identity**.

`GO:0005829 cytosol`. Node PTN002169078, the family root of PTHR34986, a
speciation node at Eubacteria; EbgC is 6 steps below it across 2 duplications,
and is not inside the seed's clade. The tree support is thin, but the claim is
independently sound: EbgC is a subunit of a cytoplasmic enzyme that acts on
imported substrate, with no signal peptide or transmembrane segment. *E. coli* is
a prokaryote, so under `projects/CYTOPLASM.md` cytosol is informative and the
normal rules apply. Accepted on the biology, with the weak tree support recorded.

`GO:0044010 single-species biofilm formation`. Node PTN002169085, a speciation
node at Gammaproteobacteria with 6 leaves, 3 steps above EbgC across 1
duplication; `target_in_seed_clade: false`. This transfers a biofilm phenotype
from a dedicated biofilm protein onto the beta subunit of a beta-galactosidase,
from one paralogous seed at 21% identity, with EbgC outside the clade that seed
spans. Nothing connects EbgC to biofilm formation: not the UniProt record, not
the 1992 enzymology, not the locus (which is a sugar-catabolic locus controlled
by the repressor EbgR). Removed.

The honest caveat on that removal is that the tree does not refute the node
placement — a shared ancestry between EbgC and TabA at Gammaproteobacteria may be
real. What it does not support is the transfer of a *process* term across a
duplication to a protein with a known, different role as an enzyme subunit.

## Not a propagation worth keeping, and not one to deepen

There is no case for a `NEW` molecular function here. The tempting move would be
a protein-binding or enzyme-regulator term for the EbgA interaction, but the
repo's guidance is explicit that bare binding terms say nothing, and "required
for full activity" does not distinguish a structural subunit from an activator,
a stabiliser, or a substrate-channelling partner. Which of those EbgC is remains
the open question, recorded as a knowledge gap with a matching experiment rather
than guessed at.
