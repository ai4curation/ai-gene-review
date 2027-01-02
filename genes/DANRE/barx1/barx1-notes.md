# Notes for DANRE barx1 (Q503F2, BARX1_DANRE)

## 2026-12-13 first review

Part of the "zebrafish pharyngeal jaw joint formation" module batch. Every annotation was judged
on its own evidence.

### How the source files were made

- `barx1-uniprot.txt`: UniProt flat file for Q503F2 from the EBI Proteins API
  (`https://www.ebi.ac.uk/proteins/api/proteins/Q503F2`, flat-file format), entry version 124
  (04-NOV-2026), because rest.uniprot.org is blocked here.
- `barx1-goa.tsv`: written by the repo's own `fetch_goa_data` against QuickGO (15 rows).
- Stub seeded with every GOA row; PMIDs in the UniProt and GOA files were pre-cached.
- Not run here (hosts blocked): `just phylo` (PANTHER tree) and the `--terms` ontology check.
  Every GO id I authored was checked live against QuickGO
  (`/QuickGO/services/ontology/go/terms/...`): GO:0000981, GO:0000977, GO:0005634, GO:0006357,
  GO:0051216, GO:0060037, GO:0002053, GO:0072498, GO:1902763, GO:0003677, GO:0006355 all resolve
  to the expected labels and none is obsolete.

### The protein

248 aa, a single homeodomain (FT DNA_BIND 135..194, PROSITE-ProRule PRU00108) followed by a
disordered C-terminal region (MobiDB-lite 197..248). UniProt: "Belongs to the BAR homeobox
family." PANTHER PTHR24333:SF11. PE 2 (transcript level). The UniProt FUNCTION line is by
similarity only (ECO:0000250); the nuclear location is a curator inference (ECO:0000305). No
zebrafish protein-level data (no DNA-binding, localisation or reporter assay) were found.

Orthologs: human BARX1 (Q9HBU1) and mouse Barx1 (Q9ER42, MGI:103124) carry no experimental MF
rows in QuickGO either (only IBA/IEA/ISA/NAS); human BARX2 (Q9UMQ3), a seed of the IBA node
PTN001551673, has IMP rows for Pol II regulatory-region DNA binding and activator activity
(PMID:14744868, NTNU_SB) and IDA DNA binding (PMID:10854790). Mouse Barx1 has developmental IMP
rows (stomach / mesenchyme-epithelium signalling, PMID:15809042, PMID:17855428, PMID:19208343).
So the DNA-binding TF claims for zebrafish barx1 rest on family membership and the PAINT node,
which is the normal and sound situation for a homeodomain protein.

### Literature (zebrafish)

Europe PMC searches: `barx1 AND zebrafish` (187 hits, screened), `TITLE:barx1 AND (zebrafish
OR danio)` (4 hits), `barx1 AND joint AND zebrafish`, `barx1 AND zebrafish AND (edn1 OR
endothelin)`. Primary zebrafish barx1 loss-/gain-of-function papers found: Sperber & Dawid 2008
and Nichols et al. 2013; Barske et al. 2016 analyses barx1 mutants in a jag1b background.
Full text could not be obtained for PMID:18590717 (PMC2669285; Europe PMC fullTextXML HTTP 500,
NCBI says the publisher does not allow XML download) or PMID:23698351 (PMC3678344; not open
access). Both caches are abstract-only; quotes below come from the abstracts.

- Sperber & Dawid 2008 (morpholinos) [source: PMID:18590717 "We show that Barx1 is necessary for proliferation of the arch osteochondrogenic progenitors"]; [source: PMID:18590717 "morphants exhibit diminished and dysmorphic arch cartilage elements due to reductions in chondrocyte differentiation and condensation"]; loss of barx1 is said to have positively influenced joint markers (abstract wording; the extent is
  not given) [source: PMID:18590717 "loss of barx1 positively influenced gdf5 and chordin, markers of jaw joint patterning"]. Expression:
  [source: PMID:18590717 "Barx1 is expressed in the rhombencephalic neural crest, the pharyngeal arches, the pectoral fin buds and the gut"]. Upstream: [source: PMID:18590717 "FGF signaling is required for maintaining barx1 expression"].
- Nichols et al. 2013 (barx1 mutants and overexpression) [source: PMID:23698351 "functional loss, or gain, of the homeobox-containing gene barx1 produces gain, or loss, of joints, respectively"];
  [source: PMID:23698351 "Ectopic joints in barx1 mutant animals are present in every pharyngeal segment"]; [source: PMID:23698351 "We find that ectopic joints develop at the expense of cartilage."];
  barx1 acts on a precursor fate choice and regulates hand2 [source: PMID:23698351 "barx1 functions in this choice, in part, by regulating the transcription factor hand2"], and hand2 feeds back
  negatively [source: PMID:23698351 "hand2 feeds back to negatively regulate barx1 expression"].
- Barske et al. 2016 (full text cached): mutant corroboration of the cartilage phenotype
  [source: PMID:27058748 "In barx1 mutants, the dorsal cartilages are largely unaffected, with there instead being conspicuous reductions of the ventral M and Ch cartilages (Fig 4C) [32]."];
  barx1 is downstream of Jag1b-Notch (repressed) and Edn1 (activated) [source: PMID:27058748 "Conversely, jag1b expression is unaltered in barx1 mutants (S1 Fig), indicating that Jagged-Notch signaling functions largely upstream of barx1 and not vice versa."]; partial genetic
  suppression of jag1b defects by barx1 loss [source: PMID:27058748 "In jag1b; barx1 mutants, we observed an incompletely penetrant rescue of posterior Pq"]. Note the authors' speculation about
  proliferation runs the other way from Sperber's morphant result [source: PMID:27058748 "which could be due to persistent barx1 expression restricting the proliferation of chondrogenic cells."].
- Choe et al. 2026 (abstract only): barx1 marks a single prechondrogenic condensation in the
  posterior arches [source: PMID:41765215 "a single barx1-expressing prechondrogenic condensation occurs in the posterior arches"]. Expression only.
- Xu et al. 2018 (Fox paper, full text): barx1 initiation does not need foxc1/foxf [source: PMID:29777011 "In foxc1a ; foxc1b and foxf1 ; foxf2a ; foxf2b mutants, the initiation of barx1 and sox9a expression in the developing arches was largely unaffected"]. Context only.
- Gata4 paper (2018, full text): barx1 mRNA partly rescues gata4 morphant jaw defects
  [source: PMID:29523871 "Notably, administration of barx1 mRNA could partially rescue the defects caused by gata4 deficiency"]. Gain-of-function rescue; context only, not used for a row.
- Also cached but only mention barx1 as a marker in passing: PMID:29358039, PMID:22031543,
  PMID:28705894. Not cited in the review.

### Judgements

- Morpholino-only rows: cartilage development and pharyngeal system development are
  corroborated by the barx1 mutant (Nichols 2013 abstract; Barske 2016 full text), so ACCEPT.
  Positive regulation of mesenchymal cell proliferation rests on the morphant data alone in what
  I could read; mutant data on proliferation (if any) are in the Nichols full text, which I could
  not read, and Barske 2016 speculates in the opposite direction. Kept as non-core with that
  caveat rather than removed (curator deference).
- The three rows per term differ only in the morpholino set (MO1, MO2, both); same action each.
- IBA rows: PANTHER tree could not be read here. Node PTN001551673 is seeded by Bar-class genes
  including human BARX2 with its own experimental Pol II DNA binding; zebrafish barx1 is a
  Bar-class homeodomain protein, so I accept the IBA MF/BP/CC rows.
- IEA `DNA binding` and `regulation of DNA-templated transcription`: true, but imprecise once
  the Pol II-specific terms are accepted; TOO_GENERAL.

### Curation gap and NEW row

QuickGO by reference returns no annotation for any gene citing PMID:23698351 (Nichols 2013),
the paper that defines barx1 as a joint repressor; nor any barx1 row citing PMID:27058748. The
query shape works (PMID:18590717 returns the barx1 rows; a term-id query for joint terms in taxon
7955 returns 25 rows). Joint-promoting genes (the opposite role; see second review fixes) carry joint terms from ZFIN by
mutant data:
irx7 and irx5a (GO:0072498 embryonic skeletal joint development, IMP/IGI PMID:26555055), evx1
(GO:0072498, PMID:28811310), nkx3-2 (GO:0060272 embryonic skeletal joint morphogenesis,
PMID:34411150). GO:1902763 negative regulation of embryonic skeletal joint development has no
annotations anywhere, so it is not an established convention; I still propose it because barx1
has bidirectional data (loss gives ectopic joints, gain removes joints), which is what the
negative-regulation term says, with qualifier acts_upstream_of_or_within as ZFIN uses for
mutant phenotypes. barx1 is a transcription factor acting in the arch skeletal precursors that
make the cartilage-versus-joint choice, so it does regulatory work in the process rather than
being only necessary for it; the direct molecular mechanism (which joint genes it represses,
directly or via hand2) is unknown.

### Could not verify

- Full texts of PMID:18590717 and PMID:23698351 (methods, mutant alleles, proliferation assays,
  whether hand2 is a direct target).
- The PANTHER tree behind the IBA rows.
- Any direct DNA-binding or localisation data for zebrafish Barx1.

## Second review fixes (2026-12-13)

- NEW GO:1902763 negative regulation of embryonic skeletal joint development: the reason no longer calls
  irx7, irx5a, evx1 and nkx3-2 same-role comparators; they promote joints (the opposite role) and only
  show that ZFIN applies joint terms to mutant data. Verified in QuickGO (term id, exact usage,
  2026-12-13) that GO:1902763 has zero annotations for any gene. Named hand2 as the nearest same-role
  case: joint markers expand in hand2 mutants, but hand2 carries no joint term (its QuickGO rows from
  PMID:20573696 are all GO:0048703), because its mutant phenotype is a ventral-to-intermediate identity
  transformation; barx1 instead has bidirectional, within-segment joint gain/loss data.
- Softened "raised gdf5 and chordin" in the row summary, the PMID:18590717 finding and these notes to the
  abstract's own wording ("positively influenced").

### PR review fixes (2026-12-13)

- Pharyngeal system development (GO:0060037) rows moved from ACCEPT to KEEP_AS_NON_CORE, and the reason now says why GO:0048703 is not a refinement of them and why barx1 gets no GO:0048703 row.
