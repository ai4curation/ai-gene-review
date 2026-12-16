---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP11C
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8NB49
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 17
citation_count: 18
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP11C (human)

## Current model (mechanistic narrative)

ATP11C is a P4-type ATPase aminophospholipid flippase that, in complex with its essential subunit CDC50A, actively translocates phosphatidylserine and phosphatidylethanolamine from the exoplasmic to the cytoplasmic leaflet of the plasma membrane, thereby establishing and maintaining membrane lipid asymmetry across erythrocytes, leukocytes, and hepatocytes [PMID:21423173, PMID:21423172, PMID:26944472, PMID:40812423]. Cryo-EM structures captured across the transport cycle define a phosphorylation-driven catalytic mechanism in which domain movements couple to phospholipid binding, with an invariant Lys880 serving as the pivot for helix bending and dephosphorylation, and the substrate-binding pocket (Q79, S91, N352) dictating head-group selectivity such that engineered changes expand specificity from PS/PE to phosphatidylcholine [PMID:32997992, PMID:41237907]; native-membrane structures further show local bilayer distortion around transmembrane helix 2 that facilitates lipid release [PMID:34922944]. Surface activity of ATP11C is dynamically controlled: a C-terminal di-leucine motif (SVRPLL) drives Ca2+/PKC-triggered clathrin-mediated endocytosis, while the splice variant ATP11C-b is anchored to a polarized membrane domain through direct binding of its C-terminal LLxY motif to ezrin [PMID:29123098, PMID:31371488, PMID:34528675]. Loss of ATP11C function causes defective B lymphopoiesis through a block in the pre-B to immature B cell differentiation switch, X-linked congenital hemolytic anemia, and X-linked intrahepatic cholestasis arising from a hepatocyte-intrinsic defect in which ATP11C is required for basolateral localization and stability of bile-salt uptake transporters (OATP1B2/1A1/1A4, NTCP) [PMID:21423173, PMID:21423172, PMID:21518881, PMID:26944472, PMID:26926206, PMID:36753036]. Disease-associated mutations act through loss of function, either by ER retention and proteasomal degradation (T418N) or reduced protein expression and ATPase activity (L789F) [PMID:31253392, PMID:37671681].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0016787 hydrolase activity, GO:0008289 lipid binding, GO:0140104 molecular carrier activity
- **localization:** GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-1266738 Developmental Biology, R-HSA-5653656 Vesicle-mediated transport, R-HSA-1430728 Metabolism
- **partners:** CDC50A, EZRIN, OATP1B2, NTCP
- **complexes:** ATP11C-CDC50A flippase complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | High | ATP11C functions as an aminophospholipid flippase that internalizes phosphatidylserine in pro-B cells; loss-of-function mutations cause defective PS translocation and developmental arrest of B lymphopoiesis, establishing a direct link between flippase activity and B cell differentiation. | PMID:21423173, PMID:21423172 | Nature immunology |
| 2011 | High | ATP11C mutations cause X-linked intrahepatic cholestasis in mice, originating from a non-hematopoietic (liver) cell defect; mutant mice show elevated serum cholic acid and are hypersensitive to dietary cholic acid supplementation, establishing ATP11C as a hepatic transporter preventing cholestasis. | PMID:21518881 | Proceedings of the National Academy of Sciences of the United States of America |
| 2016 | High | ATP11C is the major phosphatidylserine flippase in human erythrocytes; a loss-of-function mutation reduces PS internalization 10-fold and causes X-linked congenital hemolytic anemia, establishing ATP11C as the principal erythrocyte flippase. | PMID:26944472 | Haematologica |
| 2016 | Medium | ATP11C mediates significant flippase activity (PS and PE internalization) in all murine leukocyte subsets; loss of ATP11C results in increased PS exposure on viable pro-B and developing T cells, but only B cell development is blocked. | PMID:26799398 | PloS one |
| 2016 | High | ATP11C localizes to the basolateral membrane of central hepatocytes and is required for basolateral localization of multiple bile salt uptake transporters (OATP1B2, OATP1A1, OATP1A4, NTCP); its loss causes proteasome-dependent degradation of these transporters and impairs hepatic uptake of unconjugated bile salts. | PMID:26926206 | Hepatology (Baltimore, Md.) |
| 2015 | Medium | A nonsense mutation in ATP11C is responsible for the PS uptake defect in UPS-1 cells; exogenous expression of wild-type ATP11C restores PS flipping, establishing ATP11C as the essential flippase for PS in CHO-K1 cells. | PMID:26420878 | Journal of lipid research |
| 2015 | Medium | ATP11C deficiency in mice impairs hepatic sinusoidal uptake of organic anions and reduces expression of OATP transporters in liver plasma membranes, without affecting biliary secretion or canalicular transporter expression. | PMID:26399598 | Molecular pharmacology |
| 2017 | High | ATP11C is internalized from the plasma membrane via clathrin-mediated endocytosis upon Ca2+-mediated PKC activation; a di-leucine motif (SVRPLL) in the cytoplasmic C-terminus of ATP11C becomes functional upon PKC activation, and this regulation is triggered by Ca2+ signaling through Gq-coupled receptors. ATP11A does not undergo the same endocytosis. | PMID:29123098 | Nature communications |
| 2020 | High | Cryo-EM structures of ATP11C in six states at 3.0–4.0 Å resolution reveal the complete transport cycle: phosphorylation-driven domain movements couple with phospholipid binding; three phospholipid-bound states detail head group recognition and acyl chain accommodation in transmembrane grooves; invariant Lys880 and surrounding hydrogen-bond network serve as a pivot for helix bending and dephosphorylation. | PMID:32997992 | Cell reports |
| 2019 | Medium | The C-terminal cytoplasmic region determines splice variant-specific localization: ATP11C-a distributes over the entire plasma membrane, while ATP11C-b localizes to a polarized membrane region; LLXY residues in the ATP11C-b C-terminus are critical for polarized localization. ATP11C-b and ATP11C-a do not undergo endocytosis upon PKC activation, in contrast to ATP11C-a. | PMID:31371488 | Journal of cell science |
| 2019 | Medium | The ATP11C T418N disease-causing mutation reduces flippase activity by causing ER retention and proteasome-mediated degradation rather than catalytic inactivation: mutant protein fails to traffic to the plasma membrane even in the presence of CDC50A, and is partially rescued by proteasome inhibitors. | PMID:31253392 | Biochemical and biophysical research communications |
| 2021 | High | Cryo-EM of ATP11C reconstituted in Nanodiscs reveals distended inner membrane around transmembrane helix 2 in the BeF-stabilized intermediate, suggesting local membrane perturbation facilitates phospholipid release to the lipid bilayer; membrane boundary varies with enzyme conformational state. | PMID:34922944 | The Journal of biological chemistry |
| 2021 | Medium | The polarized localization of ATP11C-b at the plasma membrane is mediated through direct interaction with ezrin; the LLxY motif in the ATP11C-b C-terminus is required for both ezrin binding and polarized localization. ERM proteins (especially ezrin) contribute to ATP11C-b polarization, and ATP11C-b loss causes mislocalization of C-terminally phosphorylated (active) ERM proteins, restored only by ATP11C-b but not ATP11C-a. | PMID:34528675 | Journal of cell science |
| 2023 | Medium | ATP11C loss in pre-B cells does not impair IL-7-dependent proliferation but is required for differentiation of pre-B cells into immature B cells upon IL-7 withdrawal, indicating ATP11C-mediated lipid asymmetry controls the switch from proliferation to differentiation. | PMID:36753036 | Immunologic research |
| 2025 | High | Cryo-EM structure of the ATP11C Q79E mutant in the PC-occluded E2-Pi state reveals a reshaped substrate binding pocket: Q79E mutation plus conformational changes in Ser91 and Asn352 create additional space accommodating the bulky choline headgroup, thereby expanding substrate specificity from PS/PE to include PC. | PMID:41237907 | The Journal of biological chemistry |
| 2025 | Medium | The ATP11C-CDC50A complex maintains PS in the inner membrane leaflet; CRISPR knockout of ATP11C reduces PS flipping efficiency, impairs Newcastle disease virus (NDV) replication, and disrupts virion release; CDC50A mutations D193G/K319E compromise ATP11C activity and reduce PS redistribution by 60%, establishing CDC50A as an essential subunit for ATP11C function. | PMID:40812423 | The Journal of biological chemistry |
| 2023 | Medium | A missense variant ATP11C p.Leu789Phe reduces ATP11C protein expression by 58% in patient RBC ghosts and reduces PS flippase activity to 26% of normal; recombinant mutant expression in HEK293T cells confirms reduced protein expression (27%) and decreased PS-stimulated ATPase activity (57%), establishing loss-of-function as the mechanism causing hemolytic anemia. | PMID:37671681 | American journal of hematology |

## Citations

- PMID:21423172
- PMID:21423173
- PMID:21518881
- PMID:26399598
- PMID:26420878
- PMID:26799398
- PMID:26926206
- PMID:26944472
- PMID:29123098
- PMID:31253392
- PMID:31371488
- PMID:32997992
- PMID:34528675
- PMID:34922944
- PMID:36753036
- PMID:37671681
- PMID:40812423
- PMID:41237907
