# Anopheles gambiae FTS (AGAP010478, Q7PRH1)

The reviewed mosquito UniProt record identifies an FTS-subfamily protein with domain cd23814 and a missing E2 catalytic cysteine. The human AKTIP comparator carries the same domain and subfamily assignment. The PTHR24067 family review distinguishes catalytically active enzymes from noncatalytic E2-like regulators. The mosquito sequence has no experimental ubiquitin-transfer assignment. [Mosquito record](AGAP010478-uniprot.txt) · [Human record](../../human/AKTIP/AKTIP-uniprot.txt)

## Cargo adaptor

Human FTS and Hook copurify. “Through proteomic analysis of FTS complexes purified from human embryonic kidney 293T cells, we identified a new multiprotein complex, the FHF complex, containing FTS, members of the microtubule-binding Hook family of coiled-coil proteins (Hook1, Hook2, and Hook3), and a previously uncharacterized 107-kDa protein, FTS and Hook Interacting Protein (FHIP).” [PMID:18799622](https://pubmed.ncbi.nlm.nih.gov/18799622/)

The fly Rab5 affinity screen recovered the Hook, FTS and FHIP homologs from S2 cells. The authors used the historical protein name Cbx for the FTS hit. “These include UHRF1BP1 (CG34126 in Drosophila), Hook, and its binding partners AKTIP (Cbx) and FAM160A2 (CG3558) (Otto et al., 2010, Xu et al., 2008).” [PMID:25453831](https://pubmed.ncbi.nlm.nih.gov/25453831/)

Human reconstitution supports a role in motor-driven transport. “We identify and characterize the different human FHF complexes using proximity-dependent biotinylation, MS, and immunoprecipitations, and show in single-molecule motility assays using purified components that moving dynein/dynactin complexes associate with different FHF complexes.” The mosquito module identifies the other predicted subunits as Hook (AGAP008854) and FHIP (AGAP011705). The native cargo in Anopheles is unknown. [PMID:34882091](https://pubmed.ncbi.nlm.nih.gov/34882091/) · [Mosquito FHF module](../../../modules/mosquito_fhf_cargo_adaptor.yaml)

The human structure identifies the physical connection across the adaptor. “Our 3.2 Å reconstruction of full-length FTS and FHIP1B in complex with a C-terminal HOOK3 fragment (residues 571–718) allowed an atomic model to be built for each subunit (Fig. 3a,b, Table 1 and Extended Data Figs. 2b and 3).” The authors resolve a Hook contact on FTS and describe the adjoining FTS loop. “This helix is situated within a long loop (FTS ‘belt’) that wraps around HOOK3 before docking into at the midzone of FHIP1B (Fig. 3b and Extended Data Fig. 3h,i).” [PMID:39747486](https://pubmed.ncbi.nlm.nih.gov/39747486/)

## Chromosome ends

The fly genetic and binding experiments concern CG10536 (pendolino). “Collectively, these results provide strong evidence that Peo directly binds HOAP; in addition, they suggest that Peo directly interacts with Moi and Ver.” The mutant telomere fusions are compatible with defective replication, a separate capping role, or both. The classical male-sterility phenotype should not be carried over from the historical gene name. “However, CG10536 does not correspond to ms(2)46C/cbx.” [PMID:26110638](https://pubmed.ncbi.nlm.nih.gov/26110638/)

Human AKTIP provides an independent comparison for chromosome-end maintenance. “Consistent with these results, AKTIP interacts with telomeric DNA and binds the shelterin components TRF1 and TRF2 both in vivo and in vitro.” The generic maintenance process transfers more readily than the mammalian binding partners. [PMID:26110528](https://pubmed.ncbi.nlm.nih.gov/26110528/)

Human AKTIP also acts at the midbody. “Our data altogether reveal that AKTIP is a component of the ESCRT I module and functions in the recruitment of ESCRT III components required for abscission.” I found no mosquito or fly FTS evidence for that particular ESCRT interaction and leave it as a human observation. [PMID:34449766](https://pubmed.ncbi.nlm.nih.gov/34449766/)

## PANTHER and coverage

The release 19 tree places the Anopheles, fly Peo and fly CG16894 leaves at PTN001529168, PTN000630793 and PTN000630792. Their mosquito–fly split is PTN004659556. The two fly genes diverged at duplication PTN004659557 below it. Peo is therefore one of two fly co-orthologs. The human FTS donor sits in a different tree at PTN002545715. To regenerate the observations, run `uv run python genes/ANOGA/AGAP010478/AGAP010478-bioinformatics/placement.py` from the repository root with the PANTHER 19 release database installed. [Tree observations](AGAP010478-bioinformatics/placement.txt) · [Reproduction script](AGAP010478-bioinformatics/placement.py)

The 5 August 2026 ANOGA UniProt GAF contains 72,788 data rows including 28,585 IBA rows. Neither Q7PRH1 nor AGAP010478 appears in that export. [GO release GAF](https://release.geneontology.org/2026-08-05/annotations/gaf/ANOGA-uniprot.gaf.gz)

Candidate PAINT request: inspect the absence of a Q7PRH1 cytoplasm IBA despite the root IBD at PTN002783474. Anopheles is a PAINT reference taxon and Q7PRH1 is a terminal leaf. None of the four proposed terms has an IBD on the mosquito lineage. Evaluate a new FHF membership gain at PTN004659556 with attention to the uncharacterized fly paralog. The broad cytoplasm location is already entailed by FHF complex membership. [Family gains](../../../interpro/panther/PTHR24067/PTHR24067-paint.tsv) · [Project diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

## Search and annotation checks

Europe PMC title/abstract searches on 27 December 2026 for `AGAP010478 OR Q7PRH1` and for `"Anopheles gambiae" AND (AKTIP OR pendolino OR crossbronx OR "fused toes")` each returned zero records. The UniProt-linked mosquito genome paper is sequence provenance. The primary fly and human experiments above were checked in their cached full texts. Falcon and Perplexity were unavailable.

QuickGO returned zero rows for UniProtKB:Q7PRH1 on that date. Among human AKTIP, HOOK3, FHIP1B, fly Peo and CG16894, exact GO:0070695 was positive on the three human subunits. Human AKTIP carries the narrower GO:0098840 by NAS. Exact GO:0010970 and GO:0060090 were absent on these comparators, with positive controls KIF1B and AKAP9 respectively. Peo and AKTIP lack exact GO:0000723, which TERF2 carries by IDA and IMP. The four ISS proposals use primary experimental observations.

GO:0070695 designates a protein complex. GO:0060090 describes a linking activity to which this subunit contributes. GO:0010970 is a microtubule-based transport process, and GO:0000723 concerns chromosome-end maintenance. These terms describe distinct assertions. No model for Q7PRH1 or AGAP010478 was found in the repository GO-CAM index.
