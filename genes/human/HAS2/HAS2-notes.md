# HAS2 manual review notes

Provider-generated deep research was not available in this checkout: the configured
research stack exposed only `claude_code`, while the Falcon and Perplexity fallbacks
failed. I completed this review from the fetched GOA and UniProt records, Reactome's
HAS1/HAS2/HAS3 hyaluronan-polymerization event, the local PTHR22913 PAINT slice, and
the cached primary publications.

## Core activity and localization

HAS2 is a plasma-membrane hyaluronan synthase that polymerizes UDP-GlcA and
UDP-GlcNAc into high-molecular-mass HA. The human HAS2 cDNA cloning paper
showed increased HA production after transfection `[PMID:8798477]`; later
biochemical work compared all three human HAS paralogs and showed that HAS2
activity depends on UDP-sugar availability `[PMID:23303191]`. Reactome also
curates HAS1, HAS2 and HAS3 as the human integral membrane enzymes that
polymerize and export HA `[Reactome:R-HSA-2160851]`.

HAS2 is regulated by oligomerization and post-translational modification.
Karousou et al. showed Flag/6myc-HAS2 homodimers and HAS2-HAS3 heterodimers
and that Lys190 ubiquitination is needed for HAS2 enzymatic activity
`[PMID:20507985]`. AMPK phosphorylation at Thr110 inhibits HAS2 enzymatic
activity `[PMID:21228273]`, O-GlcNAcylation at Ser221 increases activity and
stability `[PMID:22887999]`, and Thr328 phosphorylation is essential for HAS2
activity `[PMID:32993960]`.

## Trafficking and stimulus responses

The 2019 trafficking study assayed transfected HAS2 in COS-1 cells and described
movement from ER through Golgi to the plasma membrane, then back to endosomes and
lysosomes or out into extracellular vesicles `[PMID:30394292]`. I kept the Golgi,
lysosome, vesicle and extracellular-vesicle rows as non-core and marked the ER
membrane rows as over-annotated because the visible evidence shows a trafficking
intermediate for transfected HAS2, not a native ER-resident activity site.

Full-text `PMID:20522558` supports the IL-1 and TNF response rows through an
endothelial-cell assay in which proinflammatory cytokines induced HAS2 mRNA and
HA synthesis through NF-kappaB, and HAS2 siRNA abrogated HA synthesis and U937
adhesion. That paper supports endothelial monocyte adhesion, not
monocyte-monocyte aggregation, so the `GO:1900625` row was marked
over-annotated. The cached shear-stress and breast-cancer abstracts support
HAS2-specific non-core stimulus/migration contexts `[PMID:21551265]`
`[PMID:22016393]`.
