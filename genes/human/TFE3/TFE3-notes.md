# TFE3 manual review notes

Seed family: PTHR45776. TFE3 is the TFEB paralog that shares MiT/TFE bHLH-leucine zipper DNA binding and mTOR/Rag-regulated lysosome-autophagy transcriptional control.

## Core biology

- Human TFE3 was cloned as a helix-loop-helix transcription factor that binds the microE3 motif of the immunoglobulin heavy-chain enhancer [PMID:1685140 "The gene encoding human TFE3, a transcription factor that binds the immunoglobulin heavy-chain enhancer, maps to Xp11.22"].
- Martina et al. showed that human TFE3 translocates from the cytosol to the nucleus under amino-acid starvation or lysosomal stress, binds CLEAR elements in the MCOLN1 promoter, induces lysosomal and autophagy genes, and promotes lysosomal biogenesis and lysosomal exocytosis [PMID:24448649 "The nutrient-responsive transcription factor TFE3 promotes autophagy, lysosomal biogenesis, and clearance of cellular debris"].
- TFE3 also binds Rag GTPases and 14-3-3 in a nutrient-regulated cycle that parallels TFEB. The lysosomal membrane and cytosol rows describe this regulatory shuttling, while the core molecular activity acts in the nucleus at RNA polymerase II cis-regulatory regions.
- FLCN loss increases TFE3 nuclear localization and transcriptional activity in renal cancer models, which supports TFE3 as a regulated MiT/TFE transcription factor but is not a core TFE3 biological process.
- Mouse adipose TFE3 overexpression suppresses brown-fat thermogenesis indirectly by changing ATGL/Foxo1/G0S2/Perilipin1 expression. The local cache for PMID:23885019 is abstract-only, so the human ISS rows for brown-fat differentiation and cold-induced thermogenesis are left `UNDECIDED` rather than read in opposite directions.

## Row-level policy notes

- Bare `GO:0005515 protein binding` IPI rows are removed as uninformative; TFE3 binding to SUMO1, MITF, IPO8, LAMTOR3, or high-throughput interactors is not the core activity.
- The `GO:0045785 positive regulation of cell adhesion` row is sign-inverted by the FLCN/PRCC-TFE3 detachment assay and is corrected to `GO:0007162 negative regulation of cell adhesion`; the FLCN-linked `GO:0045944` row reflects a direct transcriptional output in a disease/tumor context and is accepted.
- Cached GO-CAMs for non-canonical mTORC1 and AMPK/FNIP1 signalling use the broad `GO:0003700` molecular activity for TFE3; this GAF review keeps the same lysosome-organization biology but refines paper-backed direct TFE3 rows to the RNA-polymerase-II-specific activator child where their evidence supports that child.
- Generic transcription factor and DNA-binding terms are true but too broad beside the retained RNA-polymerase-II sequence-specific DNA-binding activator function.
- Mouse genetics in PMID:11930005 provides plausible provenance for the TFE3 osteoclast-differentiation InterPro2GO row, but no cached primary human TFE3 paper reviewed for this PR established a direct human TFE3 role in that lineage process.
