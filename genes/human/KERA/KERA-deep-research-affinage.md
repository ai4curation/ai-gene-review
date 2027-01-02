---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/KERA
affinage_run_date: 2026-06-10T02:59:49
uniprot_accession: O60938
self_evaluation_pairwise: win
n_discoveries: 5
citation_count: 4
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for KERA (human)

## Current model (mechanistic narrative)

Keratocan (KERA) is a cornea-enriched small leucine-rich proteoglycan (SLRP) that interacts with specialized collagens to establish and maintain transparent corneal architecture [PMID:10802664]. Loss-of-function mutations in KERA cause autosomal recessive cornea plana (CNA2), established by positional cloning that identified a homozygous founder missense substitution at a conserved residue in 46 Finnish patients and a truncating premature stop codon in an American patient [PMID:10802664]. The disease-causing variants converge on the leucine-rich repeat (LRR) domain: an in-frame deletion removing a conserved phenylalanine from the third LRR motif causes cornea plana, indicating that structural integrity of the LRR domain is required for keratocan function [PMID:25967529]. Beyond its corneal role, keratocan expression is detected in lipid-rich regions of human atherosclerotic lesions but not in healthy artery, and its plaque expression correlates with lesion size in an Apoe-/- mouse model, pointing to a broader extracellular matrix role in vascular pathology [PMID:24879339]. The biochemical mechanism by which keratocan binds collagen and organizes corneal stromal matrix has not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005198 structural molecule activity
- **localization:** GO:0031012 extracellular matrix
- **pathway (Reactome):** R-HSA-1474244 Extracellular matrix organization
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2000 | High | Loss-of-function mutations in KERA (encoding keratocan, a small leucine-rich proteoglycan/SLRP) cause autosomal recessive cornea plana (CNA2): a homozygous founder missense mutation substituting a highly conserved amino acid was found in 46 Finnish patients, and a premature stop codon truncating the KERA protein was found in one American patient, establishing KERA as the causative gene for CNA2. | PMID:10802664 | Nature genetics |
| 2000 | Medium | KERA (keratocan) is highly expressed in the cornea and encodes a small leucine-rich proteoglycan (SLRP) that interacts with specialized collagens to produce transparent corneal structure; it maps to a cluster of SLRP genes on chromosome 12q. | PMID:10802664 | Nature genetics |
| 2008 | Medium | A 3-bp deletion in KERA (c.371_373delTCT) leading to loss of a conserved phenylalanine (p.Phe125del) from the third leucine-rich repeat (LRR) motif of keratocan causes autosomal recessive cornea plana, demonstrating that structural integrity of the LRR domain is required for keratocan function. | PMID:25967529 | Journal of glaucoma |
| 2014 | Low | KERA (keratocan) is expressed in lipid-rich areas of human atherosclerotic lesions but not in healthy arterial specimens, and KERA expression in plaques is significantly associated with plaque size in carotid-collar Apoe-/- mice (r²=0.69, p<0.0001), suggesting a role for keratocan outside the cornea in vascular pathology. | PMID:24879339 | PloS one |
| 2015 | Low | All four known missense mutations in KERA, including p.(Ile225Thr), affect conserved residues within the leucine-rich repeat (LRR) domain of keratocan and are predicted by 3D protein modelling to destabilize the protein structure, establishing the LRR domain as functionally critical for keratocan. | PMID:26099342 | BMC medical genetics |

## Citations

- PMID:10802664
- PMID:24879339
- PMID:25967529
- PMID:26099342
