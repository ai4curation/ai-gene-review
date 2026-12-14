---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATAD2B
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9ULI0
self_evaluation_pairwise: 
faith_pct: 80.0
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

# Affinage mechanistic annotation for ATAD2B (human)

## Current model (mechanistic narrative)

ATAD2B is a chromatin-associated protein that couples acetyllysine recognition to AAA+ ATPase activity [PMID:33084328, PMID:41959150]. Its C-terminal family IV bromodomain specifically reads mono- and diacetylated lysines on histones H4 and H2A, with binding-pocket residues identified by structure-function mutagenesis that are required for molecular recognition [PMID:33084328]; this reader module tolerates adjacent methylation and phosphorylation marks on the same histone tail by coordinating the acetyllysine group differently in a combinatorial context [PMID:38733345]. The tandem AAA+ ATPase domains assemble into a two-tiered hexameric ring with a shallow spiral-staircase architecture, conserved nucleotide-coordinating inter-subunit interfaces, inter-subunit signaling gate loops, and pore loops that engage a substrate in the central channel, and the complex hydrolyzes ATP at 0.34 ATP/hexamer/sec [PMID:41959150]. ATAD2B is a nuclear protein in developing neurons, and post-translational processing appears to control its partitioning between a nuclear form and a larger membrane-associated form [PMID:21158754]. An alternative splice variant that loses bromodomain function shows reduced chromatin interaction, linking the reader module directly to chromatin engagement [PMID:33084328]. The cellular substrate engaged by the ATPase pore and the downstream consequences of its chromatin activity have not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0016787 hydrolase activity, GO:0042393 histone binding
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization
- **partners:** *(none)*
- **complexes:** ATAD2B homohexamer

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | Medium | ATAD2B is a nuclear protein in developing neurons; cell fractionation revealed a smaller band (~160 kDa) in the nuclear fraction and a larger band (~300 kDa) in the membrane fraction, suggesting post-translational processing regulates nuclear transport of ATAD2B. | PMID:21158754 | Development, growth & differentiation |
| 2020 | High | The ATAD2B bromodomain recognizes mono- and diacetyllysine modifications on histones H4 and H2A; structure-function mutagenesis identified key residues in the acetyllysine-binding pocket required for molecular recognition. An alternative splice variant of ATAD2B results in loss of bromodomain function and reduced chromatin interaction. | PMID:33084328 | Journal of medicinal chemistry |
| 2024 | High | The ATAD2B bromodomain can bind acetylated histone ligands that also contain adjacent methylation or phosphorylation marks, whereas these adjacent modifications significantly weaken acetyllysine binding by the ATAD2 bromodomain. Structural studies revealed that binding-pocket residues in ATAD2B coordinate the acetyllysine group differently in the context of combinatorial histone modifications. | PMID:38733345 | Journal of medicinal chemistry |
| 2026 | High | Cryo-EM structure of human ATAD2B at 3.0 Å resolution reveals a two-tiered hexameric assembly with a shallow spiral staircase architecture. The hexameric complex has conserved AAA+ ATPase features including nucleotide coordination at inter-subunit interfaces, inter-subunit signaling (ISS) gate loops, and pore loops that engage a substrate in the central channel. Biochemical assays confirmed ATAD2B is an active ATPase with a hydrolysis rate of 0.34 ATP/hexamer/sec. Hexameric integrity is stabilized by unique knob-hole interactions, a linker arm between the AAA2 and bromodomain, and an N-terminal linker domain. | PMID:41959150 | bioRxiv |
| 2017 | Low | ATAD2B contains a family IV bromodomain that recognizes and binds acetyllysine residues on histone tails; it is classified alongside BRPF1, BRPF2, BRPF3, BRD7, BRD9, and ATAD2 based on structural conservation of the bromodomain fold. | PMID:28500727 | Journal of cellular physiology |

## Citations

- PMID:21158754
- PMID:28500727
- PMID:33084328
- PMID:38733345
- PMID:41959150
