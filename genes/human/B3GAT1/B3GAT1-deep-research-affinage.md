---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B3GAT1
affinage_run_date: 2026-06-13T19:06:35
uniprot_accession: Q9P2W7
self_evaluation_pairwise: win
faith_pct: 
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

# Affinage mechanistic annotation for B3GAT1 (human)

## Current model (mechanistic narrative)

B3GAT1 (GlcAT-P) is a Golgi-resident beta-1,3-glucuronyltransferase that transfers glucuronic acid onto N-acetyllactosamine (Galβ1-4GlcNAc) acceptors, the terminal step generating the glucuronyl moiety of the HNK-1 carbohydrate epitope [PMID:14993226]. Crystallographic and in vitro analyses define a two-region active site in which a DXD motif (Asp195-Asp196-Asp197) coordinates the UDP donor and catalytic Mn2+, while Val320, Asn321, and Phe245 read out the GlcNAc moiety to enforce strict acceptor specificity for Galβ1-4GlcNAc over Galβ1-3GlcNAc [PMID:14993226]. The enzyme's cellular activity is gated at the secretory pathway: a short isoform localizes to the Golgi and is highly active, whereas a long isoform bearing an N-terminal 13-residue segment is partly retained in the ER because that segment interferes with binding of the small GTPase Sar1 to a dibasic ER-exit motif in the cytoplasmic tail [PMID:19181664]. Functionally, B3GAT1-mediated glucuronylation modifies the antennae of circulating plasma glycoproteins [PMID:21908519], and its expression broadly restricts sialic acid-dependent virus entry—including influenza A and B and enterovirus D68—by depleting cell-surface sialic acid, conferring protection against lethal influenza challenge in mice [PMID:36309510]. The Drosophila ortholog is required for stretch growth of peripheral nerves, with hemocyte- and glia-dependent contributions [PMID:22132223].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity
- **localization:** GO:0005794 Golgi apparatus, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** *(none)*
- **partners:** SAR1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | Crystal structure of human GlcAT-P (B3GAT1) was determined in the presence of UDP (donor substrate product), catalytic Mn2+, and acceptor substrate analogues (N-acetyllactosamine and an asparagine-linked biantennary nonasaccharide). The enzyme has two regions constituting donor and acceptor substrate binding sites. The UDP moiety is recognized by a DXD motif (Asp195-Asp196-Asp197). Terminal galactose of the acceptor is recognized by conserved residues, while Val320, Asn321 (from a neighboring C-terminal loop), and Phe245 interact with the GlcNAc moiety and establish acceptor substrate specificity. The enzyme catalyzes glucuronic acid transfer onto N-acetyllactosamine (Galβ1-4GlcNAc) but not lacto-N-biose (Galβ1-3GlcNAc). | PMID:14993226 | The Journal of biological chemistry |
| 2009 | High | B3GAT1 (GlcAT-P) exists in two isoforms differing by the presence or absence of an N-terminal 13 amino acid segment (P-N13) in the cytoplasmic tail. The short isoform (sGlcAT-P) localizes strictly to the Golgi apparatus and shows significantly higher glucuronylation activity in cells, while the long isoform (lGlcAT-P) is partly retained in the endoplasmic reticulum. The small GTPase Sar1 binds a dibasic motif in the cytoplasmic tail and promotes ER exit; P-N13 interferes with Sar1 binding, thereby retaining lGlcAT-P in the ER and reducing its cellular activity. Attaching P-N13 to another glycosyltransferase (ST8Sia-IV) similarly reduced its activity and caused ER retention, demonstrating a general mechanism. | PMID:19181664 | The Journal of biological chemistry |
| 2011 | Medium | In Drosophila, GlcAT-P (ortholog of mammalian B3GAT1) is required for stretch growth of peripheral nerves during larval development. Loss-of-function mutants display shorter larval peripheral nerves and an elongated ventral nerve cord (VNC) under tension. GlcAT-P is expressed in neurons, motoneurons, central/peripheral nerve glia, and hemocytes. Genetic epistasis showed that the glial gene repo acts as a modifier of GlcAT-P, and loss of repo in a GlcAT-P mutant background enhances VNC elongation. Hemocyte-specific expression of GlcAT-P is critically required for peripheral nerve fiber growth, with glial cells also important in the process. | PMID:22132223 | PloS one |
| 2022 | High | B3GAT1 expression broadly restricts influenza virus infection by preventing cell surface sialic acid expression. Identified in a whole-genome CRISPR activation screen with influenza B virus (IBV), B3GAT1 overexpression blocks IBV, both influenza A subtypes (H1N1, H3N2), and the unrelated enterovirus D68, all of which require sialic acid for cell entry. Respiratory epithelium-specific overexpression of B3GAT1 in mice was well tolerated and protected female mice from lethal challenge with multiple influenza viruses including pandemic-like H1N1. | PMID:36309510 | Nature communications |
| 2011 | Medium | A genome-wide association study identified that a polymorphism at the B3GAT1 locus (rs7928758) is associated with variation in plasma N-glycome profiles. Given the glucuronyltransferase activity of B3GAT1, the study experimentally demonstrated that glucuronic acid is present on antennae of plasma glycoproteins underlying the corresponding HPLC peak, establishing a functional link between B3GAT1 activity and modification of plasma glycoproteins. | PMID:21908519 | Human molecular genetics |

## Citations

- PMID:14993226
- PMID:19181664
- PMID:21908519
- PMID:22132223
- PMID:36309510
