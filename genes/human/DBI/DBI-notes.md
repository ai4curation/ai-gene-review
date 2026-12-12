# DBI review notes

## 2026-12-07 - PTHR23310 family review

DBI (HGNC:2690; UniProt P07108) was reviewed as the canonical human short
acyl-CoA-binding protein in PTHR23310. Native initialization supplied 18 GOA
rows and six alternative products; all GOA rows, WITH/FROM values and isoforms
are preserved.

Deep research through the configured providers was unavailable, so the review
uses a manual primary-source pass over the cached abstracts/full texts, the
frozen UniProt flat file, the GOA file, the PANTHER/PAINT slice and the
generated phylogenetic extract. The GOA file was checked after fetch and
contains 18 non-header rows.

### Acyl-CoA binding and lipid remodeling

PMID:21079819 reports that recombinant human ACBP effectively binds
palmitoyl-CoA in vitro, shifts from a monomeric to a dimeric state, and that
ligand binding is involved in erythrocytic membrane phosphatidylcholine
remodeling but not protein acylation. Its abstract supports GO:0036042,
GO:0036151, GO:0032994 and GO:0042802. It does not state a
positive-regulation-of-phospholipid-transport effect, so the UniProt IDA
GO:2001140 row is left UNDECIDED instead of being removed from an abstract-only
cache.

The two root PAINT rows are sound for DBI. GO:0000062 is self-seeded by human
P07108 in the PAINT file, and GO:0006631 is consistent with DBI's palmitoyl-CoA
binding and PC remodeling.

### Location rows

PMID:17953517 is abstract-only and studies fluorescently labelled bovine ACBP
injected into living mammalian cells. Its abstract supports ligand-dependent
ER/Golgi association but not the ER lumen. The three ER rows and three Golgi
rows are kept as non-core, partly through the native UniProt synthesis. The
Reactome R-HSA-8848246 record explicitly places the DBI/ACBD7 acyl-CoA-binding
event in GO:0005788 endoplasmic reticulum lumen; that native row is marked as
over-annotated and carries a source_defects CHECK asking Reactome to revisit
the compartment.

The exosome rows from PMID:20458337 and PMID:23533145 are high-throughput
proteomics contexts that were not verified to DBI-specific peptide evidence in
this review. They are left UNDECIDED, not removed.

### Benzodiazepine binding

PMID:3020548 reports that recombinant human DBI recapitulates the ligand
displacement behavior of natural DBI at the
beta-carboline/benzodiazepine-recognition site of the GABA(A) receptor. The
GO:0030156 TAS row is retained as a non-core molecular function. A 2025 native
human alpha1-containing GABA(A) receptor cryo-EM/MS study did not detect DBI by
mass spectrometry in the receptor preparations and argued that small-molecule
endozepines are unlikely to bind the observed densities at meaningful
physiological concentrations.

On 2026-12-08, deep research was retried for DBI, ACBD4 and ACBD7 with
`just deep-research human <GENE> --provider perplexity`, but this environment
still reported only the `claude_code` provider as available. The exosome rows
therefore remain limited to what can be verified in the cached proteomics
records, and the review no longer states that DBI has no known extracellular or
exosome biology.
