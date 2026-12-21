# Human SARAF

## Calcium channel regulation

Palty and colleagues combined electrophysiology, imaging and biochemical assays to identify an ER membrane protein that associates with STIM and facilitates slow calcium-dependent inactivation of store-operated calcium entry. The original abstract establishes the inhibitory phase. Zomot and colleagues subsequently observed reduced early channel activation in SARAF-deficient cells. After store depletion, SARAF facilitates a conformational change in STIM1 and its coupling to Orai1. As intracellular calcium rises, SARAF and the STIM1 inactivation domain promote slow inactivation. These experiments support a single, bidirectional channel regulatory function. [Palty et al., 2012](https://pubmed.ncbi.nlm.nih.gov/22464749/) · [Zomot et al., 2021](https://pubmed.ncbi.nlm.nih.gov/34705029/)

SARAF co-immunoprecipitates with STIM1. EFHB depletion changes the timing of their dissociation. This supports a regulatory interaction, without assigning calcium sensing to SARAF itself. A separate study detected SARAF in the plasma membrane of SH-SY5Y cells and demonstrated modulation of store-independent arachidonate-regulated channels there. This observation is distinct from recruitment of ER-resident SARAF to ER–plasma membrane junctions. [Albarran et al., 2018](https://pubmed.ncbi.nlm.nih.gov/30481768/) · [Albarran et al., 2016](https://pubmed.ncbi.nlm.nih.gov/26817842/)

## ITCH association

The IntAct pair search returned a BioPlex 2.0 entry and a BioPlex 3.0 entry. Affinity isolation can recover a co-complex. Independent work found that coexpression of ITCH increases SARAF ubiquitination, consistent with capture of an E3 and its substrate. This supports naming the ligase partner without assigning ubiquitin transfer or ligase regulation to SARAF. [BioPlex 2.0](https://pubmed.ncbi.nlm.nih.gov/28514442/) · [BioPlex 3.0](https://pubmed.ncbi.nlm.nih.gov/33961781/) · [Multimodal cell maps](https://pubmed.ncbi.nlm.nih.gov/40205054/) · [SARAF ubiquitination](https://pubmed.ncbi.nlm.nih.gov/32878247/)

The lines below reproduce the two accessions, publication identifiers, interaction type and interaction identifiers from the IntAct MITAB results for Q96BY9 and Q96J02, retrieved on 2026-12-20. [IntAct pair query](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier%3AQ96BY9%20AND%20identifier%3AQ96J02?format=tab25)

    uniprotkb:Q96BY9 | uniprotkb:Q96J02 | pubmed:28514442|doi:10.1038/nature22366|imex:IM-25778 | psi-mi:"MI:0914"(association) | intact:EBI-21898283|imex:IM-25778-7085
    uniprotkb:Q96BY9 | uniprotkb:Q96J02 | pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011 | psi-mi:"MI:0915"(physical association) | intact:EBI-54798973|imex:IM-29278-17123

Schaffer et al. link their U2OS affinity-purification interaction network from the study data page. Its deposited CX network records edge 617248 from node 563266 (SARAF) to node 564678 (ITCH). The verbatim edge name is reproduced below. The assay supports co-purification and leaves direct molecular contact unresolved. [U2OS biophysical interactions, study data](https://musicmaps.ai/u2os-cellmap-data/) · [U2OS AP-MS network, NDEx](https://www.ndexbio.org/viewer/networks/95bc75d5-d1d1-11ee-8a40-005056ae23aa)

    SARAF (interacts with) ITCH

## Localization and family scope

The Human Protein Atlas SARAF record (ENSG00000133872, accessed 2026-12-20) reports the following immunofluorescence fields. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000133872.json)

    "Gene": "SARAF"
    "Reliability (IF)": "Supported"
    "Subcellular main location": ["Endoplasmic reticulum"]

The reviewed Dictyostelium discoideum homolog Q54P59 has a predicted signal peptide and a transmembrane segment. The ER location carries similarity evidence. These features support membrane insertion, while the compartment in amoebae still needs independent localization. The human seed supplies both PAINT assertions at the Unikonts node. [Dictyostelium UniProt record](https://rest.uniprot.org/uniprotkb/Q54P59.txt)

    CC   -!- SUBCELLULAR LOCATION: Endoplasmic reticulum membrane {ECO:0000250};
    FT   TRANSMEM        158..178

Primary studies were examined manually. The Perplexity research provider was unavailable.

PMID:32878247 reports calcium-dependent ALG-2 binding to SARAF and suppression of its ubiquitination in transfected cells. The BioPlex association cited in its introduction is the same screen as the underlying association rows. PMID:22464749 assigns a regulatory role to the luminal domain, while PMID:34705029 describes the cytosol-facing domain in slow inactivation through STIM1. These results distinguish a role in regulation from the physical site of STIM1 engagement.
