---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ADAM11
affinage_run_date: 2026-06-09T22:02:40
uniprot_accession: O75078
self_evaluation_pairwise: win
n_discoveries: 10
citation_count: 12
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ADAM11 (human)

## Current model (mechanistic narrative)

ADAM11 is a catalytically inactive transmembrane disintegrin that functions as a neuronal adhesion and channel-organizing scaffold rather than a sheddase, lacking a functional zinc-binding motif in its metalloproteinase-like domain and the canonical RGD sequence in its disintegrin-like domain [PMID:9693107, PMID:10433968]. Its principal characterized role is in the cerebellum, where ADAM11 is required to localize Kv1.1/Kv1.2 potassium channel complexes to the basket cell pinceau terminal; in its absence Kv1 channels are lost from the distal terminal, abolishing ephaptic inhibitory synchronization of Purkinje cell firing while sparing GABAergic release, identifying ADAM11 as a Kv1-interacting protein essential for presynaptic channel clustering [PMID:26269648]. Consistent with a synaptic scaffolding function, ADAM11 binds the LGI proteins LGI1 and LGI4 and co-assembles with Caspr2 (CNTNAP2), ADAM22, ADAM23, and Kv1 subunits in a brain synaptic complex [PMID:18974846, PMID:25707359]. Through its disintegrin-like domain ADAM11 also acts as a ligand supporting integrin α4-dependent cell adhesion [PMID:28913673], and it engages Wnt and BMP4 pathway components to positively regulate BMP4 signaling and negatively regulate β-catenin activity during neural crest proliferation and migration [PMID:37766964, PMID:37398217]. Loss of ADAM11 in mice produces deficits in spatial learning and motor coordination and reduced inflammatory pain responses without histological abnormality, indicating a functional synaptic rather than developmental role in the brain [PMID:16504143, PMID:16729981].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System, R-HSA-162582 Signal Transduction
- **partners:** LGI1, LGI4, CNTNAP2, ADAM22, ADAM23, KCNA1, KCNA2, ITGA4
- **complexes:** Caspr2 (CNTNAP2) synaptic complex with ADAM22/23, LGI proteins, and Kv1 channels

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | Medium | ADAM11 (MDC/MDC protein) lacks a functional zinc-binding motif in its metalloproteinase-like domain, indicating it is catalytically inactive and cannot function as a protease. Its disintegrin-like domain lacks the RGD integrin-binding sequence but contains a related loop structure, suggesting a role as an integrin ligand rather than a sheddase. | PMID:9693107, PMID:10433968 | The Biochemical journal |
| 2006 | Medium | ADAM11-deficient mice show deficits in hidden water maze (spatial learning) and rotating rod (motor coordination) tasks but are histologically normal, indicating ADAM11 plays a functional role at the synapse in learning and motor coordination rather than in cell migration or differentiation during development. | PMID:16504143 | BMC neuroscience |
| 2006 | Low | ADAM11 has only a minor effect on glioma cell proliferation in vitro, in contrast to ADAM22 which strongly inhibits proliferation via its disintegrin domain. Overexpression of ADAM11 in glioma cells did not significantly suppress growth. | PMID:16385342 | Neurosurgery |
| 2006 | Medium | ADAM11-deficient mice show reduced pain responses in the formalin paw test and acetic acid writhing test (inflammatory/tonic pain models) but normal responses in the von Frey and hot plate tests (acute nociception), indicating ADAM11 plays a role in inflammatory pain transmission rather than acute nociception. | PMID:16729981 | Brain research |
| 2008 | Medium | ADAM11 binds LGI1 and LGI4 in a cell-ELISA binding system, identifying LGI proteins as ligands for ADAM11 (as well as ADAM22 and ADAM23). This binding indicates ADAM11 participates in the LGI-ADAM signaling system in the brain. | PMID:18974846 | International journal of biological sciences |
| 2009 | Low | ADAM11 binds LGI1 but lacks PDZ-interacting sequences, indicating it operates through PSD-95-independent mechanisms in LGI1-related epilepsy signaling. | PMID:19796686 | Molecular and cellular neurosciences |
| 2015 | High | ADAM11 is required for the localization of Kv1.1 and Kv1.2 potassium channel subunit complexes to the cerebellar basket cell pinceau terminal. In ADAM11 mutant mice, Kv1 channels are absent from the distal terminal pinceau, eliminating ephaptic (electrical) inhibitory synchronization of Purkinje cell firing while leaving GABAergic synaptic release intact. ADAM11 is thereby identified as the first Kv1-interacting protein essential for presynaptic potassium channel clustering at this specialized axonal terminal. | PMID:26269648 | The Journal of neuroscience |
| 2015 | Medium | ADAM11 is a member of the Caspr2 (CNTNAP2) interaction proteome in brain, co-precipitating with ADAM22, ADAM23, LGI family members, and Kv1 channel subunits, placing ADAM11 in a synaptic protein complex at the node/paranode region. | PMID:25707359 | Biochimica et biophysica acta |
| 2017 | Medium | The disintegrin-like domain of ADAM11 selectively supports integrin α4-dependent cell adhesion, demonstrating that the non-catalytic ADAM11 functions as a ligand for integrin α4. This is the first direct demonstration that the disintegrin-like domain of a catalytically inactive ADAM mediates integrin-dependent adhesion. | PMID:28913673 | Molecular and cellular biochemistry |
| 2023 | Medium | Adam11 binds proteins of the Wnt and BMP4 signaling pathways (identified by mass spectrometry), positively regulates BMP4 signaling, and negatively regulates β-catenin (Wnt) activity in cranial neural crest cells. Loss of Adam11 in Xenopus results in altered neural tube closure timing and changes in CNC proliferation and migration. In mouse B16 melanoma cells, ADAM11 levels inversely correlate with Wnt activation and directly with BMP4 activation. | PMID:37766964, PMID:37398217 | Frontiers in cell and developmental biology |

## Citations

- PMID:10433968
- PMID:16385342
- PMID:16504143
- PMID:16729981
- PMID:18974846
- PMID:19796686
- PMID:25707359
- PMID:26269648
- PMID:28913673
- PMID:37398217
- PMID:37766964
- PMID:9693107
