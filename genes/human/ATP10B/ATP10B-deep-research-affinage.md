---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP10B
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O94823
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 5
citation_count: 5
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP10B (human)

## Current model (mechanistic narrative)

ATP10B is a late endo-lysosomal P4-ATPase lipid flippase whose loss drives progressive dopaminergic neurodegeneration [PMID:32172343, PMID:40676227]. Its delivery from the endoplasmic reticulum to late endosomes/lysosomes depends on the obligatory subunit CDC50A; in the absence of CDC50A, ATP10B is retained in the ER [PMID:21914794, PMID:25947375]. At the lysosomal membrane the enzyme couples ATP hydrolysis to translocation of glucosylceramide and phosphatidylcholine from the exoplasmic (luminal) to the cytosolic leaflet, and under cellular stress this transport activity supports cellular phosphatidylcholine uptake in a lipid-specific manner [PMID:32172343, PMID:38086447]. Parkinson's-disease-associated ATP10B variants are catalytically inactive and fail to export glucosylceramide and phosphatidylcholine, producing lysosomal dysfunction and neuronal death [PMID:32172343, PMID:38086447]. Loss of ATP10B in rat substantia nigra neurons and in human iPSC-derived midbrain neurons causes dopaminergic neuron loss and lysosomal abnormalities, linking flippase activity to dopaminergic survival [PMID:40676227].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0008289 lipid binding, GO:0005215 transporter activity
- **localization:** GO:0005764 lysosome, GO:0005768 endosome, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** *(none)*
- **partners:** CDC50A
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | Medium | ATP10B (class 5 P4-ATPase) requires CDC50 proteins, primarily CDC50A, for exit from the endoplasmic reticulum and final subcellular localization to late endosomes; without CDC50A, ATP10B is retained in the ER. | PMID:21914794 | The Journal of biological chemistry |
| 2015 | Medium | ATP10B localizes to late endosomes and this localization requires interaction with CDC50A; loss of CDC50A causes ER retention of ATP10B. | PMID:25947375 | The Journal of biological chemistry |
| 2020 | High | ATP10B encodes a late endo-lysosomal lipid flippase that translocates glucosylceramide (GluCer) and phosphatidylcholine (PC) from the lysosomal exoplasmic to cytosolic membrane leaflet; PD-associated ATP10B mutants are catalytically inactive and fail to export GluCer and PC, leading to lysosomal dysfunction and cell death in cortical neurons. | PMID:32172343 | Acta neuropathologica |
| 2023 | Medium | ATP10B, co-expressed with its obligatory subunit CDC50A, stimulates cellular uptake of phosphatidylcholine (PC) specifically under cell stress (rotenone treatment); this uptake is transport-function-dependent and specific for PC (not sphingomyelin or phosphatidylethanolamine), and is impaired by disease-associated ATP10B variants. | PMID:38086447 | Biochimica et biophysica acta. Molecular cell research |
| 2025 | High | Loss of ATP10B in rat substantia nigra pars compacta neurons (viral vector-mediated knockdown) causes progressive dopaminergic neurodegeneration, parkinsonian motor deficits, loss of striatal dopaminergic terminals, decreased lysosomal numbers, and increased lysosomal volume; ATP10B knockout human iPSC-derived midbrain neurons show significant reduction in TH-positive dopaminergic neurons. | PMID:40676227 | Acta neuropathologica |

## Citations

- PMID:21914794
- PMID:25947375
- PMID:32172343
- PMID:38086447
- PMID:40676227
