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

The corresponding biological-process row should use GO's interspecies branch:
Salp15 is an I. scapularis salivary effector that suppresses vertebrate host
CD4-positive T-cell activation, not a tick gene product that acts in a
T-cell-activation process of its own.

DC-SIGN binding is a second host-cell mechanism. Hovius et al. found that
"Salp15 interacts with DC-SIGN on DCs, which results in activation of the
serine/threonine kinase Raf-1" and that Salp15 inhibits TLR- and
B. burgdorferi-induced pro-inflammatory cytokines in dendritic cells
[PMID:18282094]. GO has `GO:0005102 signaling receptor binding`, but no
partner-specific DC-SIGN binding term.

Salp15 itself is glycosylated and DC-SIGN binding is glycan-dependent, but the
three N-linked sites on the UniProt record are predicted by PROSITE rather than
experimentally mapped to particular residues.

The pathogen-protective activity is Borrelia OspC binding. Ramamoorthi et al.
showed that Salp15 "specifically interacted with B. burgdorferi outer surface
protein C" and that the bound Salp15 protected B. burgdorferi from
antibody-mediated killing [PMID:16049492]. Schuijt et al. later showed that
I. scapularis Salp15 also partially protects serum-sensitive B. burgdorferi
sensu lato isolates from complement-mediated killing [PMID:18426890]. Kolb et
al. mapped this interaction away from the C-terminal CD4-binding peptide: "the
sequences comprising residues P48-D67 of Salp15 and P48 to N67 of Iric-1 were
necessary and sufficient for specific OspC binding" [PMID:25628987].
The OspC interaction is exogenous protein binding because Salp15 is a tick
protein that binds a Borrelia protein, and it needs a child term under
`GO:0140272 exogenous protein binding` to name OspC specifically. The
subsequent cloaking activity shields a vector-borne bacterial pathogen from the
mammalian host antibody and complement response rather than directly targeting
a host process, so the review records the process as an ontology gap rather
than adding a broad `biological process involved in interspecies interaction
between organisms` row.
