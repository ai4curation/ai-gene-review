# MT-ND5 notes

## Literature work

Deep research was not run for this gene; the literature was assembled from the cached
GOA references, the UniProt record and mammalian Complex I structure papers,
retrieved through the PubMed MCP and cached with `just fetch-pmid`.

## Function

- MT-ND5 encodes a core subunit of Complex I [source: file:human/MT-ND5/MT-ND5-uniprot.txt "Core subunit of the mitochondrial membrane respiratory chain"].
- The membrane arm includes "three homologous antiporter-like subunits (ALS), ND2/NuoN, ND4/NuoM and ND5/NuoL, containing 14 conserved transmembrane helices (TM) each" [PMID:36920092]. The proposed mechanism ends in "proton expulsion from the distal antiporter-like subunit" [PMID:36920092].
- Each of the four pumping units has "a proton-uptake and a proton-exit half-channel" [PMID:32747785].
- Human cell lines lacking ND5 lose membrane association of the 24 kDa subunit [source: PMID:15250827 "However, in cells lacking ND4 or ND5, very low amounts of 24 kDa subunit were found associated with the membranes"], and the ND subunits "are essential for NADH:ubiquinone oxidoreductase activity" [PMID:15250827].

## Curation decisions

- The core MF is proton transmembrane transporter activity (GO:0015078), added as NEW (ISS), with contributes_to GO:0008137. The core BP is GO:0006120, plus GO:0015990 (accepted IBA).
- The `enables` GO:0008137 rows are MODIFY, to contributes_to.
- GO:0042773 (IEA, InterPro) is MODIFY to GO:0006120.
- Response to hypoxia and response to hydrogen peroxide are Ensembl projections from rat, marked over-annotated.

## Disease context

m.13513G>A in MT-ND5 is the commonest MT-ND variant in MELAS/Leigh overlap (dismech
MELAS_Syndrome, PMID:34025555). The dismech node "Complex I structural subunit defect"
binds GO:0008137 DECREASED, which matches the contributes_to core function.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-15)
- Generated `MT-ND5-phylo.yaml`: `human/MT-ND5` (`PTN002533821`, `PTHR42829:SF2`, 603 aa) sits 24 steps below family-root `PTN000511978` (`SPECIATION` at `LUCA`, 179 leaves in 97 species across `SF2` and `SF1`) across 1 duplication and 1 horizontal-transfer node (`PTN005131320`, path length 4.337), and 19 speciation steps below `PTN000511979` (`SPECIATION` at `Eukaryota` mitochondrial ND5 clade, 83 leaves, 0 duplications, path length 2.92).
- `GO:0015990` (`electron transport coupled proton transport`, `ACCEPT`, `NO_FAILURE_CORE` at `PTN000511978`): sole resolved seed `UniProtKB:P33607` (`ECOLI NuoL`, ortholog across endosymbiotic horizontal-transfer node `PTN005131320`, joining at Proteobacteria speciation node `PTN000511877`, tree distance 4.069, 30% identity over 565 aligned cols, 94% target coverage). `PTHR42829-review.yaml` notes `PTN000511978` is `UNRESOLVED` for the 6-leaf `SF1` (`DabB`) inorganic-carbon-transporter subfamily, while `GO:0015990` holds across `SF2` including `MT-ND5`.
- `GO:0045271` (`respiratory chain complex I`, `ACCEPT`, `NO_FAILURE_CORE` at `PTN000511979`): 5/5 seeds resolved across 2/2 branches, including `MT-ND5` itself (`UniProtKB:P03915`, `SELF`), 1:1 orthologs `MGI:MGI:102496` (`MOUSE Mtnd5`, 63% identity over 567 cols, 94% target coverage) and `FB:FBgn0013684` (`DROME ND5`, 34% identity), and orthologs across later duplications `UniProtKB:P03920` (`BOVIN MT-ND5`, 70% identity) and `UniProtKB:P29388` (`ARATH` mitochondrial `ND5`, 34% identity); `PTN000511979` is `SOUND` in `PTHR42829-review.yaml`.
