# DCX notes

## Literature and provider status

`just fetch-gene PLAF7 C0H4E4 --uniprot-id C0H4E4 --alias DCX` created the
GOA and UniProt records for the reviewed Swiss-Prot entry `DCXH_PLAF7`.
`just fetch-gene-pmids PLAF7 DCX` found PMID:33633135 from the GOA rows, and
PMID:32493727 was cached separately because UniProt cites it for blood-stage
expression, localization and miRNA-mediated repression.

`just deep-research-falcon PLAF7 DCX --fallback perplexity-lite` failed before
creating a provider file because only the `claude_code` deep-research provider
was available in this environment. This review therefore uses the cached full
text of both primary papers, the fetched UniProt record and current GO term
checks rather than a generated `DCX-deep-research-*` file.

## Functional evidence

PMID:32493727 found PfApicortin in ring, trophozoite, schizont and merozoite
blood stages and localized it by fixed-cell immunofluorescence to schizonts and
the apical end of merozoites. It colocalized with the glideosome marker MTIP in
mature schizonts. The same paper predicted miR-150 and miR-197 target sites in
P. falciparum and P. vivax apicortin transcripts and then used P. falciparum
3D7 to show that erythrocyte-loaded miR-150 and miR-197 mimics reduce
PfApicortin expression, parasite growth and second-cycle invasion, while
miR-197 lowers AMA1 secretion from merozoites.

PMID:33633135 defined the direct activity. Purified recombinant P. falciparum
apicortin bound P. falciparum alpha-tubulin-I and beta-tubulin in pulldown,
ELISA and SPR assays. In fixed parasites, PfApicortin colocalized with both
tubulins at the subpellicular region in trophozoites and schizonts and at the
merozoite apical end. In vitro, recombinant PfApicortin increased polymerization
of recombinant alpha-tubulin-I plus beta-tubulin; prebinding PfApicortin with
tamoxifen lowered that polymerization signal. The same paper showed that
parasites grown in miR-197-loaded erythrocytes have diffuse alpha-tubulin-I
staining instead of the clear microtubular surface structures seen in controls.

These two papers link PfApicortin repression or TMX treatment to impaired
growth, schizont progression, microneme secretion and invasion, but the current
review keeps those as downstream phenotypes. The most direct mechanism is
tubulin binding and support of microtubule assembly. No experiment identifies a
signal-transduction pathway, so the InterPro doublecortin-domain import should
be removed. That is deliberate divergence from the existing human `DCX` review,
where the same InterPro doublecortin-domain mapping is kept as non-core because
vertebrate DCX has separate RAC1-dependent signaling evidence.

The PMID:33633135 polymerization assay used refolded recombinant
E. coli-expressed Plasmodium alpha-tubulin-I and beta-tubulin and measured
turbidity at 340 nm. The assay is enough, together with the miR-197 parasite
staining phenotype, to support microtubule stabilizing activity and positive
regulation of microtubule polymerization, but the structural identity of the
polymerization products and the endogenous effector site need higher-resolution
follow-up.

## Orthologs and PANTHER/PAINT

No P. vivax or P. berghei apicortin wet-lab experiments were found. PMID:32493727
used P. vivax only in the in-silico miRNA hybridization screen, so this review
stays on the P. falciparum entry.

The Swiss-Prot P. falciparum entry `C0H4E4` has Pfam `PF03607` and InterPro
`IPR003533`/`IPR036572` doublecortin-domain cross-references but no PANTHER
cross-reference in the 2026-11-04 UniProt entry fetched for this review. A
2026-11-28 UniProt query for Plasmodium `PF03607` proteins found that the
P. vivax Sal-1 apicortin entry `A5K9I1` (`PVX_080360`) and the P. berghei ANKA
entry `A0A509AMB2` (`PBANKA_1232600`) are classified in PANTHER `PTHR23004:SF11`.
The immediate PAINT request is therefore a classification check: add the
P. falciparum reference-proteome apicortin to `PTHR23004:SF11`, or split a more
specific apicomplexan apicortin subfamily if the combined partial p25-alpha plus
doublecortin architecture warrants it. Once that branch is represented, the
P. falciparum experiments support PAINT review of alpha-tubulin binding,
beta-tubulin binding and positive regulation of microtubule polymerization on a
Plasmodium or apicomplexan apicortin node. As documented in the eukaryotic
pathogen zero-IBA diagnostic, the P. vivax and P. berghei reference proteomes do
not currently receive exported terminal IBA rows, so any new PAINT assertion
would still need the clade-level export issue fixed before it could reach those
orthologs.
