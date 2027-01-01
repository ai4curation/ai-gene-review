# Notes for mouse Slc24a2

## 2026-12-20 first review

### Why this gene

Slc24a2 (NCKX2, Q8BUN9, MGI:1923626) is the only experimental seed of the PAINT IBD of
GO:0005262 calcium channel activity at PTN000090975, the PTHR10846 family root (per the family review). The seed is MGI's
row `enables GO:0005262, IDA, PMID:16407245` (assigned 2009-02-25). The zebrafish slc24a5
review removed the inherited row; this review judges the seed row itself, and the family it
reaches.

### Source files

- `Slc24a2-goa.tsv`: 44 rows from QuickGO via the repo's `fetch_goa_data`.
- `Slc24a2-uniprot.txt`: EBI Proteins API flat file. Its sequence-version DT line may carry
  the fetch date (an artifact of that route), so it is not quoted.
- The stub from `seed-goa` holds 42 rows; the two SynGO terms each have two GOA rows (two ECO
  codes) that the stub merges.

Re-run `just fetch-gene mouse Slc24a2 --force` on a networked machine before merging.

### What the evidence says

- NCKX2 is a coupled exchanger, not a channel. Rat NCKX2
  [source: PMID:11342562 "Our data support a stoichiometry for rat brain NCKX2 of 4 Na(+):(1 Ca(2+) + 1 K(+))."];
  rat NCKX2 cloning
  [source: PMID:9461611 "demonstrated that NCKX2 is a potassium-dependent sodium/calcium exchanger."];
  human and chicken cone NCKX2
  [source: PMID:10662833 "observed strong potassium-dependent Na-Ca exchange activity after heterologous expression of human and chicken cone NCKX cDNAs in cultured insect cells"].
- The knockout paper (abstract only; full text not reachable)
  [source: PMID:16407245 "Analysis of these animals revealed a significant reduction in Ca2+ flux in cortical neurons"].
  That is a knockout-versus-wild-type result, so it is IMP evidence, and it is transport evidence, not
  channel evidence. The same abstract reports
  [source: PMID:16407245 "an increase in long term depression"].
- Cones
  [source: PMID:27580676 "We conclude that NCKX2 is required for the maintenance of efficient Ca(2+) extrusion from mouse cones."]
  and
  [source: PMID:27580676 "surprisingly, Nckx2(-/-) cones adapted normally in steady background light"].
  Full text read.
- NCKX4 paper, full text read
  [source: PMID:28650316 "NCKX4 acts early to limit response amplitude, while NCKX2 acts late to further accelerate response recovery."].
  The bright-light finding belongs to NCKX4
  [source: PMID:28650316 "removing NCKX4 shifted the operating range of cones to dimmer background lights"];
  the Slc24a2 data are double knockouts.
- Hippocampus, abstract only
  [source: PMID:26410028 "Our data demonstrate that the majority of NCKX2 is co-localized with the dendritic marker, microtubule associated protein 2."].
- Heterologous NCKX assays run the exchanger in reverse
  [source: PMID:26631410 "We measured changes to Ca(2+) influx via the reverse exchange mode"],
  which is why the human-derived calcium ion import rows (GO:0070509, GO:0098703) record an assay
  direction, not the physiological one.

### QuickGO queries (2026-12-20)

- By reference PMID:16407245: MGI made 8 rows on Slc24a2, plus membrane IDA rows on P70414
  and O55143 from the same paper.
- GO:0005262 with WITH/FROM PTN000090975: 2396 rows. 197 are the IBA itself (ECO:0000318,
  GO_REF:0000033), on PANTHER reference-proteome members, eukaryotic NCKX proteins and the
  prokaryotic members E. coli YrbG (P45394), MJ0091 (Q57556), MaX1 (Q8TPA6) and two more
  Methanosarcina proteins. The other 2199 are TreeGrafter IEA rows (GO_REF:0000118), PANTHER's
  propagation of the same node association to other UniProtKB entries. The same 197 IBA rows
  carry GO:0008273 from the node, so the antiporter IBD also reaches the K+-independent archaeal
  exchangers.
- GO:0005886 with WITH/FROM PTN000090975: 176 IBA rows. The 21 members that carry the other
  root IBAs but not this one are the 20 NCKX5 proteins under PTN002586309 and one lancelet
  protein, which points to a PAINT loss on the NCKX5 branch (not read; no PAINT slice).
- GO:0060291 and GO:0060292 with WITH/FROM PTN000851795: 54 rows each, 46 IBA rows and 8
  TreeGrafter IEA rows. The node covers
  NCKX1 (SLC24A1: human O60721, mouse, rat, zebrafish) as well as NCKX2, and some invertebrate
  deuterostomes. Human SLC24A1 carries `involved_in GO:0060291` IBA from the mouse Slc24a2
  seed.
- Rat O54701 carries RGD ISO copies of the mouse calcium channel, LTP, LTD and high-light rows.
  Human Q9UI40 carries ARUK-UCL and UniProt ISS copies of the high-light and phototransduction
  rows.
- Comparator check for the NEW GO:1990034 row: the term is on mouse and human SLC8A1 (IBA),
  human ATP2B1 (IDA) and mouse Slc24a4 (IDA, PMID:33199372), and not on Slc24a2.
- Mouse Slc24a4 has `GO:0071486` IMP from PMID:28650316 (ARUK-UCL, 2021-04-22). The Slc24a2
  row from the same paper (2025-01-19) looks like a copy of it.

### Calls

- GO:0005262 IDA (MGI) and IBA (PTN000090975): REMOVE. Source defects: MGI WRONG_TERM
  (CHECK: GO:0008273 by IMP if the full text shows K+-dependent exchange lost, else delete)
  and WRONG_EVIDENCE_CODE (IDA to IMP); GO_CENTRAL WRONG_TERM (delete the IBD at
  PTN000090975, CONFIRMED). The TreeGrafter copies of that IBD are not on this gene, so no
  PANTHER defect is filed; the GO_CENTRAL explanation names them.
- GO:0008273 IBA: ACCEPT for mouse, but the node over-reaches into the K+-independent
  archaeal members; the PTHR10846 review proposes MOVE_IBD to PTN000851899.
- GO:0006816 IDA: MODIFY to GO:0070588, with an MGI WRONG_EVIDENCE_CODE defect.
- GO:0060292 LTD: the IMP is MODIFY to GO:1900453 (adds the sign). MGI's
  acts_upstream_of_or_within is sign-neutral and not wrong, so its defect is a SUSPECTED
  WRONG_QUALIFIER query (toward acts_upstream_of_or_within_negative_effect). The IBA is
  REMOVE, with the blame on PAINT's involved_in (GO_CENTRAL defect; node also spans NCKX1).
- GO:0060291 LTP: the IMP is KEEP_AS_NON_CORE. The involved_in IBA is MARK_AS_OVER_ANNOTATED,
  on the same participation test as the LTD IBA: the knockout shows an effect, not that NCKX2
  takes part. This leaves an `inconsistent_review_actions` warning, since the validator does
  not compare qualifiers. GO_CENTRAL OVER_PROPAGATION query on the node depth.
- GO:0071486 (ARUK-UCL): MARK_AS_OVER_ANNOTATED, with an ARUK_UCL CHECK (delete, or replace
  with GO:0036367 light adaption keyed to PMID:27580676, which shows delayed onset of
  background adaptation). GO:0007602 KEEP_AS_NON_CORE and GO:0036368 from PMID:28650316
  ACCEPT, each with a SUSPECTED IGI evidence-code query (both rest on Nckx2/Nckx4 double
  knockouts; the single-knockout traces are re-plotted from PMID:27580676).
- Import rows (GO:0070509, GO:0098703) MARK_AS_OVER_ANNOTATED; GO:0065003 (rat co-IP)
  MARK_AS_OVER_ANNOTATED.
- NEW: GO:1990034 calcium ion export across plasma membrane (IC, PMID:27580676: the cone
  papers infer extrusion from the light response and do not measure it), GO:0032590 dendrite
  membrane (IDA, PMID:26410028).

### Not done here

- Done 2026-12-29: the PAINT-loss check on the Slc24a2 path (see the 2026-12-29 entry). No loss lies on it.
- `--terms` validation could not run in the first session. It has since been run (2026-12-29) and passes.
- Full text of PMID:16407245 could not be read, so the IDA-to-IMP call and the direction of
  the measured flux rest on the abstract.
- No deep-research provider file exists; this notes file is not one.
- The zebrafish slc24a5 review (open PR) carries the same GO_CENTRAL DELETE_ROW defect, at
  PROBABLE, and an MGI CHECK/SUSPECTED defect on the GO:0005262 seed. This review's MGI calls
  rest on more evidence (the rat stoichiometry and expression papers, PMID:11342562,
  PMID:9461611, PMID:10662833), and its GO_CENTRAL call is CONFIRMED because it follows from
  the term definition and not from the tree or the seed's full text. The two can be reconciled
  when both are merged; the slc24a5 review is not edited here.

## 2026-12-29 revision

Supersedes the calls above where they differ. The entries above are kept as the record of the first pass.

### Plasticity and behaviour rows judged on the biology

- The first pass gave the LTP IMP and IBA rows different actions and defended the difference from the GOA
  relation column. The annotation-reviewer skill says that column plays no part in a review. The two rows
  make one claim from one experiment, so they now get one action, MARK_AS_OVER_ANNOTATED.
- Reason: the knockout shows that LTP depends on NCKX2, not that NCKX2 carries out a step of LTP
  [source: PMID:26410028 "However, the molecular mechanisms underlying these changes have not been established."].
- Learning and memory (GO:0007612, GO:0007613) move from KEEP_AS_NON_CORE to MARK_AS_OVER_ANNOTATED on the
  same test. They are further from what the exchanger does than LTP is.
- An alternative for LTP would be MODIFY to GO:1900273 positive regulation of long-term synaptic
  potentiation, which would mirror the LTD row. It was not taken: the LTD row is modified because its sign
  is wrong, and the LTP row has no such error.
- LTD: IBA REMOVE and IMP MODIFY to GO:1900453 stand, on the sign of the phenotype alone. The
  WRONG_QUALIFIER query to MGI is withdrawn; it said itself that nothing in the row was false.

### Cone evidence that points the other way

- The first knockout paper reports
  [source: PMID:16407245 "Surprisingly, there was no obvious loss of photoreceptor function in cones"].
  The first pass did not mention it. It is now quoted on the photoresponse recovery row.
- PMID:27580676 explains it: the earlier study read the b-wave, which comes from bipolar cells. Recording
  from the cones directly, in the same knockout line, showed slower recovery. The verdict does not change.

### Source defects and tree

- The two MGI IDA-to-IMP defects are now CHECK, not REPOINT, since the full text was not read.
- The LTP and LTD defects against GO_CENTRAL now rest on the evidence and on the reach to NCKX1.
- `just phylo mouse Slc24a2` was re-run with the PAINT slice present (PANTHER 19.0). No PAINT loss lies on
  the Slc24a2 path, and no quoted summary changed.
- The leaf list of the 19.0 tree shows that SF8 is not a purely prokaryotic subfamily: 15 bacterial, 10
  archaeal and 11 eukaryotic leaves. PTN002586362 holds exactly the 24 SF41 (NCKX2) leaves.
- The slc24a5 review (#8362) and a PTHR10846 family review (#7531) are now on main. The family review here
  is main's, with this branch's findings added.

## 2026-12-31 revision

Supersedes the LTP calls above.

- CLAUDE.md gained a participation test on 2026-12-30. It keeps MARK_AS_OVER_ANNOTATED for a precursor the
  process uses up, a distant consequence of losing the gene, or a screen hit. A gene that only regulates the
  process is MODIFY to the "regulation of" term.
- The knockout's loss of LTP is a direct defect in LTP, not a distant consequence. The 2015 follow-up
  suggests that NCKX2's role in plasticity may act through local dendritic Ca2+
  [source: PMID:26410028 "may be mediated by its kinetic effect on the local Ca(2+) concentration"].
  On that reading NCKX2 regulates LTP.
- Both GO:0060291 rows (IBA and IMP) are now MODIFY to GO:1900273 positive regulation of long-term synaptic
  potentiation, non-core, with the step stated as unknown. This matches the LTD rows' GO:1900453. The
  2026-12-29 argument against this (only LTD had a sign error) no longer holds under the new test.
- The GO_CENTRAL request on PTN000851795 stays a deletion, and now names GO:1900273 at PTN002586362 as the
  annotation the evidence supports. The family review's LTP node row is WRONG_NODE/REMOVE_IBD, as for LTD.
- Learning and memory (GO:0007612, GO:0007613) stay MARK_AS_OVER_ANNOTATED: whole-organism behaviour, with no
  traced path from lost Ca2+ extrusion, is the distant-consequence case.
- Status stays DRAFT: schema and quote checks are clean, but the ontology check (`--terms`) could not run here.

## 2027-01-01 quote form

- Issue #11401 made the older bracket quote forms an error in every markdown page we write, gene
  notes included. The 13 `[PMID:12345 "words"]` quotations above are now
  `[source: PMID:12345 "exact words"]` markers, each on one line (the marker cannot span a line
  break), with the quoted words unchanged. The bare quotation of the PMID:16407245 abstract now
  names that paper, and the phrase describing the calcium ion import rows, which was not quoted
  from anything, lost its quotation marks.
- `just validate-quotes` verifies all 14 markers against `publications/`: 0 malformed, 0 not found.
- `origin/main` was merged into the branch so the new check runs here. With the GO download
  reachable this time, `just validate mouse Slc24a2` passes with `--terms`, which closes the
  caveat recorded on 2026-12-31. No curation call changed.
