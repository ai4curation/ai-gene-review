# TFEB manual review notes

Seed: human TFEB in PTHR45776, MiT/TFE transcription factor. MITF is already reviewed on main; this PR reviews TFEB with TFE3 and TFEC.

## Core biology

- TFEB is a MiT/TFE bHLH-leucine zipper DNA-binding transcription factor. The early CLEAR-network paper identified TFEB as the regulator of coordinated lysosomal genes; in its abstract, TFEB overexpression induced lysosomal biogenesis and increased degradation of glycosaminoglycans and mutant huntingtin "A gene network regulating lysosomal biogenesis and function" (PMID:19556463).
- TFEB also coordinates autophagy with lysosomal gene expression. Settembre et al. reported that TFEB drove expression of lysosomal and autophagy genes, that TFEB overexpression increased LC3-positive autophagosomes and autophagolysosomes, and that TFEB silencing decreased LC3-II under both basal and starved conditions "TFEB links autophagy to lysosomal biogenesis" (PMID:21617040).
- TFEB is nutrient regulated. mTORC1 phosphorylates TFEB on the lysosomal surface under nutrient-replete conditions, retaining it in the cytosol; amino-acid starvation, mTOR catalytic inhibition, and lysosomal stress drive TFEB to the nucleus "A lysosome-to-nucleus signalling mechanism senses and regulates the lysosome via mTOR and TFEB" (PMID:22343943) "The transcription factor TFEB links mTORC1 signaling to transcriptional control of lysosome homeostasis" (PMID:22692423).
- The Rag GTPase branch recruits TFEB to the lysosomal membrane for phosphorylation by mTORC1, and TFEB's cytosolic retention depends on phosphorylation-dependent 14-3-3 binding. This localization is regulatory, not the site of TFEB's DNA-binding transcriptional activity.
- Peripheral but real TFEB outputs include starvation-induced lysosome repositioning through TMEM55B/JIP4 and antibacterial lysosomal induction downstream of itaconate and pathogen-responsive regulators. These are kept as non-core when the term is at the right level.

## Row-level policy notes

- Generic `GO:0005515 protein binding` IPI rows are removed unless they can be refined to an informative binding activity; the existing TFEB rows are SUMO1, MITF, 14-3-3, Ragulator/RagC, ACSS2, and interactome-screen pairs, not standalone TFEB activities.
- MITF and 14-3-3/YWHA generic binding rows can be refined: the MITF rows are better captured as `GO:0046982 protein heterodimerization activity`, while P62258/YWHAE rows are better captured as `GO:0071889 14-3-3 protein binding`.
- The `GO:0019899 enzyme binding` MTOR rows are better represented as `GO:0019901 protein kinase binding`; the TFEB-mTORC1 physical interaction is regulatory and non-core.
- `GO:0003700 DNA-binding transcription factor activity`, `GO:0000976 transcription cis-regulatory region binding`, and generic transcription-process terms are true but too broad once the Pol-II sequence-specific DNA-binding activator terms are retained.
- Cached TFEB GO-CAMs model lysosome organization and the MTORC1/calcineurin/FNIP1 regulatory branches with the generic `GO:0003700` molecular activity. This GAF review keeps those GO-CAM processes as core but refines direct paper-backed `GO:0003700` rows to `GO:0001228` when the row's own evidence supports RNA-polymerase-II-specific transcriptional activation.
