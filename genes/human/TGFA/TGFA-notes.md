# TGFA (P01135) curation notes

Review written for the LIGANDS_IN_SIGNALING project (batch 8). No provider deep-research file
exists for this gene and none was generated; these notes are my own, built from the cached
publications plus PubMed searches.

## Literature searches (PubMed MCP, 2026-12-12)

| Query | Hits | Used |
|---|---|---|
| `TGF alpha deficient mice wavy hair` | 2 (21857648, 19379645) | no (not primary knockout) |
| `Luetteke NC[Author] TGF alpha deficiency 1993` | 1 | PMID:8477445 (cached) |
| `TACE ADAM17 knockout transforming growth factor alpha shedding` | 6 | none directly |
| `Peschon JJ[Author] TNF-alpha converting enzyme mouse development 1998` | 1 | PMID:9812885 (cached) |
| `Derynck R[Author] human transforming growth factor-alpha precursor 1984` | 1 | PMID:6088071 (cached) |
| `transmembrane TGF-alpha precursor juxtacrine` (to 1995) | 1 (7876316) | no |
| `Brachmann R[Author] transmembrane TGF-alpha 1989` | 1 | PMID:2645058 (cached) |

All PMIDs cited in GOA were already cached; most are abstract-only (see `full_text_available`).

## Gene product

- Precursor of 160 aa: signal peptide, N-terminal propeptide, the 50-aa mature EGF-like growth
  factor (chain 40-89), a juxtamembrane stalk, a single TM helix (99-124) and a cytoplasmic tail
  ending in a PDZ-binding motif (UniProt FT; [source: file:human/TGFA/TGFA-uniprot.txt "Cell membrane; Single-pass type I membrane protein"]).
- Human cDNA cloned in 1984: [source: PMID:6088071 "was found to encode a precursor polypeptide of 160 amino acids"]; the mature factor [source: PMID:6088071 "binds to the epidermal growth factor receptor and induces the anchorage independence of normal mammalian cells in culture"].

## Molecular function: EGFR-family ligand / growth factor

- Rat eTGF (TGF-alpha) competes with EGF for the same receptor on human placenta and A431
  membranes [source: PMID:6315706 "these two ligands exhibit a remarkably similar mode of interaction with a common eTGF/EGF membrane receptor type"]. Note: the protein assayed is rat TGF-alpha.
- Crystal structure of the human EGFR ectodomain with TGF-alpha [source: PMID:12297049 "We report the crystal structure, at 2.5 A resolution, of a truncated human EGFR ectodomain bound to TGFalpha."]
- High-affinity EGFR ligand [source: PMID:28988771 "The high-affinity ligands are EGF, transforming growth factor-α (TGFα), betacellulin (BTC), and heparin binding EGF-like growth factor (HB-EGF)"].
- ErbB coupling in Ba/F3 panels [source: PMID:8702723 "EGF, TGF-alpha, AR, and HB-EGF all stimulated qualitatively similar patterns of erbB family receptor tyrosine phosphorylation and coupling to physiologic responses"] — i.e. EGFR-dependent transactivation of ERBB2/3/4, not direct
  binding to ERBB2-4.
- Juxtacrine activity of the membrane pro-form [source: PMID:2645058 "Cell-cell contact between TGF-alpha precursor-overexpressing cells and cells expressing high numbers of receptors also resulted in receptor activation."].
- Used as the EGFR stimulus in the KRAS-rewiring proteomics study [source: PMID:31980649 "following EGFR activation by TGFα"], and as a comparator in the epigen paper [source: PMID:11278323 "its biological activity was compared with that of EGF and transforming growth factor alpha in several assays"].

## Processing, shedding and trafficking

- Shedding by TACE/ADAM17 is required for soluble TGF-alpha [source: PMID:9812885 "The phenotype of mice lacking TACE suggests an essential role for soluble TGFalpha in normal development"].
- Polarised delivery to the basolateral surface [source: PMID:17553928 "In polarized epithelial cells, proTGF-alpha is synthesized and then delivered to the basolateral cell surface."] escorted by
  NKD2 [source: PMID:15064403 "NKD2, but not NKD1, binds to basolateral sorting motifs in the cytoplasmic tail of TGF alpha"]. The tail–NKD2 interaction also stabilises NKD2 [source: PMID:18757723 "a physical interaction between the cytoplasmic tail of TGF-alpha and Naked2 is necessary and sufficient for this protection"]. These are cargo/sorting interactions with no informative GO MF for TGFA.
- The C-terminal TVV is a PDZ-binding motif [source: PMID:15652357 "proTGFalpha bound the PDZ-1 domain of MAGI-3 and MAGI-2, but not MAGI-1"]. The fragmentomics study (PMID:36115835) measured
  PDZ-PBM affinities proteome-wide and is the source of ~22 PDZ-partner IPI rows.
- ER/ERGIC/COPII rows from Reactome describe biosynthetic transit (CNIH cargo receptor in the
  ER), not residence: MARK_AS_OVER_ANNOTATED per the ER rule.
- Cell-surface pro-TGF-alpha on HNSCC cells [source: PMID:12743035 "the expression and cell surface localization of these ligands were confirmed by flow cytometry using ectodomain-specific antibodies"]; TPA induces ectodomain cleavage of proTGF-alpha in the same cells.

## Physiology

- Knockout: [source: PMID:8477445 "Homozygous mutant mice were viable and fertile, but displayed pronounced waviness of the whiskers and fur"]; eye defects; waved-1 is a Tgfa allele. No GOA
  rows exist for hair follicle or eye development on human TGFA; I did not add NEW process rows
  (developmental outcomes of EGFR signalling; mouse-only evidence).

## Decisions summary

- Receptor-specific binding (GO:0005154) and EGFR protein-binding IPI rows: MODIFY to
  GO:0048018 receptor ligand activity (decision 4). Core MF: growth factor activity GO:0008083.
- PDZ-partner protein-binding rows: MODIFY to GO:0030165 PDZ domain binding (non-core; tail
  sorting motif).
- NKD2, SGTA, LEPROTL1 bare protein binding: REMOVE (uninformative).
- No ERBB4/ERBB2 direct-binding claim accepted: PMID:10918572 reports precursor tail
  co-immunoprecipitation with ErbB4/ErbB2 in CHO cells; not in GOA as an MF row.
