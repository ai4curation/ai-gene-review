# ADD3 notes

ADD3 is the gamma adducin subunit. Its direct human GOA is sparse, so the accepted core rows rely on the curated UniProt record, the ADD1:ADD3 Reactome event, and PAINT/orthology rows within the vertebrate adducin clade. Mouse-specific projections to cell cortex, cell-cell junction and brush border were not promoted into core functions.

2026-12-08 review fixes:

- PMID:8893809, the human gamma-adducin cloning paper, now backs the ADD3 structural-constituent and membrane rows instead of relying only on the curated UniProt summary.
- The generic ADD3 actin-polymerization NAS row keeps a MODIFY to barbed-end capping, but it now cites PMID:29862265 for the core family statement that adducin caps the fast-growing barbed end of actin filaments.
- The PAINT cytoskeleton and plasma-membrane IBAs are still accepted for human ADD3, while the family review asks PAINT to move both IBD assertions to the Bilateria adducin node so the unseeded cnidarian branch no longer inherits them.
- ADD3 core_functions keep GO:0005200 rather than GO:0008093 because human ADD3 carries structural-constituent rows but not a cytoskeletal-anchor row; the accepted spectrin-actin network role is otherwise homologous to the ADD1/ADD2 anchoring function.
- The long UniProt renal/podocyte and renal-blood-flow function block is imported largely by similarity from mouse/rat records; this review keeps it out of ADD3 core functions and suggested GO additions until a direct human ADD3 renal or podocyte assay is cached and reviewed.
