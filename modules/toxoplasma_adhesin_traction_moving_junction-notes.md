# Toxoplasma adhesin traction / moving junction module notes

## 2026-12-13

The first pathogen module interleaved into the ToxoDB lane is
`toxoplasma_adhesin_traction_moving_junction`, covering the reviewed MIC2
adhesin, tachyzoite RON2 moving-junction receptor, and sporozoite
RON2L2/sporoRON2 variant. I chose this before apicoplast FASII because the
repository already has a broad `type_ii_fatty_acid_synthesis` module where
apicoplasts are noted as an ungrounded future extension; this
Toxoplasma-specific traction / moving-junction system had no existing module
and directly reuses the merged MIC2 and RON2/RON2L2 reviews.

Scope for this PR is intentionally narrow. MIC2 is the only reviewed T. gondii
traction adhesin, so GAC and the actomyosin motor are noted as future curation
targets until GAC, MyoA, MLC1, actin, GAP45, GAP50 and GAP40 are reviewed. The
RON2 and RON2L2 reviews establish the RON2-family half of their AMA1 bridges;
AMA1 and sporoAMA1 should become separate annotons after their own T. gondii
reviews are complete.

The first AI review narrowed the scope from a potentially pan-apicomplexan
module to the Toxoplasma ME49 evidence envelope represented in the branch, moved
MIC2 traction outside the tachyzoite-only branch, changed the RON2/RON2L2 axis
from a route choice to an exactly-one realizer choice, removed the
curation-only motor and AMA1-partner gaps from `knowledge_gaps`, and replaced
the superseded aldolase-to-actin bridge with the GAC connector paper.

Follow-up: `genes/TOXGM/MIC2/MIC2-ai-review.yaml` should receive the same
aldolase/GAC correction after this module lands, because the merged review
still carries the older aldolase-coupling model.
