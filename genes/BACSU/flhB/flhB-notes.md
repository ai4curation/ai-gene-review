# flhB (P35538, BSU35290) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS7120): flagellum
assembly and swarming motility. Both sound. Eight rows, all kept; two demoted for
granularity, one refined. No source defects.

One of the nine proteins the screen found **strictly** required for FlgM secretion. Its
N-terminal transmembrane region is part of the export gate; its cytoplasmic domain is
the substrate specificity switch, autocleaved at a conserved site once the hook has
reached its proper length, after which the apparatus stops exporting rod and hook
subunits and starts exporting the filament proteins.

That autocleavage is why the assembly row reads as genuine participation rather than
mere necessity: the step that changes what gets exported happens *in this protein*.
Worth stating explicitly, because every gene in this batch is "required for assembly"
and the participation test is what separates the ones that do some of the work.

## Two demotions, one refinement

- `GO:0009306` protein secretion (IPR006135, "Type III secretion system substrate
  exporter") → **MODIFY** to `GO:0030254`. The signature names the system; the
  replacement is a descendant. Same move as on flhA, fliP, fliQ, fliR.
- `GO:0015031` protein transport (IPR006136) → **TOO_GENERAL**. Entailed by the term
  above, which names the system, the direction and the mechanism. The mapping is not
  faulted: IPR006136 is the FlhB-specific signature and a protein-transport term is a
  defensible thing to hang on it.
- `GO:0016020` membrane → **TOO_GENERAL** against two plasma-membrane lines, as
  everywhere in this batch.

The entry is clean: it records the autocleavage site and the specificity-switch role,
and nothing on it needed correcting.
