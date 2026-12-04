# CPC2 notes

- `just fetch-gene TRYB2 CPC2` seeded 14 existing GO annotations for Q381V1. `just fetch-gene-pmids TRYB2 CPC2` confirmed the GOA-cited and extra PMIDs were cached. The configured deep-research providers were unavailable in this runtime: Falcon/Edison was not installed, the Perplexity fallback was unavailable, and `claude_code` was not logged in.

- CPC2 has no PANTHER `DR` line in the UniProt record, so the absence of IBA is a PANTHER classification gap rather than a terminal PAINT export gap.

- Li et al. 2008 discovered TbCPC1 and TbCPC2 as two kinetoplastid-specific AUK1-associated proteins and argued that AUK1-CPC1-CPC2 is the trypanosome CPC [PMID:18545648, "This finding identifies the TbAUK1-TbCPC1-TbCPC2 complex as the trypanosome CPC with TbCPC1 and TbCPC2 bearing no structural similarity to INCENP, Borealin/Dasra-B or Survivin of other eukaryotes."]. The paper supports the CPC, nucleus, spindle, spindle assembly, chromosome segregation, and cytokinesis rows.

- The two bare `GO:0005515` protein-binding rows cite true CPC1 and TLK1 interaction data, but no specific GO molecular-function term is established for CPC2. The CPC1/CPC2/AUK1 complex row and the CPC/TLK1 chromosome-segregation and cytokinesis process rows capture the functional content better than generic binding.

- PMID:19714224 called Tb11.01.6470 `PNT2` while studying the PUF9 regulon; this is the same locus as CPC2. Its C-terminal myc localization to the mitotic spindle midzone supports the CPC2 spindle-microtubule row.

- The HTP mitochondrial row is the one weak CPC2 row. The live TrypTag JSON record for `Tb927.11.14840` retrieved from `tryptag.org` on 2026-12-04 has a C-terminal call with `mitochondrion`, weak, and `spindle`, plus a separate N-terminal `cytoplasm` points call with faint and targeting-warning flags. The weak mitochondrion signal is kept as non-core rather than core because the directed CPC literature repeatedly places CPC2 in the nucleus/spindle/CPC/cytokinesis trajectory and no mitochondrial CPC2 role is known.
