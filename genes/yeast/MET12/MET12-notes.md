# MET12 notes (YPL023C, P46151)

- MTHFR isozyme 1 [source: PMID:10600168 "verified that both MET12 and MET13 encode functional MTHFR isozymes"], but no physiological role found [source: PMID:10600168 "A phenotype for the single disruption of MET12 was not observed, however, single disruption of MET13 resulted in methionine auxotrophy"] [source: PMID:10600168 "The methionine requirement of the met12 met13 double disruptant was complemented by plasmid-borne MET13, but not MET12 even when a multicopy plasmid was used"].
- Cofactor preference (NADH vs NADPH) not reported; Rhea-mapped NADH and NADPH terms left UNDECIDED.

## Curation observations
- L-methionine biosynthesis (IBA) kept non-core: paralog specialisation, Met13 is the physiological MTHFR.
- chorismate metabolic process (ALL-CHORISMATE-PWY-1) REMOVE; folic acid metabolic process -> tetrahydrofolate interconversion.

## 2026-12-15 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `MET12-phylo.yaml` (`PANTHER:PTHR45754`, 175 leaves across 117 species; `MET12` / `UniProtKB:P46151` at leaf `PTN000472708` in `PTHR45754:SF1`, 13 steps below the LUCA family root `PTN000472667` across the fungal pre-Dikarya duplication `PTN001843985` separating `SF1` from `SF3`, path length 2.754).
- Added structured `propagation_review` and verbatim `MET12-phylo.yaml` quotes (cross-referencing `interpro/panther/PTHR45754/PTHR45754-review.yaml`) on all 5 GOA `IBA` rows:
  - `GO:0004489` (`methylenetetrahydrofolate reductase [NAD(P)H] activity`, `PTN000472667`, 9 seeds including self `SGD:S000005944`, fungal `SF1` 1:1 orthologs `UniProtKB:Q5AU15` at 48% identity and `PomBase:SPAC343.10` at 47% identity, fungal `SF3` paralog `SGD:S000003093` `MET13` at 41% identity, mammalian `P42898`/`Q9WU20`, and bacterial `P0AEZ1`): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0005829` (`cytosol`, `PTN000472667`, single seed `MGI:MGI:106639` at `PTN000472683`, 19 steps below LUCA root, Opisthokonts MRCA `PTN000472801` at 37% identity): `ACCEPT` (`NO_FAILURE_CORE`; soluble cytosolic localization is assessed `SOUND` across prokaryotic and eukaryotic MTHFRs in `PTHR45754-review.yaml`, with every reviewed recipient retaining this IBA).
  - `GO:0035999` (`folate cycle`, `PTN000472667`, 5 opisthokont seeds including self `SGD:S000005944` and 1:1 ortholog `PomBase:SPAC343.10`): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0071265` (`L-methionine biosynthetic process`, `PTN000472667`, 5 opisthokont seeds including paralog `SGD:S000003093` `MET13` and 1:1 ortholog `UniProtKB:Q5AU15`): `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`; `Met13` fulfills the primary methionine biosynthetic requirement in *S. cerevisiae*, `PMID:10600168`).
  - `GO:0071949` (`FAD binding`, `PTN000472667`, single seed `UniProtKB:P0AEZ1` *E. coli* MetF at `PTN001464845`, 5 steps below LUCA root, 33% identity over 273 catalytic-domain columns): `ACCEPT` (`NO_FAILURE_CORE`).
