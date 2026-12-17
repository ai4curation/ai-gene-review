# DAB2 notes

Deep research was unavailable for this run because the configured deep-research wrapper only exposed `claude_code`, and the attempted Falcon/Perplexity fallback failed before creating provider output.

## Review notes

- PTHR47695 places human DAB2 in PANTHER:PTHR47695:SF5, the official DISABLED HOMOLOG 2 subfamily.
- DAB2 is a CLASP: the PTB/PID domain binds selected NPXY cargo tails, while C-terminal motifs bind clathrin, AP-2 and endocytic accessory proteins.
- The PTN002599544 PAINT node is the DAB2 vertebrate node. Its GO:0035615 clathrin-cargo adaptor, GO:0005905 clathrin-coated pit, GO:0006898 receptor-mediated endocytosis, GO:0045807 positive regulation of endocytosis and GO:0090090 negative regulation of canonical Wnt signaling rows are sound for DAB2.
- The GO:0038024 cargo receptor activity row at the same PAINT node is stale: DAB2 sorts cargo into clathrin-coated pits but is not a transmembrane cargo receptor. GO:0035615 clathrin-cargo adaptor activity is already on the same PAINT node and is the exact molecular-function replacement.
- Reactome's early LDLR/LRP2/CLASP events support cytosolic DAB2 at nascent clathrin-coated pits. Later PIK3C2A, BAR-domain, dynamin, synaptojanin, auxilin, HSPA8 and RAB5/AP-2 uncoating events are downstream of the DAB2 cargo-selection step, but their GO:0005829 rows remain true because the broad cytosol location applies across the clathrin-mediated endocytosis cascade; the same propagation does not put DAB2 on lysosomal membranes in terminal gap-junction degradation events.
- The HPA GO:0005886 IDA row for DAB2 is present in GOA via GO_REF:0000052, but the repository has no HPA immunofluorescence image, cell-line annotation, or plasma-membrane staining statement to quote. The row is accepted because PMID:19581412 independently places human DAB2 in coated pits dispersed over the cell surface, and the Reactome GO:0005886 rows are accepted because Reactome recruits DAB2 to Cx43-based gap junctions at the plasma membrane.
