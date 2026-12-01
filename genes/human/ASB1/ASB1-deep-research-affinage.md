---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASB1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9Y576
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASB1 (human)

## Current model (mechanistic narrative)

ASB1 is the substrate-recognition subunit of a Cullin5-Rbx2-ElonginB/C E3 ubiquitin ligase complex that uses its N-terminal ankyrin repeats to capture targets and its C-terminal SOCS box to dock the catalytic scaffold [PMID:9419338, PMID:16325183]. The BC box and Cul5 box within the SOCS box mediate selective assembly with Cul5 and Rbx2 (but not Cul2 or Rbx1) and ElonginB/C, generating a complex with bona fide E3 ligase activity [PMID:16325183, PMID:39733518]. In its canonical mode, ASB1 directs K48-linked polyubiquitination and proteasomal degradation of substrates: it ubiquitinates sulfide-quinone oxidoreductase (SQOR) at K207/K344 to limit H2S levels, with loss causing oxidative stress, sperm DNA damage and oligoasthenoteratozoospermia rescuable by the H2S donor NaHS [PMID:39733518], and it degrades CHCHD3 to suppress the CHCHD3/ROS axis and restrain prostate cancer cell proliferation and migration [PMID:39113857]. ASB1 also acts non-canonically by binding TAB2 and inhibiting its K48-linked ubiquitination, thereby stabilizing TAB2 to promote NF-κB/MAPK inflammatory signaling; Asb1-deficient mice are protected from LPS/Salmonella septic shock and DSS colitis [PMID:33431678]. Consistent with its substrate-dependent roles in oxidative and reproductive biology, Asb1 knockout mice are viable with normal hematopoiesis but display defective spermatogenesis [PMID:11509662].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016874 ligase activity, GO:0140096 catalytic activity, acting on a protein, GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-168256 Immune System, R-HSA-1474165 Reproduction
- **partners:** CUL5, RBX2, ELOB, ELOC, TAB2, SQOR, CHCHD3
- **complexes:** Cul5-Rbx2-ElonginB/C E3 ubiquitin ligase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | Medium | ASB1 (ASB-1) was identified as a member of a new protein family containing ankyrin repeats N-terminal of a C-terminal SOCS box motif, placing it in the broader SOCS box superfamily alongside SOCS, WSB, and SSB proteins. | PMID:9419338 | Proceedings of the National Academy of Sciences of the United States of America |
| 2000 | Medium | ASB1 contains ankyrin repeat domains N-terminal to a SOCS box; cloning and genomic mapping established its tissue expression pattern in multiple organs. | PMID:11111040 | Gene |
| 2001 | High | Asb1 knockout mice develop normally with no anomalies in mature blood cells or hematopoietic progenitors, but display diminished spermatogenesis with less complete filling of seminiferous tubules, establishing a role for ASB1 in testicular spermatogenesis. | PMID:11509662 | Molecular and cellular biology |
| 2005 | High | ASB1, along with other tested ASB family members, interacts with Cullin5 (Cul5) and Rbx2 but not Cul2 or Rbx1 to form E3 ubiquitin ligase complexes; the BC box and Cul5 box within the SOCS box are essential for this interaction, and ASB-containing complexes with Cul5-Rbx2 possess E3 ubiquitin ligase activity. | PMID:16325183 | FEBS letters |
| 2013 | Medium | Crystal structures of the related ASB9-Elongin B/C ternary complex and the N-terminal domain of Cul5 established that in the ASB family E3 ligase architecture, the ankyrin domain is positioned coaxial to the SOCS box-Elongin B/C complex and perpendicular to other repeat protein complexes, a distinct arrangement that presents the ankyrin substrate-binding site toward the E2-ubiquitin and provides spacing for bulky substrates. | PMID:23806657 | Journal of molecular biology |
| 2021 | High | ASB1 positively regulates NF-κB and MAPK inflammatory signaling by binding TAB2 and inhibiting its K48-linked polyubiquitination, thereby stabilizing TAB2 protein upon cytokine and LPS stimulation — a non-canonical role for an ASB family member that promotes rather than degrades its target. Asb1-deficient mice are protected from Salmonella typhimurium- or LPS-induced septic shock and exhibit less severe dextran sodium sulfate-induced colitis. | PMID:33431678 | Proceedings of the National Academy of Sciences of the United States of America |
| 2024 | High | ASB1 interacts with Elongin B (ELOB) and promotes K48-linked ubiquitination of sulfide-quinone oxidoreductase (SQOR) at residues K207 and K344, triggering its proteasomal degradation; loss of ASB1 in mice leads to excessive oxidative stress, decreased H2S levels, sperm DNA damage, and oligoasthenoteratozoospermia, which is rescued by H2S donor NaHS. | PMID:39733518 | Redox biology |
| 2024 | Medium | ASB1 interacts with CHCHD3 and promotes its degradation via K48-linked ubiquitination, inhibiting prostate cancer cell proliferation, clonogenicity, and migration through suppression of the CHCHD3/reactive oxygen species (ROS) pathway. | PMID:39113857 | American journal of cancer research |

## Citations

- PMID:11111040
- PMID:11509662
- PMID:16325183
- PMID:23806657
- PMID:33431678
- PMID:39113857
- PMID:39733518
- PMID:9419338
