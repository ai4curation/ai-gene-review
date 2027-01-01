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

Non-neuronal roles exist in rat urothelium [source: PMID:22250215 "Immunofluorescent staining of both whole bladder tissue and primary urothelial cultures from the rat demonstrated that the urothelium contains both α3* and α7 receptors."] and rat mast cells [source: PMID:20505147 "the rat mast/basophil cell line RBL-2H3 expresses nicotinic acetylcholine receptors (nAChRs) alpha7, alpha9, and alpha10"]. T-cell metabotropic calcium signalling is documented on human T cells [source: PMID:17709503 "fails to form a ligand-gated Ca(2+) channel"].

Amyloid-beta binds human alpha-7 [source: PMID:10681545 "Receptor binding experiments show that Abeta(1-42) and alpha7nAChR bind with high affinity, and this interaction can be inhibited by alpha7nAChR ligands."]. Rat cortical extracts also yield alpha-7 with Lynx1 [source: PMID:27460145 "a water-soluble variant of human Lynx1 (Ws-Lynx1) isolates α3, α4, α5, α6, α7, β2, and β4 nAChR subunits from human and rat cortical extracts"].

### Curation choices

- Core molecular function is acetylcholine-gated cation-channel activity, with acetylcholine binding and transmembrane receptor signalling as companion core activities. Generic ion-channel and ligand-gated channel terms are TOO_GENERAL beside GO:0022848.
- Bare protein-binding IPI rows are REMOVE under the protein-binding policy. Homodimerization is MODIFY to identical protein binding because the assembly is a pentamer.
- Plasma membrane, postsynaptic membrane and the acetylcholine-gated channel complex are core locations. Other neuronal compartments are KEEP_AS_NON_CORE.
- The TAS endoplasmic-reticulum membrane row cites PMID:22250215, whose abstract describes ryanodine-sensitive store calcium after alpha-7 stimulation, not an ER-membrane residence of the receptor. MARK_AS_OVER_ANNOTATED.
- Distant mouse knockout phenotypes transferred by ISO (sperm motility, ovulation, baroreflex heart rate, cold, food) are MARK_AS_OVER_ANNOTATED: necessity is not participation.
- Inflammatory ISO/ISS rows are KEEP_AS_NON_CORE. Rat mast-cell and urothelial papers support a non-neuronal signalling branch; macrophage TNF/NF-kappaB mechanism remains largely ortholog evidence.
- PMID:37402853 reports reduced Chrna7 mRNA after ethanol, not a receptor-executed ethanol response. MARK_AS_OVER_ANNOTATED.
- IBA rows are kept: each PAINT node has Chrna7 or a one-to-one ortholog among the seeds, and rat experimental rows already support the same claims.

### Validation

- `just validate rat Chrna7` passed with no warnings.
- `just validate-quotes` verified the review, notes and checklist quotes.
- History record `history/genes/rat/Chrna7/2027-01-01T230251Z-cursor-7b254e.yaml` passed `just validate-history`.
- Checklist `lcv check` passed.
