# Chrna7 notes

## 2027-01-01 first review

Rat Chrna7 (UniProtKB:Q05941) is the alpha-7 subunit of neuronal nicotinic acetylcholine receptors. This folder already held an INITIALIZED stub with 209 PENDING rows; the only history record (2026-12-20) states that the review itself was not started. No open pull request named Chrna7.

Campaign storage at the start of this review was about 14 GB under `/agent` (checkout plus caches), below the 30 GB campaign budget. This worker is one unfinished workstream.

### Fetch and research

- `just fetch-gene rat Chrna7` reused the existing UniProt and GOA files. The GOA tsv has 217 rows; the stub YAML has 209 because some GOA lines collapse on term, evidence and reference.
- `just deep-research-falcon rat Chrna7 --fallback perplexity-lite` failed: Falcon/Edison and Perplexity keys are unset (`No research providers available`). No provider report was written. The review uses cached papers and the UniProt record.
- `just fetch-gene-pmids rat Chrna7` cached 32/32 GOA PMIDs.
- `just mod-description-deep-research rat Chrna7` returned `no_curated: 1`. RGD has no hand-written gene description (`projects/MOD_DESCRIPTIONS.md`).
- `just phylo rat Chrna7` wrote `Chrna7-phylo.yaml` (11 IBA rows). `just paint-losses rat Chrna7` found no IRD or IKR on the lineage.

### Core biology

The subunit is a 502-residue Cys-loop chain with a signal peptide, four transmembrane helices and a large cytoplasmic loop [source: file:rat/Chrna7/Chrna7-uniprot.txt "Neuronal acetylcholine receptor subunit alpha-7"]. Rat brain and PC12 bungarotoxin receptors are alpha-7 pentamers [source: PMID:10627589 "Evidence is presented that alpha-bungarotoxin (Bgt)-binding nicotinic receptors found in pheochromocytoma 12 (PC12) cells are pentamers composed solely of alpha7 subunits."]. Cloned rat alpha-7 forms a calcium-permeable cation channel [source: PMID:7678857 "A significant proportion of the current through alpha 7-channels is carried by Ca2+."]. Hippocampal dendrites show alpha-7 currents and calcium transients [source: PMID:17510177 "we examined the alpha 7 nAChR-mediated currents and [Ca2+]i transients in the dendrites of rat hippocampal CA1 interneurons in the slice."].

The receptor sits at plasma-membrane synapses: hippocampal immunogold labels pre- and postsynaptic elements [source: PMID:11588172 "alpha7 nAChRs are present at nearly all synapses in CA1 stratum radiatum, with immunolabeling present at both presynaptic and postsynaptic elements."]. PC12 alpha-7 co-fractionates with lipid rafts and adenylyl cyclase 6 [source: PMID:12748066 "nAChR alpha 7 existed in low-density, cholesterol-enriched plasma membrane microdomains known as lipid rafts where flotillin also exists."].

Non-neuronal roles exist in rat urothelium, where agonist stimulation raises calcium [source: PMID:22250215 "nAChR stimulation increased [Ca2+]i through"], and in rat mast cells, where nanomolar nicotine blocks late-phase activation through alpha-7/alpha-9/alpha-10 receptors [source: PMID:20505147 "NT in nanomolar quantities blocked the delayed phase of mast cell activation through α7/α9/α10 nAChRs and inhibited the cPLA2/MAP kinase pathway"]. Human T cells use alpha-7 for a nicotine-induced calcium rise [source: PMID:17709503 "cells express alpha7-nAChRs that are critical in increasing [Ca(2+)](i) in"]; that rise is store release requiring TCR/CD3, and the paper reports that T-cell alpha-7 fails to form a ligand-gated calcium channel.

Amyloid-beta binds human alpha-7 [source: PMID:10681545 "Receptor binding experiments show that Abeta(1-42) and alpha7nAChR bind with high affinity, and this interaction can be inhibited by alpha7nAChR ligands."]. Rat cortical extracts also yield alpha-7 with Lynx1 [source: PMID:27460145 "a water-soluble variant of human Lynx1 (Ws-Lynx1) isolates α3, α4, α5, α6, α7, β2, and β4 nAChR subunits from human and rat cortical extracts"].

### Curation choices

- Core molecular function is acetylcholine-gated cation-channel activity. Non-neuronal urothelial and mast-cell signalling is the same receptor activity in another tissue, so it sits in the single core branch rather than a second branch on GO:0004888. GO:0004888 is TOO_GENERAL beside accepted GO:0015464. Generic ion-channel terms are TOO_GENERAL beside GO:0022848.
- Bare protein-binding IPI rows are REMOVE under the protein-binding policy. Homodimerization is MODIFY to identical protein binding because the assembly is a pentamer.
- Plasma membrane, postsynaptic membrane and the acetylcholine-gated channel complex are core locations. Other neuronal compartments are KEEP_AS_NON_CORE. Growth-cone targeting is KEEP_AS_NON_CORE from PMID:24350810.
- The TAS endoplasmic-reticulum membrane row cites PMID:22250215, whose abstract describes ryanodine-sensitive store calcium after alpha-7 stimulation, not an ER-membrane residence of the receptor. MARK_AS_OVER_ANNOTATED.
- PMID:11588172 associates spine-apparatus immunolabel with insertion and internalization. The is_active_in spine-apparatus row is MARK_AS_OVER_ANNOTATED: a trafficking pool is not where the channel acts.
- PMID:7678857 uses an endogenous oocyte chloride conductance as a reporter of alpha-7 calcium permeation. GO:0017081 is MARK_AS_OVER_ANNOTATED.
- ISO rows with no rat assay in the cached papers cite GO_REF:0000121 without a supporting_text quote. The UniProt FUNCTION fragment about homopentameric receptors does not bear on those claims.
- Distant mouse knockout phenotypes transferred by ISO (sperm motility, ovulation, baroreflex heart rate, cold, food) are MARK_AS_OVER_ANNOTATED: necessity is not participation.
- Inflammatory ISO/ISS rows are KEEP_AS_NON_CORE. Rat mast-cell and urothelial papers support a non-neuronal signalling branch; macrophage TNF/NF-kappaB mechanism remains largely ortholog evidence.
- PMID:37402853 reports reduced Chrna7 mRNA after ethanol, not a receptor-executed ethanol response. MARK_AS_OVER_ANNOTATED.
- IBA rows are kept: each PAINT node has Chrna7 or a one-to-one ortholog among the seeds, and rat experimental rows already support the same claims.

### Review follow-up

The automated review on the content PR asked for five fixes. GO:0017081 is now MARK_AS_OVER_ANNOTATED. The T-cell quote now states the calcium rise the paper reports. The second core branch was folded into the channel branch, with functional urothelial and mast-cell quotes. Unrelated UniProt padding quotes were dropped. The spine-apparatus is_active_in row is MARK_AS_OVER_ANNOTATED. Growth-cone KEEP_AS_NON_CORE and the carbamate reason were updated because those suggestions were cheap and supported. GO:0005230 TOO_GENERAL and the GO:0042803 MODIFY were left unchanged.

### Validation

- `just validate rat Chrna7` passed with no warnings after the review-comment edits.
- `just validate-quotes` verified the review, notes and follow-up checklist quotes.
- History record `history/genes/rat/Chrna7/2027-01-01T232437Z-cursor-af1910.yaml` passed `just validate-history`.
- Checklist `lcv check` passed for `rubrics/checklists/genes/rat/Chrna7/2027-01-01T232437Z-cursor-af1910.checklist.yaml`.
