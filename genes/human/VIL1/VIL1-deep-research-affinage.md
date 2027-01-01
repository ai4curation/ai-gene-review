---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/VIL1
affinage_run_date: 2026-06-14T21:23:28+00:00
uniprot_accession: P09327
self_evaluation_pairwise: win
faith_pct: 
n_discoveries: 6
citation_count: 6
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for VIL1 (human)

## Current model (mechanistic narrative)

VIL1 (villin-1) is an actin-regulatory protein of absorptive epithelial brush borders that organizes the apical actin cytoskeleton and maintains epithelial barrier integrity [PMID:29274870, PMID:40835194, PMID:24410933]. Its F-actin binding is mediated through Cys624: covalent modification of this residue by an enterotoxin triggers F-actin disassembly and barrier failure, while a protective small molecule that shields Cys624 allosterically enhances F-actin binding affinity and preserves barrier integrity [PMID:40835194]. Across absorptive cell types VIL1 (and its fish ortholog VILL) is required for formation of apical microvilli [PMID:24410933]. In intestinal epithelial cells, VIL1 together with gelsolin is required for dephosphorylation of EIF2A and recovery from cell stress; their chronic loss produces constitutive EIF2A phosphorylation and integrated stress response activation, IRGM1 overexpression, and RIPK3-mediated necroptotic death, with double-knockout mice developing spontaneous Crohn's-like ileitis that is reversed by ISR or RIPK3 inhibition [PMID:29274870, PMID:42254860]. In colorectal cancer cells VIL1 suppresses ferroptosis and promotes tumor growth by binding NF-κB p105 and driving NF-κB and lipocalin-2 (LCN2) expression [PMID:39658274]. Release of VIL1 from injured brush-border cells into plasma tracks the severity of necroptotic proximal tubular injury [PMID:28704336].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding
- **localization:** GO:0005856 cytoskeleton, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-8953897 Cellular responses to stimuli, R-HSA-5357801 Programmed Cell Death
- **partners:** GSN, ACTB, NFKB1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2017 | High | VIL1 (villin-1) and gelsolin (GSN) are required for dephosphorylation of EIF2A (eukaryotic translation initiation factor 2 subunit alpha) and recovery from cell stress in intestinal epithelial cells (IECs). Under acute stress, EIF2A signaling reduces VIL1 and GSN expression; during prolonged stress, continued downregulation of VIL1 and GSN leads to constitutive EIF2A phosphorylation, IRGM1 overexpression, and necroptotic cell death. VIL1/GSN double-knockout mice develop spontaneous ileitis resembling Crohn's disease. | PMID:29274870 | Gastroenterology |
| 2024 | Medium | VIL1 knockout in colorectal cancer (CRC) cells activates ferroptosis and inhibits migration, while VIL1 overexpression inhibits ferroptosis and promotes tumor growth. Mechanistically, VIL1 binds to NF-κB p105 and controls NF-κB expression; in vivo, VIL1 overexpression induces NF-κB and lipocalin-2 (LCN2) expression, identifying the VIL1/NF-κB axis as a regulator of CRC progression through ferroptosis modulation. | PMID:39658274 | The FEBS journal |
| 2025 | High | The enterotoxin Euphorin G from Euphorbia fischeriana covalently modifies Cys624 of Villin-1, causing F-actin disassembly and intestinal barrier failure. Chebulinic acid from Terminalia chebula protects Villin-1 by non-covalently binding it and shielding Cys624 from covalent attack, while allosterically enhancing Villin-1's F-actin binding affinity, thereby preserving intestinal barrier integrity. | PMID:40835194 | Journal of ethnopharmacology |
| 2014 | Medium | In euryhaline medaka fish, the villin-1 homolog VILL is localized to the apical region of gill ionocytes and is required for formation of apical microvilli. VILL expression is induced by hypoosmotic conditions (freshwater acclimation), and morpholino knockdown of VILL eliminates apical protrusions of ionocytes and pavement cells, establishing a direct role for this villin-1 ortholog in actin-based microvillus formation in absorptive cells. | PMID:24410933 | Frontiers in zoology |
| 2017 | Medium | Plasmatic villin-1 levels correspond with the severity of kidney injury during renal ischemia-reperfusion, and its release into plasma is associated with redistribution of villin-1 from proximal tubular brush-border cells. Treatment with necrostatin-1 (a necroptosis inhibitor) decreased plasmatic villin-1 levels earlier than other markers, linking villin-1 release to necroptotic cell death in proximal tubular cells. | PMID:28704336 | Transplantation |
| 2026 | Medium | In villin-1/gelsolin double-knockout mice, chronic integrated stress response (ISR) activation and RIPK3-mediated necroptosis converge to drive epithelial injury, Paneth cell expansion, and barrier dysfunction. Pharmacologic inhibition of ISR or RIPK3 (using ISR inhibitor, necrostatin-1, pazopanib, or ponatinib) restored villus architecture, epithelial survival, regeneration, and transepithelial electrical resistance, placing VIL1 loss upstream of ISR/necroptosis-mediated epithelial dysfunction. | PMID:42254860 | Gastro hep advances |

## Citations

- PMID:24410933
- PMID:28704336
- PMID:29274870
- PMID:39658274
- PMID:40835194
- PMID:42254860
