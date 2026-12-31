# wdb (widerborst, Drosophila melanogaster) curation notes

Accession: A0A6F7R657 (TrEMBL, FBgn0027492). `just fetch-gene DROME wdb` resolved to Q9VB23 (21 GOA rows);
the expected accession A0A6F7R657 also has GOA rows (12) and was used, as instructed.

Deep research: `wdb-deep-research-falcon.md` (falcon; completed after a wrapper timeout message). It describes Wdb as a non-catalytic B56 targeting subunit; Wdb limits cytoplasmic phospho-Akt1 (Ser505) in ovaries and co-immunoprecipitates with Akt1; in spermatocytes Wdb colocalizes with MEI-S332 at centromeres; it also regulates PERIOD abundance and circadian period. Consistent with the decisions below.

## Literature journal

- PP2A-B56 (Wdb/Wrd) in oocyte meiosis: cohesion, end-on attachments, metaphase I arrest; centromeric recruitment
  [source: PMID:34297127 "PP2A-B56, which has a B subunit encoded by two partially redundant paralogs, wdb and wrd, is also required for maintenance of sister chromatid cohesion, establishment of end-on microtubule attachments, and metaphase I arrest in oocytes"]
  [source: PMID:34297127 "WDB recruitment to the centromeres depends on BUBR1, MEI-S332 and kinetochore protein SPC105R"].
- B55 and B56 antagonize Aurora B spindle assembly (a regulatory, opposing role)
  [source: PMID:34297127 "We found that both forms of PP2A, B55 and B56, antagonize the Aurora B spindle assembly function, suggesting that a balance between Aurora B and PP2A activity maintains the oocyte spindle during meiosis I"].
- Hippo [source: PMID:36205125 "PP2A(Wdb) acts genetically upstream of the antagonistic activities of the Hpo regulators Sav and Rassf"].
- Insulin/TOR and autophagy [source: PMID:22330894 "wdb genetically interacts with the PtdIns3K/PTEN/Akt signaling cascade"].

## Decisions

- Signal transduction (InterPro2GO) marked over-annotated.
- Maintenance of sister chromatid cohesion -> maintenance of meiotic sister chromatid cohesion; meiotic spindle assembly -> regulation of spindle assembly (PP2A opposes Aurora B rather than building the spindle). Same treatment applied to tws/mts/Pp2A-29B rows from PMID:34297127.

## 2026-11-01 follow-up: FlyBase and automated description gaps

- Hedgehog: Wdb-PP2A dephosphorylates highly phosphorylated Smo; PpV controls Wdb stability
  [source: PMID:33373452 "Consistent with the report that Wdb-mediated PP2A phosphatase activity (Wdb-PP2A) directly dephosphorylates highly phosphorylated Smo to prevent over-activation of Hh signaling"].
- Akt/lipid storage: [source: PMID:18827008 "It alters lipid droplet size and expression of the lipid storage perilipin-like protein LSD2 in the Drosophila ovary, but not in epithelial cells of the eye imaginal discs."]
- Both added to the description only; no NEW rows (the Smo dephosphorylation primary paper is not cached,
  and the Akt role is covered by the existing insulin receptor signaling row). Lifespan not traced.
- FlyBase text lacks the meiotic PP2A-B56 cohesion role; recorded as a MISSING_STATEMENT source defect.
