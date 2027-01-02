---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/DYNLRB2
affinage_run_date: 2026-06-09T23:54:42
uniprot_accession: Q8TF09
self_evaluation_pairwise: win
n_discoveries: 9
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for DYNLRB2 (human)

## Current model (mechanistic narrative)

DYNLRB2 is a roadblock/LC7-family dynein light chain that operates as a shared accessory subunit of both cytoplasmic dynein-1 and the intraflagellar dynein-2 complex, where it supports retrograde, minus-end-directed transport [PMID:11750132, PMID:25205765]. Within dynein-2 it is incorporated through the WDR34 intermediate-chain subcomplex (WDR34–DYNLL1/DYNLL2–DYNLRB1/DYNLRB2), binding WDR34 at sites distinct from the DYNLL1/DYNLL2 interface, and these light-chain interactions are required for ciliary biogenesis and retrograde ciliary protein trafficking [PMID:29742051, PMID:30649997]. Beyond its core motor role, DYNLRB2 couples to TGF-β signaling: it interacts with TGF-β receptor II in a ligand-dependent manner, is phosphorylated by the TβRII kinase, and selectively drives Smad3-dependent (but not Smad2-dependent) transcriptional responses through preferential complex formation with Smad3 [PMID:19711352]. DYNLRB2 mediates retrograde trafficking of the murine leukemia virus preintegration complex toward the nucleus, promoting nuclear arrival and infection in a manner specific to MLV over HIV-1 [PMID:28250122, PMID:33980598]. In neurons, DYNLRB2 is required for retrograde axonal transport, its abundance is controlled by Mid1-directed ubiquitin-proteasome degradation, and its loss in mice produces microcephaly and neuroanatomical defects [PMID:41651028, PMID:41491239].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding, GO:0060089 molecular transducer activity
- **localization:** GO:0005929 cilium, GO:0005829 cytosol, GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-9609507 Protein localization, R-HSA-162582 Signal Transduction, R-HSA-5653656 Vesicle-mediated transport
- **partners:** WDR34, DYNLL1, DYNLL2, DYNLRB1, TGFBR2, SMAD3, MID1
- **complexes:** cytoplasmic dynein-1, cytoplasmic dynein-2, WDR34-DYNLL1/DYNLL2-DYNLRB1/DYNLRB2 subcomplex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2001 | Medium | DYNLRB2 (DNLC2B) encodes a 96-amino-acid protein belonging to the roadblock/LC7 dynein light chain protein family, conserved across nematode, fruit fly, mouse and rat, establishing it as a dynein light chain subunit. | PMID:11750132 | Gene |
| 2009 | High | DYNLRB2 (km23-2) interacts with TGF-β receptor II (TβRII) in a TGF-β-stimulated manner, is phosphorylated by TβRII kinase activity, and is specifically required for Smad3-dependent TGF-β signaling (including PAI-1 and p21 induction and SBE2-Luc transcriptional activity) but not for Smad2-dependent signaling. TGF-β stimulates preferential complex formation of DYNLRB2 with Smad3 over Smad2. | PMID:19711352 | Journal of cellular physiology |
| 2014 | High | DYNLRB2 (roadblock-2) is a subunit common to both the human cytoplasmic dynein-1 and dynein-2 complexes, as determined by systematic immunoprecipitation and mass spectrometry characterization of the human dynein-2 complex. | PMID:25205765 | Journal of cell science |
| 2017 | Medium | Silencing DYNLRB2 by shRNA significantly reduces murine leukemia virus (MLV) infection efficiency, whereas overexpression of DYNLRB2 increases MLV infection, without affecting HIV-1 infection, demonstrating a specific functional role for DYNLRB2 in MLV infection. | PMID:28250122 | Journal of virology |
| 2018 | Medium | Within the dynein-2 complex, DYNLRB1/DYNLRB2 associate with the WDR34 intermediate chain subcomplex (WDR34-DYNLL1/DYNLL2-DYNLRB1/DYNLRB2), defining three distinct subcomplexes of dynein-2. WDR34 interacts with DYNLRB1/DYNLRB2 via distinct sites from its DYNLL1/DYNLL2-binding site. | PMID:29742051 | Molecular biology of the cell |
| 2019 | High | Interactions of WDR34 with DYNLRB1/DYNLRB2 (via distinct sites from DYNLL1/DYNLL2 binding) are required for ciliary retrograde protein trafficking; a WDR34 N-terminal construct encompassing light chain-binding sites but lacking the WD40 domain acts in a dominant-negative manner to inhibit ciliary biogenesis and retrograde trafficking. | PMID:30649997 | Molecular biology of the cell |
| 2021 | High | Dynlrb2 knockdown significantly decreases the net speed of MLV preintegration complex (PIC) retrograde transport to the nucleus and reduces nuclear arrival of MLV PICs; overexpression of Dynlrb2 increases nuclear localization of PICs, establishing Dynlrb2 as essential for MLV retrograde axonal/cytoplasmic trafficking and nuclear entry. | PMID:33980598 | Journal of virology |
| 2026 | Medium | DYNLRB2 protein is degraded via the ubiquitin-proteasome pathway through the E3 ubiquitin ligase Mid1, which is upregulated by lithium manganate (LMO) or Mn/Li co-exposure; Mid1-mediated degradation of Dynlrb2 disrupts retrograde axonal transport in hippocampal neurons. | PMID:41651028 | Journal of advanced research |
| 2026 | Medium | Dynlrb2 knockout in mice results in marked neuroanatomical abnormalities, including microcephaly in a CRISPR screen-validated model, implicating Dynlrb2 as essential for neuronal differentiation. | PMID:41491239 | Nature neuroscience |

## Citations

- PMID:11750132
- PMID:19711352
- PMID:25205765
- PMID:28250122
- PMID:29742051
- PMID:30649997
- PMID:33980598
- PMID:41491239
- PMID:41651028
