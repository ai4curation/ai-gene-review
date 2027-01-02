---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SLC4A9
affinage_run_date: 2026-06-10T07:46:34
uniprot_accession: Q96Q91
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for SLC4A9 (human)

## Current model (mechanistic narrative)

SLC4A9 (AE4) is a monovalent cation-dependent Cl⁻/HCO₃⁻ exchanger that provides basolateral Cl⁻ uptake driving cAMP-regulated fluid secretion in salivary gland acinar cells and supporting transepithelial transport in renal collecting-duct intercalated cells [PMID:25745107, PMID:27114614]. Functional reconstitution in heterologous cells established it as a plasma-membrane, DIDS-sensitive Cl⁻/HCO₃⁻ exchanger [PMID:12225984], and electrophysiological and ion-flux analysis refined this to an electroneutral exchanger in which Cl⁻ efflux is coupled to HCO₃⁻ and a cotransported monovalent cation (Na⁺, K⁺, Cs⁺, Li⁺, or Rb⁺) moving in the opposite direction [PMID:27114614]. Genetic deletion of Ae4 reduces salivation and Cl⁻ uptake, and Ae4/Ae2 double knockout nearly abolishes acinar Cl⁻/HCO₃⁻ exchange, identifying AE4 as a major basolateral Cl⁻ entry pathway [PMID:25745107]. Its transport activity is directly stimulated by PKA phosphorylation at Ser173 in the intracellular N-terminal domain downstream of β-adrenergic signaling [PMID:34585968]. In the kidney, AE4 transcription in type B intercalated cells is directly activated by the forkhead factor Foxi1 through a single promoter-proximal binding element [PMID:16159312, PMID:19544066], and its expression in β-intercalated cells is coordinately regulated with apical pendrin during acid-base perturbation [PMID:24990900].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140104 molecular carrier activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-162582 Signal Transduction
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2001 | Medium | Human AE4 (SLC4A9) encodes a 104 kDa protein expressed mainly in the kidney, sharing 84% identity with rabbit AE4, a sodium-independent Cl⁻/HCO₃⁻ exchanger located on the apical membrane of beta-intercalated kidney cells. | PMID:11302728 | Biochemical and biophysical research communications |
| 2002 | High | Rat AE4, when expressed in HEK-293 and LLC-PK1 cells, functions as a DIDS-sensitive Cl⁻/HCO₃⁻ exchanger targeted to the plasma membrane; in rat and mouse it localizes to the basolateral membrane of alpha-intercalated cells of the cortical collecting duct and mouse submandibular gland duct, and its localization is not affected by systemic acid-base status. | PMID:12225984 | American journal of physiology. Cell physiology |
| 2006 | High | The forkhead transcription factor Foxi1 directly activates the AE4 (Slc4a9) promoter: a single Foxi1-binding element ~462 bp upstream of the transcription start is necessary and sufficient for activation, as shown by bandshift assay and reporter gene assay; mutation of this site abolishes both Foxi1 binding and promoter activation. | PMID:16159312 | The Biochemical journal |
| 2009 | Medium | The murine AE4 promoter drives expression predominantly in type B intercalated cells of the collecting duct, as demonstrated in transgenic mice expressing beta-galactosidase under this promoter; 5' RACE identified alternative transcriptional start sites predicting N-terminal protein variants. | PMID:19544066 | Histochemistry and cell biology |
| 2014 | Medium | AE4 (SLC4A9) is expressed as a barrel-like structure in the lateral membrane of β-intercalated cells of the rabbit cortical collecting duct; acidosis reduces AE4 expression in β-ICs, and this is rapidly reversed during recovery from acidosis, showing coordinate regulation with apical pendrin. | PMID:24990900 | American journal of physiology. Renal physiology |
| 2015 | High | Ae4 (Slc4a9) drives Cl⁻ uptake-dependent fluid secretion in mouse submandibular gland acinar cells: Ae4⁻/⁻ mice show 35% reduction in salivation correlated with reduced Cl⁻ uptake during β-adrenergic/cAMP signaling; Ae4/Ae2 double-knockout nearly abolishes Cl⁻/HCO₃⁻ exchanger activity in these cells, placing Ae4 as a major basolateral Cl⁻ uptake pathway. | PMID:25745107 | The Journal of biological chemistry |
| 2016 | High | Ae4 (Slc4a9) is an electroneutral monovalent cation-dependent Cl⁻/HCO₃⁻ exchanger: Na⁺ is transported in the same direction as HCO₃⁻ (opposite to Cl⁻) without changes in membrane potential; Ae4 also accepts K⁺, Cs⁺, Li⁺, and Rb⁺ as the cotransported cation, demonstrating it is a nonselective cation-dependent exchanger rather than a strictly Na⁺-dependent or electroneutral anion exchanger. | PMID:27114614 | The Journal of general physiology |
| 2021 | High | Ae4 (Slc4a9) Cl⁻/HCO₃⁻ exchanger activity is stimulated by PKA phosphorylation at Ser173 in the intracellular NH₂-terminal domain: β-adrenergic receptor stimulation increases Ae4 activity in SMG acinar cells; this is blocked by the PKA inhibitor H89; co-expression with constitutively active PKAc in CHO-K1 cells increases Ae4 activity; S173A mutation abolishes PKA-dependent activation whereas S273A does not. | PMID:34585968 | American journal of physiology. Gastrointestinal and liver physiology |

## Citations

- PMID:11302728
- PMID:12225984
- PMID:16159312
- PMID:19544066
- PMID:24990900
- PMID:25745107
- PMID:27114614
- PMID:34585968
