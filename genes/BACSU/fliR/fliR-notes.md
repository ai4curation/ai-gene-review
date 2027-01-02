# fliR (P35537) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS7317): flagellum
assembly and swarming motility. Both sound. Seven rows, all kept; one demoted, one
refined. No source defects.

With FliP and FliQ, one of the three small polytopic membrane proteins forming the core of the
flagellar export gate: the single copy of FliR, with five of FliP and four of FliQ assemble into the helical channel seated in the membrane patch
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
- `GO:0006605` protein targeting refined to `GO:0030254` protein secretion by the type III secretion system.
  The signatures carrying this entry are IPR002010 (Type III secretion system inner membrane R protein) and IPR006303 (Flagellar biosynthesis protein FliR), and the first names the type III system
  itself, so the row's own evidence supports the deeper term.
- This gene also has an **IBA** plasma-membrane row seeded by Salmonella FliR (P33135), the direct counterpart of this protein in the organism where the export gate was first characterised.
