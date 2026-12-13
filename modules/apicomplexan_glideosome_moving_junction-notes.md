# Apicomplexan glideosome / moving junction module notes

## 2026-12-13

The first pathogen module interleaved into the ToxoDB lane is
`apicomplexan_glideosome_moving_junction`, covering the reviewed MIC2 adhesin,
tachyzoite RON2 moving-junction receptor, and sporozoite RON2L2/sporoRON2
variant. I chose this before apicoplast FASII because the repository already
has a broad `type_ii_fatty_acid_synthesis` module where apicoplasts are noted
as an ungrounded future extension; the glideosome / moving-junction system had
no existing module and directly reuses the merged MIC2 and RON2/RON2L2 reviews.

Scope for this PR is intentionally narrow. MIC2 is the only reviewed traction
adhesin, so the actomyosin motor is recorded as a gap until MyoA, MLC1, actin,
GAP45, GAP50 and GAP40 are reviewed. The RON2 and RON2L2 reviews establish the
RON2-family half of their AMA1 bridges; AMA1 and sporoAMA1 should become
separate annotons after their own T. gondii reviews are complete.
