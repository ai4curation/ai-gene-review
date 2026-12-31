# vatD (Enterococcus faecium, P50870) - curation notes

## Deep research status

Deep research could not be generated for this gene (2026-12-14): the falcon
provider returned 403 (authentication), perplexity was out of quota, and the
claude-code provider exited with status 1. No `-deep-research-<provider>.md`
file exists. The literature search below was done by hand. No model organism
database description exists for Enterococcus, and no FEBA fitness data set
exists for this organism.

## Literature search record

- PubMed query `(VatD OR "Vat(D)" OR satA) streptogramin acetyltransferase`
  (2026-12-14): 20 hits. Read the abstracts of all hits that concern the
  enzyme rather than surveillance prevalence. Cached and used: PMID:8257133
  (original satA paper), PMID:11841212 and PMID:12771141 (Vat(D) crystal
  structures, both cited by UniProt), PMID:10543753 (gene cloning into
  susceptible hosts), PMID:25223995 (VatA structure, with a direct VatD
  oligomer comparison), PMID:40945513 (2025 fragment screen against VatD; the
  source of the 7HZ*/7I* PDB entries). Surveillance papers (PMID:10868806,
  PMID:17532190, PMID:9812375, PMID:40693774) only detect the gene and were
  not used.
- UniProt P50870 (entry version 96): FUNCTION, SUBUNIT, SIMILARITY, ACT_SITE
  82 and MUTAGEN H82A.
- Rhea text search (rhea-db.org REST, 2026-12-14) for `virginiamycin`,
  `dalfopristin`, `streptogramin` and `pristinamycin`: no reactions.
- Local GO build (oaklib go.db): no GO term whose label mentions streptogramin
  or virginiamycin.

## What Vat(D) does

Vat(D) (SatA) is a plasmid-borne acetyl-CoA-dependent O-acetyltransferase that
inactivates streptogramin A antibiotics.

[source: PMID:8257133 "Acetylation experiments indicated that acetyl coenzyme A was necessary for SatA activity and that a single acetylated derivative of pristinamycin IIA was produced."]
[source: PMID:8257133 "Other members of the streptogramin A group such as virginiamycin M and RP54476 were also substrates for the enzyme."]
[source: PMID:12771141 "Inactivation of dalfopristin involves acetyl transfer from acetyl-coenzyme A to the sole (O-18) hydroxy group of the antibiotic that lies close to the side chain of the strictly conserved residue, His-82."]
[source: PMID:12771141 "Replacement of residue 82 by alanine is accompanied by a fall in specific activity of >105-fold"]

The O-18 hydroxyl is the group that hydrogen-bonds to 23S rRNA in the
peptidyl transferase centre, so acetylation lowers ribosome affinity.
[source: PMID:40945513 "acetylation results in the disruption of this hydrogen bond, which significantly decreases the affinity of group A streptogramins for PTC"]

Resistance: the gene confers streptogramin A resistance when cloned, and with
vgb is needed for full quinupristin-dalfopristin (Synercid) resistance.
[source: PMID:8257133 "The strain harbored a plasmid containing a gene, satA, responsible for this resistance; this gene was cloned and sequenced."]
[source: PMID:10543753 "The presence of both the satA and vgb genes (regardless of the presence of an ermB gene) was necessary to confer full quinupristin-dalfopristin resistance to the host."]

Structure: left-handed beta-helix (hexapeptide repeat) fold related to the
xenobiotic acetyltransferases; a homotrimer with three active sites at the
subunit interfaces.
[source: PMID:25223995 "The VatD enzyme forms a triangular-shaped homotrimer, with three catalytic centers to accommodate the acetyl-coenzyme A (CoA) and virginiamycin M1-dalfopristin cosubstrates, located at each of the interchain interfaces."]

## Discrepancy: UniProt SUBUNIT says homohexamer

UniProt states `SUBUNIT: Homohexamer.` with no evidence tag. Size-exclusion
chromatography in PMID:25223995 found VatA hexameric but VatD trimeric only:
[source: PMID:25223995 "In contrast, VatD formed only trimeric species."]
The six-chain asymmetric units of several Vat(D) crystal forms (1KHR, 1MR7,
...) contain two trimers; 1KK6 and 1MRL have three chains. Recorded as a
PROBABLE `WRONG_STATEMENT` source defect against the UniProt SUBUNIT comment
(query, CHECK), on the UniProt reference's `reference_review`.

## Annotation review summary

GOA has a single row: GO:0016740 transferase activity, IEA from the InterPro
hexapeptide transferase signature (IPR018357). True but uninformative once
O-acetyltransferase activity is asserted: TOO_GENERAL.

NEW rows:
- GO:0016413 O-acetyltransferase activity (IDA, PMID:12771141): the deepest
  existing GO term that fits; the reaction is O-acetylation of a secondary
  alcohol of the antibiotic with acetyl-CoA. GO:0004026 alcohol
  O-acetyltransferase activity (EC 2.3.1.84) was considered and not used: that
  EC entry describes the yeast short-chain alcohol acetyltransferase, and
  using it for an antibiotic-inactivating enzyme would be a stretch.
- GO:0046677 response to antibiotic (IMP, PMID:8257133, PMID:10543753): the
  enzyme itself performs the inactivation step of the resistance response, and
  the same term is the process used by the other AMR inactivation enzymes in
  this repository (tetX, mphB, fosB).

No cellular component row is proposed: there is no localisation experiment;
the enzyme is soluble with no signal peptide or transmembrane segment.

## Rhea / EC / GO gap (Antimicrobial Resistance project)

- UniProt P50870 carries `EC=2.3.1.-` and no CATALYTIC ACTIVITY line with a
  Rhea id. This is not a UniProt omission in itself: there is no full EC number
  for streptogramin A acetylation and no Rhea reaction to cite (Rhea searched
  2026-12-14, no virginiamycin/dalfopristin/streptogramin/pristinamycin
  reaction).
- Consequently neither ec2go nor rhea2go can carry CARD ARO:3002843 (vatD,
  family ARO:3000453 streptogramin vat acetyltransferase) to a specific GO
  term. The only GOA MF row is the InterPro-derived GO:0016740.
- GO lacks the specific MF term. The deepest existing term is GO:0016413
  O-acetyltransferase activity. The project's draft request
  `projects/ANTIMICROBIAL_RESISTANCE/go_term_requests/streptogramin-a-acetyltransferase.md`
  proposes "streptogramin A O-acetyltransferase activity" (is_a GO:0016413),
  modelled on GO:0008811 chloramphenicol O-acetyltransferase activity.
- What would close the chain: (1) a Rhea reaction, e.g. virginiamycin M1 +
  acetyl-CoA = virginiamycin M1 O-18-acetate + CoA (or a generic streptogramin
  A version), (2) a UniProt CATALYTIC ACTIVITY line citing it, (3) ideally an
  EC number in 2.3.1, and (4) the GO term with an xref to that Rhea id, so that
  rhea2go maps it. Until the GO term exists, a Rhea reaction alone would map
  nowhere more specific than GO:0016413 (only if Rhea/GO add a parent-level
  xref, which rhea2go does not do).
