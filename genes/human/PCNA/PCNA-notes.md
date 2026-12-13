# PCNA notes

## Manual research notes

- Automated deep research was attempted with the configured Perplexity providers on 2026-12-08, but neither `perplexity` nor `perplexity-lite` was available in this checkout. This manual notes file records the same synthesis step from the seeded UniProt, GOA, PAINT, Reactome, HPA and cached PubMed evidence.
- Core molecular function: PCNA is the eukaryotic DNA sliding clamp, a homotrimeric ring that encircles duplex DNA and gives DNA polymerases a tethering/processivity platform during replication and DNA repair. PMID:24939902 summarizes the mechanism as: "The proliferating cell nuclear antigen (PCNA) is a homotrimeric protein arranged to form a circular ring-shaped structure which may encircle deoxyribonucleic acid (DNA) (1,2), thereby acting as a molecular platform for DNA replication and repair enzymes (3)."
- DNA-damage tolerance and translesion synthesis are direct PCNA functions rather than generic stress-response phenotypes. Monoubiquitinated PCNA recruits specialized TLS polymerases, while K63-polyubiquitinated PCNA recruits template-switching machinery; PARP10/ARTD10, HLTF/SHPRH and many other proteins act through the same modified clamp.
- Mismatch repair is supported by direct human biochemical evidence: PMID:11005803 reports PCNA binding by human MSH3 and MSH6 PCNA-interacting motifs and inhibition of human cell-extract mismatch repair by human MSH3/MSH6 PCNA-binding peptides. The PCNA row to `GO:0000701` from the same PMID is not justified because the paper assayed MutS-homolog recruitment, not a PCNA glycosylase activity.
- Reactome repeatedly annotates PCNA in `GO:0005654` nucleoplasm because its human DNA-replication, BER, TLS and Fanconi-anemia events are modeled in that compartment. The local `reactome/*.md` summaries often omit nested PCNA-containing complexes, so `PCNA-reactome-events.yaml` records the Reactome ContentService compartment and PCNA participation for each PCNA Reactome event used in the seeded GOA rows.
- HPA nucleoplasm evidence: HPA v26 PCNA subcellular page (https://www.proteinatlas.org/ENSG00000132646-PCNA/subcellular) reports PCNA as localized to the nucleoplasm with enhanced reliability.

## PAINT and family notes

- `PTHR11352` is the proliferating cell nuclear antigen family in PANTHER 19.0. The checked InterPro metadata endpoint returned 404 for this legacy PANTHER accession, but InterPro's reviewed-protein endpoint still returned 110 reviewed proteins for `PTHR11352`; those were converted to `PTHR11352-entries.csv` with the repository's InterPro CSV writer.
- PAINT places `GO:0030337` DNA polymerase processivity factor activity and `GO:0006272` leading strand elongation at the Archaeal/Eukaryotic family root `PTN000143422`, and places `GO:0043626` PCNA complex, `GO:0006298` mismatch repair and `GO:0019985` translesion synthesis at the eukaryotic node `PTN000143427`.
- `just paint-losses human PCNA` reported no IRD or IKR loss on the human PCNA lineage.
