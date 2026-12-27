---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP8A2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9NTI2
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 14
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP8A2 (human)

## Current model (mechanistic narrative)

ATP8A2 is a P4-ATPase phospholipid flippase that uses ATP hydrolysis to actively translocate phosphatidylserine, and to a lesser degree phosphatidylethanolamine, from the exoplasmic to the cytoplasmic leaflet of membranes, thereby maintaining the lipid asymmetry of photoreceptor outer segments and neuronal membranes [PMID:19778899, PMID:24413176]. It functions as an obligate heteromer with the β-subunit CDC50A, whose transmembrane and exocytoplasmic domains and N-linked glycosylation are required for stable expression, ER export, folding, and flippase activity of the complex [PMID:21454556]. Mechanistic dissection places the lipid substrate on a translocation pathway running between transmembrane segments M2 and M4, with N359 (M4) recognizing the lipid head group on the exoplasmic side and a hydrophobic gate centered on I364 controlling release into the cytoplasmic leaflet, while N905 in M6 is essential for the lipid-substrate-induced dephosphorylation (E2P→E2) step of the reaction cycle [PMID:24706822, PMID:30760526, PMID:37678495]. Translocation of the negatively charged phosphatidylserine head group is electrogenic, with the principal charge movement occurring as the lipid is released and reoriented near positively charged residues at the cytoplasmic bilayer border [PMID:31371510, PMID:35945663]; activity is further tuned by C-terminal autoinhibitory and anti-autoinhibitory domains that also govern folding and ER exit [PMID:27932490, PMID:39662833]. ATP8A2 acts with CDC50A to promote neurite outgrowth, and loss of the flippase causes shortened photoreceptor outer segments, photoreceptor and spiral ganglion degeneration, phosphatidylserine externalization, and immune-mediated neurodegeneration [PMID:22641037, PMID:24413176, PMID:41394670]. Missense variants from patients with the neurodevelopmental disorder CAMRQ4 abolish ATPase activity either by misfolding and proteasomal degradation or by retaining folding while lacking catalytic function [PMID:31397519, PMID:31612321].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0008289 lipid binding, GO:0016787 hydrolase activity, GO:0140104 molecular carrier activity
- **localization:** GO:0005929 cilium, GO:0005886 plasma membrane, GO:0005794 Golgi apparatus, GO:0005768 endosome, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-382551 Transport of small molecules, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease
- **partners:** CDC50A
- **complexes:** ATP8A2–CDC50A flippase complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | High | ATP8A2 (Atp8a2) localizes to outer segment disc membranes of rod and cone photoreceptor cells. Purified ATP8A2 exhibits ATPase activity stimulated by phosphatidylserine and phosphatidylethanolamine but not phosphatidylcholine. When reconstituted into liposomes, purified ATP8A2 flips fluorescent-labeled phosphatidylserine from the inner (exocytoplasmic) to the outer (cytoplasmic) leaflet in an ATP-dependent manner, providing the first direct biochemical evidence that a purified P4-ATPase can translocate aminophospholipids across membranes. | PMID:19778899 | The Journal of biological chemistry |
| 2011 | High | CDC50A is the obligate β-subunit of ATP8A2. Mass spectrometry and Western blotting showed CDC50A co-purifies with ATP8A2 from photoreceptor membranes. In HEK293T cells, ATP8A2 assembles with CDC50A (but not CDC50B) to form a heteromeric complex required for stable expression, ER export, correct folding, and phosphatidylserine flippase activity. Both transmembrane and exocytoplasmic domains of CDC50A are required for a functional complex. N-linked oligosaccharides on CDC50A are required for stable expression of active complex. | PMID:21454556 | The Journal of biological chemistry |
| 2012 | Medium | ATP8A2 overexpression in NGF-induced PC12 cells and primary rat hippocampal neurons increases neurite outgrowth length. Co-overexpression of ATP8A2 with CDC50A enhances this effect, and RNAi knockdown of CDC50A in hippocampal neurons reduces neurite outgrowth, establishing that ATP8A2 acts in synergy with CDC50A to promote neurite outgrowth. | PMID:22641037 | FEBS letters |
| 2014 | High | Isoleucine-364 (I364) in transmembrane segment M4 of ATP8A2 is critical for release of phosphatidylserine into the cytosolic leaflet, functioning as part of a hydrophobic gate. Asparagine-359 (N359) in M4 is involved in lipid substrate recognition on the exoplasmic side. Mutagenesis and kinetic analysis of partial ATPase reaction steps, supported by structural homology modeling and molecular dynamics simulations, indicate the lipid head group passes near I364 and that I364 and adjacent hydrophobic residues gate a pathway outlined by transmembrane segments M1, M2, M4, and M6. | PMID:24706822 | Proceedings of the National Academy of Sciences of the United States of America |
| 2014 | High | ATP8A2-deficient mice have shortened photoreceptor outer segments, reduced photoresponses, decreased photoreceptor viability, altered phosphatidylserine and phosphatidylethanolamine composition in outer segments, and reduced rhodopsin content. ATP8A2 deficiency also causes auditory brainstem response threshold elevation and spiral ganglion cell degeneration, establishing roles in photoreceptor and spiral ganglion cell function and survival via phospholipid composition maintenance. | PMID:24413176 | Journal of cell science |
| 2016 | High | The C-terminus of ATP8A2 contains an autoinhibitory domain and an anti-autoinhibitory domain. Deletion of the C-terminal 33 residues reduces phosphatidylserine-dependent ATPase activity and flippase activity; these reductions are reversed by larger deletions (60–80 residues). The C-terminus is also important for efficient protein folding and ER exit. Unlike yeast Drs2, ATP8A2 is not regulated by phosphoinositides but undergoes phosphorylation on a serine within a CaMKII target motif. | PMID:27932490 | Molecular biology of the cell |
| 2019 | High | Phosphatidylserine translocation by ATP8A2 is electrogenic: ATP8A2 generates a transient electrical current in the presence of ATP and phosphatidylserine (negatively charged substrate), whereas phosphatidylethanolamine produces only a diminutive current. The mutation E198Q (blocks dephosphorylation) abolishes this current, and I364M (disease-associated) strongly interferes with electrogenic lipid translocation. No charged substrate is countertransported, distinguishing P4-ATPases from P2-ATPases. | PMID:31371510 | Proceedings of the National Academy of Sciences of the United States of America |
| 2019 | High | Asparagine-905 (N905) in transmembrane segment M6 of ATP8A2 is essential for lipid substrate-induced dephosphorylation (E2P→E2 step). All N905 substitution mutants (N905A/D/E/H/L/Q/R) showed very low activity and dramatic insensitivity to lipid substrate. Valine-906 is approached by the lipid substrate during translocation. N905 aligns with key ion-binding residues of P2-ATPase ion pumps, supporting a mechanistic resemblance despite the peripheral location of the flippase translocation pathway. | PMID:30760526 | The Journal of biological chemistry |
| 2019 | Medium | Disease-associated missense variants p.Ile376Met and p.Lys429Met express at normal levels and localize preferentially to Golgi-recycling endosomes but are devoid of ATPase activity, indicating folding without catalytic function. Variants p.Lys429Asn, p.Ala544Pro, p.Arg625Trp, and p.Trp702Arg express poorly, localize to the ER, lack ATPase activity, and are stabilized by proteasome inhibitor MG132, indicating misfolding and proteasomal degradation. | PMID:31397519 | Human mutation |
| 2019 | Medium | Functional studies of missense mutations in ATP8A2 from CAMRQ4 patients showed four of five missense variants had very low protein levels and lacked phosphatidylserine-activated ATPase activity; one variant (p.Ile215Leu) expressed at normal levels and retained phospholipid-activated ATPase activity similar to wild-type. | PMID:31612321 | Journal of neurology |
| 2022 | Medium | Using solid-supported membrane electrophysiology and mutagenesis, the main electrogenic event in ATP8A2 occurs during release of bound phosphatidylserine to the cytoplasmic leaflet. Positively charged lysine and arginine residues near the cytoplasmic border of the lipid bilayer interact with the phospholipid substrate during translocation and reorientation for insertion into the cytoplasmic leaflet. | PMID:35945663 | FEBS letters |
| 2023 | High | Comprehensive mutagenesis of all residues in transmembrane segments M1, M2, M3, and M4 of ATP8A2 (130 new mutants) supports a lipid translocation pathway between M2 and M4 ('M2-M4 path'). Residues in this path have side chains capable of zipper-like ionic/hydrogen bond interactions with each other and the lipid head group. The M2-M4 path and the exoplasmic entry site are conformationally coupled, and some M2-M4 path mutations cause loss of lipid specificity. | PMID:37678495 | Biochimica et biophysica acta. Molecular cell research |
| 2024 | Medium | Mass spectrometry confirmed that bovine ATP8A2, like human ATP8A2, has an extended N-terminal segment not present in the mouse ortholog; this segment enhances protein expression without affecting cellular localization or phosphatidylserine-activated ATPase activity. The conserved GYAFS motif in the C-terminal segment plays a role in autoinhibition and efficient folding of ATP8A2 into a functional protein. | PMID:39662833 | The Journal of biological chemistry |
| 2025 | Medium | ATP8A2 is a target of TDP-43 cryptic exon suppression; TDP-43 depletion in human neurons and ALS-FTD patient brains leads to significant dysregulation of ATP8A2 splicing. In mice, Atp8a2 knockout increases phosphatidylserine (PS) exposure on the outer leaflet and promotes neuroinflammation. Depletion of peripheral macrophages rescues motor axon degeneration and doubles Atp8a2 knockout mouse lifespan; co-depletion of peripheral macrophages and central microglia quadruples lifespan and improves coordination, establishing that immune-mediated neurodegeneration downstream of PS externalization is a primary disease mechanism. | PMID:41394670 | bioRxiv |

## Citations

- PMID:19778899
- PMID:21454556
- PMID:22641037
- PMID:24413176
- PMID:24706822
- PMID:27932490
- PMID:30760526
- PMID:31371510
- PMID:31397519
- PMID:31612321
- PMID:35945663
- PMID:37678495
- PMID:39662833
- PMID:41394670
