# HTR5A (5-HT5A serotonin receptor) — review notes

Reviewed 2026-12-23. Status DRAFT. 34 existing annotations, all reviewed.

## Sources used

- `HTR5A-uniprot.txt` (UniProtKB P47898). The FUNCTION and SUBCELLULAR LOCATION
  statements are curated with literature evidence (PubMed:9865521, 35610220,
  35835867); family membership from PROSITE-ProRule and the InterPro/PANTHER
  cross-references (IPR001397 5HT5A_rcpt, IPR002231 5HT_rcpt, PTHR24248:SF202).
- Cached publications: PMID:9865521 (abstract only — Gi/o coupling and cAMP
  inhibition in HEK 293), PMID:7988681 (abstract only — cloning, pharmacology,
  brain-restricted expression), PMID:35610220 (full text — cryo-EM of the
  5-CT-bound 5-HT5A–Gi complex), PMID:35835867 (full text — inactive and active
  state structures, TRUPATH G protein survey), PMID:39083597 (full text —
  GPCR–RAMP interactome screen).
- QuickGO REST (annotation search by gene product and term) to trace the
  Ensembl Compara (GO_REF:0000107) rows back to their rat sources.
- QuickGO ontology service to check that GO:0007198 is **not** a descendant of
  GO:0007187 (its path runs through GO:0007188 and GO:0007193), which decided
  the action on the two GO:0007187 rows.

## PubMed / database searches

- QuickGO: `geneProductId=P35364` (rat Htr5a) per transferred term. The rat
  rows behind the Compara transfers are RGD annotations from papers that are
  not in this repository's publication cache: hippocampus development and
  response to estradiol are IEP (expression pattern) rows, perikaryon is a rat
  immunohistochemistry IDA, postsynaptic specialization membrane is SynGO.
- No provider deep research was run (none requested, and the project's deep
  research recipes were not used here); there is no `-deep-research-*.md` file
  for this gene.

## Decisions worth recording

- **Core function**: Gi/o-coupled serotonin receptor activity (GO:0001586) at
  the plasma membrane, acting through the adenylate cyclase-inhibiting
  serotonin receptor signaling pathway (GO:0007198). All three lines (cAMP
  inhibition, pertussis-toxin sensitivity, the Gi complex structure) agree.
- **GO:0007187** (coupled to cyclic nucleotide second messenger) was *not*
  marked TOO_GENERAL: GO does not place GO:0007198 under it, so it is not
  entailed by the specific rows. Accepted instead.
- **GO:0016020 membrane** is TOO_GENERAL beside the accepted plasma membrane
  rows.
- **GO:0005515** (RAMP3, UniProtKB:O60896, from the PMID:39083597 bead-array
  screen) removed under the protein-binding policy; the interaction itself is
  not disputed and UniProt records it.
- **Two expression-pattern transfers marked over-annotated**: hippocampus
  development (GO:0021766) and response to estradiol (GO:0032355). Both rest on
  rat IEP rows, i.e. transcript levels moving, which shows expression and not
  participation. Estradiol is not a ligand of this receptor. CLAUDE.md has no
  dedicated drug/chemical-response policy; the judgement follows the
  participation test in "Do not add what curators deliberately declined to add"
  and the "inducible bystander" pattern catalogued in `projects/IEP.md`.
- **Rodent location transfers kept as non-core**: dendrite, perikaryon,
  postsynaptic specialization membrane. They are plausible receptor pools in a
  brain-expressed receptor, but no human assay resolves them and the signalling
  work used transfected non-neuronal cells.

## Limits

- PMID:9865521 and PMID:7988681, the two primary pharmacology papers, are
  abstract-only in the cache; the quotes used are from the abstracts.
- reactome.org is not reachable from this environment. Three of the four cited
  Reactome events (R-HSA-380073, R-HSA-749454, R-HSA-749456) have titles in the
  repository's committed Reactome cache and were filled from it;
  R-HSA-390929 is in neither the cache nor reachable, so its title still reads
  "TODO: Fetch title".
- The PANTHER tree was not fetched (`just phylo` needs the PANTHER release, and
  PANTHER data is unreachable here), so the IBA rows were judged from the node
  ids and seed lists in the GOA rows plus the gene's own evidence. No IBA row is
  overruled in this review, so no tree citation was required.
- No sub-compartment NEW row was proposed: a postsynaptic or dendritic membrane
  claim would need human evidence this review does not have.
