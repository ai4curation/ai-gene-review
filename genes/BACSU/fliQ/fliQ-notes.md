# fliQ (P35535) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS7118): flagellum
assembly and swarming motility. Both sound. Seven rows, all kept; one demoted, one
refined. No source defects.

With FliP and FliR, one of the three small polytopic membrane proteins forming the core of the
flagellar export gate: four copies of FliQ, five of FliP and one of FliR assemble into the helical channel seated in the membrane patch
enclosed by the MS ring, through which every flagellar subunit beyond the basal body is
threaded unfolded. One of the nine proteins the screen found strictly required for FlgM
secretion.

The verdicts mirror fliP's, and the reasoning is recorded once there
(`genes/BACSU/fliP/fliP-notes.md`):

- **plasma membrane** and **basal body** both accepted, because they say different
  things — which membrane the protein spans, and which structure it belongs to. The
  basal body is what `core_functions.locations` names, and is as fine as GO allows,
  there being no component term for the flagellum's type III export apparatus.
- **membrane** too general against the plasma-membrane row.
- `GO:0009306` protein secretion refined to `GO:0030254` protein secretion by the type III secretion system.
  The signatures carrying this entry are IPR002191 (Bacterial export protein family 3) and IPR006305 (Flagellar biosynthesis protein FliQ), and the first names the type III system
  itself, so the row's own evidence supports the deeper term.
- This gene also has an **IBA** assembly row seeded by this protein itself, which is the expected marker that the node rests on experimental evidence from the target rather than a sign of circularity.
