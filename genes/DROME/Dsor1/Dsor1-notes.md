# Dsor1 review notes

## 2026-09-30 annotation review

Provider deep research was unavailable: Falcon requires `agentapi` on `PATH`,
and the configured API-key fallbacks were not available. This pass therefore
used the seeded UniProt/GOA review, `Dsor1-uniprot.txt`, cached publications,
cached Reactome entries, and the local Drosophila Spi/Egfr and Torso GO-CAM
models.

Reviewed all 62 seeded GOA rows. The core biology is Dsor1/MEK MAP kinase
kinase activity between Raf and rolled/ERK in the conserved Ras/Raf/MEK/ERK
cascade. Receptor-specific EGFR, Torso, Sevenless, Breathless/FGFR, Pvr, and
insulin outputs were kept as non-core where the cached evidence supported the
Dsor1 or MAPK cascade role. Generic kinase and Raf/KSR binding rows were
modified to MAP kinase kinase activity, MAPKKK binding, or scaffold protein
binding. Four Reactome TAS cytosol rows were removed because the cited events
are PKA or CK2 phosphorylation reactions in Hedgehog/circadian pathways rather
than Dsor1 events.

## 2026-11-30: re-review of REMOVE actions

The four Reactome TAS cytosol rows are now ACCEPT. Reactome lists Dsor1 among the participants of all four
events, as a member of the KSR-scaffolded complex that also holds Raf, CK2, PAR-1 and PP2A
[source: Reactome:R-DME-209196 "UniProt:Q24324 Dsor1"], so the rows record the compartment Reactome gives Dsor1 in
that complex and not a part in the PKA or CK2 reactions. The cytosol location agrees with the cytoplasmic MEK
activity recorded in this review, and the same rows are accepted in the reviews of mts and Pp2A-29B. Participants
were read from the Reactome ContentService on 2026-11-30; the cached entries R-DME-209196 and R-DME-209341 were
refreshed so that they include their participant lists.

Following the review of the pull request (2026-12-04): with cytosol accepted, the ARBA cytoplasm row is now
TOO_GENERAL and the core location is cytosol where it was cytoplasm, as the cytoplasm policy asks
(projects/CYTOPLASM.md).
