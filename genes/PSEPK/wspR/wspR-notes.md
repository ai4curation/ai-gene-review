# wspR notes

- `wspR` in KT2440 corresponds to locus `PP_4959` / UniProt `Q88D68`, a REC-PAS-GGDEF-EAL response regulator-like protein predicted in UniProt as a diguanylate cyclase with Mg2+ cofactor and no transmembrane segment.

- The KT2440 Wsp operon is a seven-gene surface-response module whose output affects the planktonic-to-sessile switch. The 2020 KT2440 study states that the wsp cluster "regulates cyclic di-GMP (cdGMP) levels upon surface contact" and that "the key components include WspR, a protein that harbours the domain for producing cdGMP, and WspF, which controls its activity." [source: PMID:32519402 "regulates cyclic di-GMP (cdGMP) levels upon surface contact... the key components include WspR, a protein that harbours the domain for producing cdGMP, and WspF, which controls its activity"]

- Wsp signaling promotes biofilm-associated lifestyles in KT2440. The 2022 study reports that the Wsp system "regulated K1-T6SS expression via synthesizing the second messenger cyclic di-GMP" and that "Wsp system promoted biofilm formation largely in a FleQ/FleN-dependent manner." [source: PMID:35178858 "regulated K1-T6SS expression via synthesizing the second messenger cyclic di-GMP... Wsp system promoted biofilm formation largely in a FleQ/FleN-dependent manner"]

- Under tetracycline stress, WspR is one of several c-di-GMP enzymes affecting biofilm, but the most prominent one in the tested conditions. The 2025 KT2440 paper states: "Among them, the diguanylate cyclase WspR displayed the most significant effect on c-di-GMP level and biofilm formation." [source: PMID:39589111 "Among them, the diguanylate cyclase WspR displayed the most significant effect on c-di-GMP level and biofilm formation"]

- Structural/biochemical work on WspR orthologs supports direct c-di-GMP synthesis plus feedback inhibition by product binding. PMID:18366254 reports the "crystal structure of the diguanylate cyclase WspR... bound to c-di-GMP at an inhibitory site" and that WspR changes oligomeric state during feedback regulation. [source: PMID:18366254 "crystal structure of the diguanylate cyclase WspR... bound to c-di-GMP at an inhibitory site... modulation of its activity through oligomerization"]

- Current GOA for `Q88D68` is clearly under-specific/over-broad: generic catalytic activity, generic phosphorelay participation, generic regulation of transcription, and plasma membrane localization. Likely curation direction:
  - `GO:0003824 catalytic activity` -> modify to `GO:0052621 diguanylate cyclase activity`
  - `GO:0000160 phosphorelay signal transduction system` -> keep
  - `GO:0006355 regulation of DNA-templated transcription` -> over-annotation; downstream phenotype is indirect via c-di-GMP and FleQ/FleN
  - `GO:0005886 plasma membrane` -> remove; WspR itself is not membrane-spanning

## 2026-07-19 evidence reconciliation

- Retained the review's `ISS`/`IMP` evidence coding. For `GO:0090606 single-species surface biofilm formation`, PMID:39589111 is the more specific original reference because it directly compares the KT2440 `delta-wspR` mutant with wild type. [source: PMID:39589111 "Besides, the biofilm formation of ΔwspR was the lowest among the tested strains, with the average biomass of ΔwspR being approximately 1/3 of that of WT"] (Tetracycline induces wsp operon expression to promote biofilm formation in Pseudomonas putida)

## 2026-12-25: re-review of REMOVE actions

- `GO:0005886 plasma membrane` (IEA, UniProtKB-SubCell) stays REMOVE. The row had neither a reason nor a quote, so both were written. The location on the record has an association rule as its only evidence [source: file:PSEPK/wspR/wspR-uniprot.txt "SUBCELLULAR LOCATION: Cell inner membrane"], and that line is not quoted in the review because an unvetted prediction is not support. What argues against the location is the architecture: four domains [source: file:PSEPK/wspR/wspR-uniprot.txt "DOMAIN 16..133 /note= ... Response regulatory"] [source: file:PSEPK/wspR/wspR-uniprot.txt "DOMAIN 152..223 /note= ... PAS"] [source: file:PSEPK/wspR/wspR-uniprot.txt "DOMAIN 308..441 /note= ... GGDEF"] [source: file:PSEPK/wspR/wspR-uniprot.txt "DOMAIN 450..704 /note= ... EAL"] and no TRANSMEM, SIGNAL or LIPID feature in the 708 residues.
- A question for whoever revisits this review, outside the scope of this pass: Q88D68 is PP_4959 [source: file:PSEPK/wspR/wspR-uniprot.txt "OrderedLocusNames=PP_4959"], a receiver-PAS-GGDEF-EAL protein. That is the architecture the literature gives for Rup4959 of KT2440 [source: PMID:27489550 "analysis of Rup4959 showed that this protein is a multidomain response regulator with a REC-PAS-GGDEF-EAL architecture"], so the folder symbol wspR may not be the right name for this protein. Rup4959 is named here as a candidate; the identity was not checked beyond the locus number and the architecture, and nothing was changed for it.
