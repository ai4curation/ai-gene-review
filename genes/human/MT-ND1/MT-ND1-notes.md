# MT-ND1 notes

## Literature work

Deep research was not run for this gene; the literature was assembled from the cached
GOA references, the UniProt record and four mammalian Complex I structure papers,
retrieved through the PubMed MCP and cached with `just fetch-pmid`.

## Function

- MT-ND1 encodes a core subunit of Complex I [source: file:human/MT-ND1/MT-ND1-uniprot.txt "Core subunit of the mitochondrial membrane respiratory chain"].
- ND1 forms part of the ubiquinone channel. The Q10 isoprenoid chain runs "along the NDUFS2-NDUFS7 then ND1-NDUFS7 interfaces to exit from ND1" [PMID:35589726], and ubiquinone "is thought to worm its way up a channel at the hydrophilic/hydrophobic domain interface of the NDUFS2, NDUFS7, ND1 and ND3 subunits" [PMID:32747785].
- ND1 also contributes to the E-channel proton path: ND3, ND6 and ND4L "form, together with part of ND1, the E-channel containing key glutamates" [PMID:36920092].
- Patient cells: "The ND1/3460 mutation exhibits 80% reduction in rotenone-sensitive and ubiquinone-dependent electron transfer activity" [PMID:1959619].
- Assembly: "We conclude that the loss of ND1 stalls complex I assembly during the early stages of its biogenesis" [PMID:26929434].

## Curation decisions

- The core MF is ubiquinone binding (GO:0048039), added as NEW (ISS from mammalian structures), with contributes_to NADH dehydrogenase (ubiquinone) activity (GO:0008137).
- The `enables` GO:0008137 rows are MODIFY: they keep the term but should use contributes_to. The holoenzyme activity needs the peripheral-arm FMN and Fe-S subunits.
- Complex I assembly is kept as non-core. ND1 is a building block that the assembly pathway incorporates, not an assembly factor.
- The three protein binding IPIs (NAMPT, PARK7, MAP1S) are REMOVE as uninformative.

## Disease context

MT-ND1 variants cause LHON (m.3460G>A) and are reported in MELAS (UniProt disease lines).
dismech `MELAS_Syndrome` binds ND1 on the node "Complex I structural subunit defect" with
GO:0008137 DECREASED. That is consistent with the contributes_to core function here.

## 2026-12-15 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `MT-ND1-phylo.yaml` (`PANTHER:PTHR11432`, 175 leaves across 97 species; `MT-ND1` / `UniProtKB:P03886` at leaf `PTN002478973` in `PTHR11432:SF3`, 22 steps below LUCA family root `PTN000153359` across endosymbiotic horizontal transfer `PTN008968071` and 19 steps below Eukaryota speciation node `PTN000153361` across 0 duplications, path lengths 2.611 / 2.031).
- Added structured `propagation_review` and verbatim `MT-ND1-phylo.yaml` quotes (cross-referencing `interpro/panther/PTHR11432/PTHR11432-review.yaml`) on all 3 GOA `IBA` rows:
  - `GO:0003954` (`NADH dehydrogenase activity`, `contributes_to`, LUCA root `PTN000153359`, single bacterial seed `UniProtKB:P0AFD4` *E. coli* `nuoH` at `PTN000893184`, 5 steps below LUCA root, 38% identity over 299 aligned columns spanning 94% of `MT-ND1`): `ACCEPT` (`NO_FAILURE_CORE`; plastid `NdhA` pruning in `PTHR11432-review.yaml` does not affect mitochondrial `MT-ND1`).
  - `GO:0009060` (`aerobic respiration`, LUCA root `PTN000153359`, 3 seeds: self `UniProtKB:P03886`, fly 1:1 ortholog `FB:FBgn0013679` at 51% identity, and *E. coli* `UniProtKB:P0AFD4` at 38% identity): `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`).
  - `GO:0045271` (`respiratory chain complex I`, Eukaryota speciation node `PTN000153361`, 5 eukaryotic seeds: self `UniProtKB:P03886`, mouse `MGI:MGI:101787` at 80% identity, bovine `UniProtKB:P03887` at 79% identity, fly `FB:FBgn0013679` at 51% identity, and plant mitochondrial `UniProtKB:P92558` `NAD1` at 47% identity): `ACCEPT` (`NO_FAILURE_CORE`; `SOUND` in `PTHR11432-review.yaml`).
