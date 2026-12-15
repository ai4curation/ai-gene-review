---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/IFNA7
affinage_run_date: 2026-06-10T01:55:22
uniprot_accession: P01567
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 3
citation_count: 3
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for IFNA7 (human)

## Current model (mechanistic narrative)

IFNA7 encodes a type I interferon whose induction is governed at the transcriptional level by interferon regulatory factor 7 (IRF-7) rather than IRF-3 [PMID:10938111]. The IFNA7 promoter is preferentially activated by IRF-7 because the two factors have distinct DNA binding specificities: IRF-3 requires an intact 5'-GAAANNGAAANN-3' consensus motif and a single substitution in either GAAA half-site abolishes its binding and transactivation, whereas IRF-7 tolerates such substitutions through broader DNA binding specificity and does not depend on the CBP coactivator that IRF-3 favors [PMID:10938111]. The IRF-7 residue E331 is functionally required for this activity, as the E331V variant markedly reduces IFNA7 promoter induction during influenza virus infection [PMID:31172279]. The IFNA7 promoter and, more strongly, its termination region also associate with the nuclear matrix scaffold (S/MAR activity), anchoring the locus to nuclear matrix domains [PMID:12515550]. Beyond these transcriptional and chromatin-level regulatory features, the secreted protein's downstream signaling has not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** *(none)*
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-168256 Immune System
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2000 | High | The IFNA7 promoter is preferentially activated by IRF-7 but not IRF-3, due to distinct DNA binding specificities: IRF-3 requires an intact 5'-GAAANNGAAANN-3' consensus motif (a single nucleotide substitution in either GAAA half-site eliminates IRF-3 binding and transactivation), whereas IRF-7 tolerates such substitutions and has broader DNA binding specificity. Additionally, IRF-3 preferentially associates with the CBP coactivator, while IRF-7 does not rely on this interaction for IFNA7 activation. | PMID:10938111 | Molecular and cellular biology |
| 2019 | Medium | IRF7 variant E331V significantly reduces activation of the IFNA7 promoter (luciferase reporter assay in HEK293 cells), demonstrating that wild-type IRF7 is required for normal IFNA7 transcriptional induction during influenza virus infection. | PMID:31172279 | Medical microbiology and immunology |
| 2003 | Low | The promoter region of IFNA7 shows moderate (~20%) binding affinity to the nuclear matrix scaffold (S/MAR activity), while the IFNA7 termination sequence shows stronger association (70–80%), suggesting these regions anchor the gene to nuclear matrix domains that may influence its regulation. | PMID:12515550 | Biochemistry |

## Citations

- PMID:10938111
- PMID:12515550
- PMID:31172279
