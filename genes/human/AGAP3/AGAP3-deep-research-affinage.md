---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/AGAP3
affinage_run_date: 2026-06-09T22:02:42
uniprot_accession: Q96P47
self_evaluation_pairwise: win
n_discoveries: 10
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for AGAP3 (human)

## Current model (mechanistic narrative)

AGAP3 is a multi-domain signaling protein that links glutamate receptor activation to downstream small-GTPase and transcriptional outputs in neurons. At excitatory synapses it is a component of the NMDA receptor complex, where it couples receptor activation to Ras/ERK and Arf6 signaling and is required to drive AMPA receptor trafficking during chemically induced LTP [PMID:23904596]. A short splice variant, CRAG, carries intrinsic GTPase activity and acts in the nucleus: through its nuclear localization signal and SUMO-interacting motifs it localizes to PML bodies, binds the SRF co-activator ELK1, and activates SRF-dependent c-Fos/AP-1 transcription, an activity absent from the full-length protein [PMID:21832068, PMID:31882856]. Consistent with this transcriptional role, CRAG/Centaurin-γ3 knockout mice show blunted kainic acid-induced hippocampal c-fos induction, and forebrain-specific deletion produces an immature dentate gyrus phenotype with hyperactivity, establishing CRAG as required for dentate gyrus granule cell maturation in vivo [PMID:31882856, PMID:33811862]. AGAP3 expression is post-transcriptionally controlled by the nuclear speckle splicing factor SRRM2, whose loss causes AGAP3 mis-splicing and protein elevation in both mouse and human iPSC-derived neurons [PMID:42189682]. As a recurrent oncogenic event, AGAP3 serves as a 5' fusion partner to BRAF, where it displaces the auto-inhibitory N-terminal region of BRAF to generate a constitutively active kinase that drives MAPK signaling and confers resistance to BRAF and EGFR inhibitors [PMID:31911540, PMID:28539463].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003924 GTPase activity, GO:0140110 transcription regulator activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005634 nucleus, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-112316 Neuronal System, R-HSA-74160 Gene expression (Transcription)
- **partners:** ELK1, CLASP2, CLIP2, BRAF, SRRM2
- **complexes:** NMDA receptor complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | Medium | CRAG (a short splicing variant of AGAP3) induces transcriptional activation of c-Fos-dependent AP-1 via serum response factor (SRF); the nuclear localization signal and both N- and C-terminal regions of CRAG are required for SRF-dependent c-Fos activation, whereas the full-length centaurin-γ3/AGAP3 does not have this activity. | PMID:21832068 | The Journal of biological chemistry |
| 2013 | Medium | AGAP3 is a component of the NMDA receptor complex, physically associating with NMDA receptors in neurons, and regulates NMDA receptor-mediated Ras/ERK and Arf6 signaling pathways during chemically induced LTP in rat primary neuronal cultures. | PMID:23904596 | The Journal of neuroscience |
| 2013 | Medium | Knockdown of AGAP3 in rat primary neuronal cultures occludes AMPA receptor trafficking during chemically induced LTP, demonstrating AGAP3 is required to link NMDA receptor activation to AMPA receptor trafficking. | PMID:23904596 | The Journal of neuroscience |
| 2017 | Low | AGAP3 is enriched in the CLASP2 protein interactome in 3T3-L1 adipocytes and shows a preference for CLIP2 in subsequent AGAP3 interactome analysis, placing it in a microtubule plus-end tracking protein network. | PMID:28550165 | Molecular & cellular proteomics |
| 2017 | Medium | Expression of the AGAP3-BRAF fusion gene in BRAFV600E mutant melanoma cells induces resistance to vemurafenib (BRAF inhibitor) while retaining sensitivity to MEK inhibitors. | PMID:28539463 | Clinical cancer research |
| 2019 | Medium | CRAG (short splice variant of AGAP3) has intrinsic GTPase activity, interacts with the SRF co-activator ELK1, and activates SRF in an ELK1-dependent manner at promyelocytic leukaemia (PML) bodies via SUMO-interacting motifs; CRAG/centaurin-γ3 knockout mice show suppressed kainic acid-induced c-fos expression in the hippocampus. | PMID:31882856 | Scientific reports |
| 2019 | Low | Insulin regulates phosphorylation of AGAP3 in 3T3-L1 adipocytes, identifying AGAP3 as a member of an insulin-responsive microtubule plus-end tracking (+TIP) protein network. | PMID:31018989 | Molecular & cellular proteomics |
| 2020 | Medium | AGAP3-BRAF fusion (with AGAP3 as 5' partner) promotes canonical oncogenic BRAF activity by replacing the auto-inhibitory N-terminal region of BRAF; the 5' AGAP3 partner influences subcellular localization of the fusion protein and intracellular signaling capacity; AGAP3-BRAF fusion confers resistance to EGFR-targeted monotherapy in colorectal cancer organoids. | PMID:31911540 | Molecular cancer research |
| 2021 | Medium | Dorsal forebrain-specific knockout of CRAG/Centaurin-γ3 (AGAP3) in mice results in maturational abnormality of hippocampal granule cells (increased immature neurons, decreased mature neurons — immature dentate gyrus phenotype) and hyperactivity, establishing CRAG as required for dentate gyrus neuron maturation. | PMID:33811862 | The Journal of biological chemistry |
| 2026 | Medium | SRRM2 haploinsufficiency in mice causes mis-splicing and elevation of Agap3 protein; human iPSC-derived neurons deficient in SRRM2 display conserved AGAP3 splicing defects, identifying SRRM2 as a splicing regulator of AGAP3. | PMID:42189682 | Cell reports |

## Citations

- PMID:21832068
- PMID:23904596
- PMID:28539463
- PMID:28550165
- PMID:31018989
- PMID:31882856
- PMID:31911540
- PMID:33811862
- PMID:42189682
