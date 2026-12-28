---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP6V1B1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P15313
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 9
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP6V1B1 (human)

## Current model (mechanistic narrative)

ATP6V1B1 encodes the B1 subunit of the vacuolar-type H+-ATPase and functions in proton-pumping-dependent control of extracellular and intracellular pH, with its best-characterized role in renal acid-base homeostasis [PMID:12414817, PMID:12579397, PMID:37990364]. In the kidney, the B1 subunit is expressed in intercalated cells of the cortical and medullary collecting duct, where it drives apical H+ secretion required for net acid excretion; loss-of-function mutations cause autosomal recessive distal renal tubular acidosis with sensorineural hearing loss [PMID:12414817, PMID:12579397, PMID:14585495]. Beyond apical acidification in type A intercalated cells, B1 is required in non-type A intercalated cells for basolateral H+-ATPase activity and for driving pendrin-mediated bicarbonate secretion that defends against metabolic alkalosis, and in its absence assembly of the V0 and V1 H+-ATPase domains is impaired [PMID:37990364]. Mouse models establish that loss of Atp6v1b1 produces alkaline urine, enlarged endolymphatic compartments and hearing impairment, with compensatory downregulation of pendrin and reduced B1/B2/a4 subunit expression in renal membranes [PMID:28934385, PMID:29843146]. Many apparent missense and nonsense disease alleles act by disrupting exonic splicing enhancers and inducing exon skipping rather than through simple coding changes [PMID:34157794]. In non-renal contexts, ATP6V1B1-dependent V-ATPase activity maintains cytoplasmic pH permissive for granzyme bioactivity, such that its loss in HER2+ breast cancer cells confers resistance to antibody-dependent cellular cytotoxicity [PMID:33000417].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0140313 molecular sequestering activity
- **localization:** GO:0005886 plasma membrane, GO:0005768 endosome
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules
- **partners:** ATP6V1B2, ATP6V0A4
- **complexes:** V-ATPase (vacuolar H+-ATPase)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | High | Mutations in ATP6V1B1 (encoding the B1 subunit of the apical H+-ATPase in renal alpha-intercalated cells) cause autosomal recessive distal renal tubular acidosis with sensorineural hearing loss, establishing ATP6V1B1 as required for net acid excretion at the apical membrane of medullary collecting duct alpha-intercalated cells. | PMID:12414817, PMID:12579397 | Journal of medical genetics |
| 2003 | Medium | Murine Atp6v1b1 encodes a 513-amino acid protein with 93% identity to human ATP6V1B1; in mouse kidney, the B1 subunit localizes specifically to intercalated cells of the cortical and medullary collecting duct, with expression restricted to kidney and testis. B1 protein levels were not increased after oral acid loading. | PMID:14585495 | Gene |
| 2017 | Medium | In MRL mice, homozygous loss-of-function of Atp6v1b1 causes profound hearing impairment associated with enlarged endolymphatic compartments of the inner ear and alkaline urine without overt metabolic acidosis; the inner ear phenotype is lost on C57BL/6 background, indicating strain-specific genetic modifiers on Chr 13 account for ~20% of hearing threshold variation. | PMID:28934385 | Human molecular genetics |
| 2018 | Medium | Haploinsufficiency of Atp6v1b1 in mice leads to decreased B1, B2, and a4 subunit expression in renal membrane fractions; heterozygous Atp6v1b1+/- mice develop mild incomplete distal renal tubular acidosis under HCl acid load. In Atp6v1b1-/- mice, compensatory downregulation of pendrin occurs specifically in the collecting duct; subcellular localization of a4 and B2 subunits is unchanged across genotypes. | PMID:29843146 | Cellular physiology and biochemistry |
| 2023 | High | The B1 H+-ATPase subunit is required in non-type A intercalated cells for driving pendrin (Cl-/HCO3- exchanger) activity and renal defense against alkalosis; Atp6v1b1-/- mice show impaired pendrin expression, reduced pendrin activity in ex vivo microperfused cortical collecting ducts, blunted β2-adrenergic stimulation of pendrin, and strongly reduced basolateral H+-ATPase activity. Ligation assays revealed impaired assembly of V0 and V1 H+-ATPase domains in the absence of B1. During furosemide treatment, Atp6v1b1-/- mice also showed reduced AQP2 and ENaC expression. | PMID:37990364 | Journal of the American Society of Nephrology : JASN |
| 2020 | Medium | ATP6V1B1 knockout in HER2+ breast cancer cells (SKBR3 and JIMT-1) using CRISPR/Cas9 significantly lowered intracellular pH and caused granzymes (released by NK cells) to accumulate and lose cytotoxic activity intracellularly, leading to resistance to antibody-dependent cellular cytotoxicity (ADCC). This establishes that ATP6V1B1-dependent vacuolar ATPase activity maintains cytoplasmic pH at a level permissive for granzyme bioactivity. | PMID:33000417 | Cancer immunology, immunotherapy : CII |
| 2024 | Low | ATP6V1B1 promotes ovarian cancer cell proliferation, migration, and invasion in vitro, and its knockout inhibits tumor growth in vivo; mechanistically, ATP6V1B1 regulates activation of the mTOR/autophagy pathway, and its knockdown increases cisplatin sensitivity. | PMID:38735913 | Molecular and cellular biochemistry |
| 2021 | Medium | Seven exonic variants in ATP6V1B1 (c.368G>T/p.Gly123Val; c.370C>T/p.Arg124Trp; c.484G>T/p.Glu162*; c.1102G>A/p.Glu368Lys) cause complete or incomplete exon skipping in minigene assays by disrupting exonic splicing enhancers (ESEs), generating exonic splicing silencers, or interfering with recognition of classic splice sites — establishing a splicing mechanism for these apparent missense/nonsense mutations. | PMID:34157794 | Human mutation |
| 2025 | Low | shRNA-mediated knockdown of ATP6V1B1 in primary monocyte-derived dendritic cells increases HIV-1 entry, associated with changes in endosomal pH and impaired fluid-phase endocytosis and phagocytosis, indicating that ATP6V1B1-dependent endosomal acidification restricts HIV-1 entry into dendritic cells via the endocytic pathway. | PMID:40029073 | Journal of virology |

## Citations

- PMID:12414817
- PMID:12579397
- PMID:14585495
- PMID:28934385
- PMID:29843146
- PMID:33000417
- PMID:34157794
- PMID:37990364
- PMID:38735913
- PMID:40029073
