# Salp15 notes

## 2026-12-06 manual review

Automated deep research could not run for this branch because the only available
provider was `claude_code` and this campaign is not using sub-workers. The
manual review therefore started from the reviewed Q95WZ4 UniProt record, its
PMID list and the locally cached primary papers.

Salp15 is a secreted I. scapularis salivary protein. The Q95WZ4 entry has a
predicted signal peptide at residues 1-21 and a mature 22-135 salivary protein
chain, and the first functional paper described "a feeding-inducible protein in
Ixodes scapularis saliva, Salp15, that inhibits CD4(+) T cell activation"
[PMID:12121666].

CD4 binding is the best expressed molecular function in GO. Garg et al. showed
that "Salp15 binds specifically to the CD4 coreceptor on mammalian host T
cells" and that the interaction uses the C-terminal residues of Salp15
[PMID:17082567]. A follow-up showed that the effect was absent in CD4-negative
T cells and that "the peptide that mediates the interaction of Salp15 with CD4,
P11, is able to recapitulate the immunosuppressive activity of the whole
protein" [PMID:17343683].

DC-SIGN binding is a second host-cell mechanism. Hovius et al. found that
"Salp15 interacts with DC-SIGN on DCs, which results in activation of the
serine/threonine kinase Raf-1" and that Salp15 inhibits TLR- and
B. burgdorferi-induced pro-inflammatory cytokines in dendritic cells
[PMID:18282094]. GO has `GO:0005102 signaling receptor binding`, but no
partner-specific DC-SIGN binding term.

The pathogen-protective activity is Borrelia OspC binding. Ramamoorthi et al.
showed that Salp15 "specifically interacted with B. burgdorferi outer surface
protein C" and that the bound Salp15 protected B. burgdorferi from
antibody-mediated killing [PMID:16049492]. Schuijt et al. later showed that
I. scapularis Salp15 also partially protects serum-sensitive B. burgdorferi
sensu lato isolates from complement-mediated killing [PMID:18426890]. Kolb et
al. mapped this interaction away from the C-terminal CD4-binding peptide: "the
sequences comprising residues P48-D67 of Salp15 and P48 to N67 of Iric-1 were
necessary and sufficient for specific OspC binding" [PMID:25628987].
