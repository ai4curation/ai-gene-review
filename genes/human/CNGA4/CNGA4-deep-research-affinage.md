---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CNGA4
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: Q8IV77
self_evaluation_pairwise: win
n_discoveries: 15
citation_count: 15
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CNGA4 (human)

## Current model (mechanistic narrative)

CNGA4 is a modulatory subunit of the heteromeric olfactory cyclic-nucleotide-gated (CNG) channel that shapes the speed, sensitivity, and adaptation of odorant transduction in olfactory sensory neurons [PMID:9539801, PMID:12649326]. It cannot form functional homomeric channels: a tripeptide in its C-linker prevents cAMP from driving assembly of the C-terminal domains into a tetrameric gating ring, abolishing ligand-induced gating in the homomer [PMID:15572113]. When coassembled with the principal CNGA2 subunit and CNGB1b, CNGA4 contributes its cyclic-nucleotide-binding region to tune the channel's cAMP selectivity and sensitivity toward the native olfactory phenotype, with a single CNBR residue (M475) setting the cAMP/cGMP selectivity ratio [PMID:9539801, PMID:10777729], and it stabilizes the channel open state at low cAMP [PMID:19822638]. CNGA4 accelerates Ca2+-calmodulin-mediated desensitization and deactivation of the channel, providing the rapid negative feedback required for odorant adaptation and for discrimination against an adapting background, both at the level of channel kinetics and of animal behavior [PMID:11739959, PMID:11739960, PMID:12649326, PMID:27405959]. Together with CNGB1b, CNGA4 is also required for ciliary trafficking of the assembled channel: in CNGA4-deficient mice the channel reaches the plasma membrane of olfactory knobs but fails to enter the cilia [PMID:16782012, PMID:16980309]. Beyond olfaction, CNGA4 has been identified as the CNG subunit underlying a long rebound depolarization in lateral habenular neurons [PMID:40168081].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** *(none)*
- **localization:** GO:0005929 cilium, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-9709957 Sensory Perception, R-HSA-112316 Neuronal System
- **partners:** CNGA2, CNGB1, KIF17, CALM1
- **complexes:** Olfactory CNG channel (CNGA2/CNGA4/CNGB1b)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1996 | Low | The CNGA4 (oCNC2/CNG5) subunit mRNA is expressed in vomeronasal organ (VNO) sensory neurons but not in main olfactory epithelium neurons (which express the oCNC1/CNGA2 subunit), indicating distinct CNG channel subunit composition in the two olfactory organs. | PMID:8637879 | Proceedings of the National Academy of Sciences |
| 1998 | High | CNGA4 (CNG4.3), cloned from rat olfactory epithelium, is an isoform of the rod photoreceptor beta subunit that lacks the N-terminal glutamic acid-rich domain; coexpression with CNGA2 increases cAMP sensitivity, weakens outward rectification in extracellular Ca2+, reduces relative Ca2+ permeability, and enhances L-cis diltiazem sensitivity. Coexpression of CNGA2 + CNGA4 + CNGB1b (CNG5) yields cAMP sensitivity near that of the native olfactory channel. | PMID:9539801 | Proceedings of the National Academy of Sciences |
| 2000 | High | The CNGA4 (CNG5/beta) subunit increases cAMP selectivity of heteromeric olfactory CNG channels primarily through its cyclic nucleotide-binding region (CNBR); a single residue (M475) in the CNBR accounts for the altered cAMP/cGMP selectivity ratio. Ligand-independent effects of CNGA4 (voltage dependence, Mg2+ block properties, desensitization) reside outside the CNBR. | PMID:10777729 | Biophysical Journal |
| 2001 | High | Targeted deletion of CNGA4 in mice results in defective Ca2+-calmodulin-mediated desensitization of the olfactory CNG channel; excised membrane patches from CNGA4-null mice showed slower Ca2+-calmodulin-mediated channel desensitization, establishing that CNGA4 accelerates Ca2+-mediated negative feedback in olfactory signaling and is required for rapid odorant adaptation. | PMID:11739959 | Science |
| 2001 | High | Ca2+-calmodulin-mediated negative feedback inhibition of the olfactory CNG channel requires both modulatory subunits CNGA4 and CNGB1b in addition to the principal CNGA2 subunit; CNGA2 alone (which possesses the CaM-binding site) is insufficient for rapid Ca2+-dependent adaptation without these auxiliary subunits. | PMID:11739960, PMID:11739959 | Science |
| 2001 | Medium | The cyclic nucleotide-binding domain (BD) of CNGA4 (beta/CNG5 subunit), when placed in a chimeric subunit with alpha-subunit transmembrane domains, can couple ligand binding to channel opening with higher opening efficacy and lower K1/2 than the corresponding alpha-subunit BD; both the roll subdomain and C-helix subdomain of CNGA4's BD contribute to this enhanced efficacy. | PMID:11696610 | Journal of General Physiology |
| 2003 | High | CNGA4-null mice are profoundly impaired in the detection and discrimination of olfactory stimuli in the presence of an adapting background odor in operant conditioning tasks, demonstrating that Ca2+-dependent CNG channel desensitization mediated by CNGA4 is essential for odor discrimination and adaptation in behaving animals. | PMID:12649326 | Proceedings of the National Academy of Sciences |
| 2004 | High | The inability of CNGA4 to form functional homomeric channels was localized to a tripeptide in its C-linker domain. This tripeptide decreases the efficacy of ligand gating by preventing cAMP-induced assembly of C-terminal domains into a tetrameric gating ring, as demonstrated by analytical ultracentrifugation showing that cAMP causes gating ring disassembly when the CNGA4 tripeptide is present. | PMID:15572113 | Neuron |
| 2006 | High | Ciliary trafficking of the olfactory CNG channel (comprising CNGA2, CNGA4, CNGB1b) requires heteroassembly with CNGB1b, which contains a critical C-terminal RVxP motif; CNGA4 alone is insufficient for ciliary targeting. Additionally, the kinesin-2 motor KIF17 is required for anterograde transport of the olfactory CNG channel into cilia. | PMID:16782012 | Current Biology |
| 2006 | High | In CNGB1-deficient mice, a CNGA2/CNGA4 channel is present in the olfactory epithelium (confirmed by co-immunoprecipitation) and traffics to the plasma membrane of olfactory knobs but fails to enter olfactory cilia. A similar ciliary trafficking defect occurs in CNGA4-deficient mice, demonstrating that both CNGA4 and CNGB1 are required for ciliary targeting of the olfactory CNG channel. | PMID:16980309 | Journal of Biological Chemistry |
| 2006 | High | Disruption of CNGA4 in mice reveals a profound defect in adaptation of MHC class I peptide-evoked field potentials in the main olfactory epithelium, showing that CNGA4 is required for adaptation to nonvolatile immune peptide olfactory cues. | PMID:16481428 | Journal of Neuroscience |
| 2009 | Medium | Using site-directed mutagenesis and patch-clamp analysis, CNGA4 was assigned to a functional module that stabilizes the open state of the olfactory CNG channel at low cAMP concentrations (distinct from the channel-opening module in CNGA2 and the Ca2+-dependent feedback inhibition module), defining the gating logic of the olfactory transduction channel. | PMID:19822638 | Journal of General Physiology |
| 2011 | Medium | The LQ-type calmodulin-binding site of CNGA4 binds Ca2+-calmodulin at 10-fold higher Ca2+ concentrations than the corresponding site on CNGB1, providing biochemical evidence against a primary role for CNGA4 in Ca2+-calmodulin feedback inhibition; the data suggest feedback control is the exclusive role of B-subunits. | PMID:21413724 | Biochemistry |
| 2016 | Medium | In heterotetrameric olfactory CNG channels, the CNGA4 subunit (alongside CNGB1b) binds cyclic nucleotides and accelerates channel deactivation; both modulatory subunits contribute to rapid termination of the odorant signal, as shown by simultaneous ligand-binding and channel-activation measurements. | PMID:27405959 | Scientific Reports |
| 2025 | Medium | In lateral habenular neurons, the long depolarizing phase of rebound depolarizing potentials is mediated by CNG channels activated via electrical coupling between neurons and non-neuronal cells (oligodendrocytes/OPCs); RNA-sequencing and genome editing experiments identified Cnga4 as the primary CNG channel subtype responsible for this long depolarization, and Cnga4 expression is decreased in stress-susceptible mice. | PMID:40168081 | Journal of Physiology |

## Citations

- PMID:10777729
- PMID:11696610
- PMID:11739959
- PMID:11739960
- PMID:12649326
- PMID:15572113
- PMID:16481428
- PMID:16782012
- PMID:16980309
- PMID:19822638
- PMID:21413724
- PMID:27405959
- PMID:40168081
- PMID:8637879
- PMID:9539801
