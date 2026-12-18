# CpTK in *Cryptosporidium parvum* Iowa II

## Reaction and locus

The Iowa II locus cgd5_4440 encodes the TK1-family protein Q5CQ21 (RefSeq XP_625605.1). UniProt flags the 202-residue sequence as a fragment derived from a preliminary genome record. Sun et al. characterized the *C. parvum* enzyme, measuring ATP-dependent formation of dTMP from thymidine. Table 1 also shows comparable catalytic efficiencies for thymidine and 2′-deoxyuridine. The latter result establishes a second substrate in vitro. The relative flux through the two reactions in the parasite is unknown. The paper reports a trimer in solution. [Iowa II locus](https://www.ncbi.nlm.nih.gov/gene/3372560) · [UniProt](https://www.uniprot.org/uniprotkb/Q5CQ21/entry) · [Sun et al., Results and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2871459/)

Phosphorylation of preformed thymidine salvages dTMP. Thymidylate synthase provides a separate route to the same product. The existing pyrimidine salvage module assigns CpTK to its thymidine kinase step. The activity supports a dTMP salvage annotation. The broad designation “thymidine metabolic process” also names the substrate that CpTK consumes. In GO, dTMP salvage descends from deoxyribonucleoside monophosphate biosynthesis. Thymidine metabolism lies on a separate branch. [Pathway reconstruction](https://pubmed.ncbi.nlm.nih.gov/14973196/) · [Pyrimidine salvage module](../../../modules/pyrimidine_salvage.yaml) · [GO hierarchy for dTMP salvage](https://www.ebi.ac.uk/QuickGO/term/GO:0036198)

## PAINT scope and localization

In PANTHER 20, PTN000154158 is the PTHR11441 root. The TreeGrafter node PTN001688351 is a Gammaproteobacteria node immediately below PTN000154208 (Eubacteria). The family review records family-wide gains for thymidine kinase activity and dTMP salvage at the root. The Iowa II protein has an SF0 assignment and its enzyme activity independently agrees with both gains. Q5CQ21 lacks a PAINT reference leaf. If Iowa II gains coverage, GO:0004797 and GO:0036198 at PTN000154158 are candidates for propagation. [Family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11441) · [Family review](../../../interpro/panther/PTHR11441/PTHR11441-review.yaml) · [Taxon coverage audit](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

The cytosol gain at PTN000154208 rests on *E. coli* Tdk. The reported proteobacterial ancestry of CpTK explains why TreeGrafter placed the sequence on this branch. Bacterial ancestry supports comparison of enzyme chemistry, while the cellular destination of a transferred protein depends on its eukaryotic host. The published *C. parvum* biochemical assays used purified enzyme. A search for CpTK, Q5CQ21 and cgd5_4440 with cytosol, localization and subcellular found no measurement of the endogenous protein’s location. Cytosol remains plausible. [PAINT assertions](../../../interpro/panther/PTHR11441/PTHR11441-paint.tsv) · [Striepen et al.](https://pubmed.ncbi.nlm.nih.gov/14973196/) · [Sun et al.](https://pubmed.ncbi.nlm.nih.gov/20231284/)

## Literature search

I searched by CpTK, Q5CQ21, cgd5_4440 and *Cryptosporidium* thymidine kinase and checked the two primary studies cited above. The Falcon and Perplexity Lite research providers were unavailable on 2026-12-18.

The scoped public fetch of PMID 20231284 on 2026-12-18 returned an abstract. PMC restricted XML access and the HTML fallback returned HTTP 403. The structured Table 1 verification request remains open. [Sun et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2871459/)
