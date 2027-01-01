# Shadow log: go-annotation 6748

Review of annotations to `GO:0046900` tetrahydrofolylpolyglutamate metabolic process and
`GO:0046901` tetrahydrofolylpolyglutamate biosynthetic process, before a proposed obsoletion.

**Blinding:** PARTIAL. The thread was read as of 2026-12-28T15:05:47Z. It held the opening
post and one comment, which says the FlyBase rows are done. The issue was open.

**Not consulted:** the upstream spreadsheet, the linked ontology ticket, and the full text of
the abstract-only papers (PMID:15961386, PMID:1939056, PMID:9054377, PMID:3619447,
PMID:8408020, PMID:10964921, PMID:10799479).

## 2026-12-28: conclusion

The obsoletion is reasonable. Each term covers a single enzyme step: `GO:0046901` is the
FPGS reaction, and `GO:0046900` adds only its reversal by GGH. Four points go beyond the issue.

1. **GGH needs a replacement and FPGS mostly does not.** The FPGS family root already carries
   `GO:0009396`. The GGH node carries no other folate process.
2. **Folate cycle and tetrahydrofolate biosynthesis are poor fallbacks for FPGS.**
3. **S. pombe fol3 is a dihydrofolate synthase by similarity**, so its row needs its own decision.
   Its process is already annotated as `GO:0006761` dihydrofolate biosynthetic process.
4. **The impact list is incomplete.** See "Sources the issue does not list".

## Rows made by curators

Read from QuickGO on 2026-12-28 (its annotation set is dated 2026-07-28, so rows already
fixed upstream still appear).

| Protein | Row | What the paper shows | Disposition |
|---|---|---|---|
| Human FPGS Q05932 | `GO:0046901` IDA PMID:3619447, PMID:8408020 | Enzyme kinetics; mitochondrial activity needed for folate accumulation | Remove; `GO:0004326` is annotated from both |
| Human FPGS fragment Q96DJ6 | `GO:0046901` TAS PMID:10964921 | Transcript survey; the entry has 17 residues | Remove; not in the issue |
| Mouse Fpgs P48760 | `GO:0046901` IDA PMID:9054377 | FPGS activity in cell extracts | Remove; `GO:0004326` is annotated |
| Mouse Fpgs P48760 | `GO:0046901` IMP PMID:24532667 | Promoter knockout; liver polyglutamates unchanged | Remove; `GO:0004326` is annotated |
| Arabidopsis FPGS1 F4K2A1 | `GO:0046901` IMP PMID:21233333 | Monoglutamylated folates rise in the mutant | `GO:0009396`, and `GO:0004326` by IMP |
| Arabidopsis GGH1 Q9SYL6, GGH2 O65355 | `GO:0046900` IDA PMID:15961386 | Purified enzymes cleave folyl pentaglutamates | `GO:0006760`; refine `GO:0008242` to `GO:0034722` |
| E. coli FolC P08192 | `GO:0046901` EXP PMID:1939056 | Kinetics of both activities in a mutant | Remove; add `GO:0004326` and `GO:0008841` |
| S. pombe fol3 Q9UTD0 | `GO:0046901` IC from `GO:0004326` | No assay | Remove; `GO:0006761` and `GO:0009396` are annotated; query `GO:0004326` |
| Drosophila Fpgs1 Q9VYL1, Fpgs2 Q9VQW0 | `GO:0046901` ISS | From human FPGS | Remove; `GO:0004326` ISS exists |
| Rat Fpgs A0ABK0LTV5 | `GO:0046901` ISO, three rows | From human and mouse | Remove; `GO:0004326` IDA exists |

## Why the fallback terms matter

Folate cycle (`GO:0035999`) is the interconversion of one-carbon units carried by
tetrahydrofolate. Tetrahydrofolate biosynthetic process (`GO:0046654`) is the formation of
tetrahydrofolate. FPGS does neither; it lengthens the tail of a folate that already exists.
FPGS mutants do have one-carbon defects, for example depleted methionine and purines in the
Arabidopsis mutant [source: PMID:21233333 "Methionine and purines, which are synthesized de novo in plastids via C1 enzymatic reactions, were particularly depleted"].
That shows the pathway needs polyglutamylated cofactors, not that FPGS carries out its steps.
`GO:0009396` folic acid-containing compound biosynthetic process is accurate.

For GGH, `GO:0006760` folic acid-containing compound metabolic process is accurate without
claiming synthesis or breakdown of the folate itself. Zebrafish *ggh* (Q6NY42) already has it
by IDA (PMID:19005029, which we have not read), with the qualifier `acts_upstream_of_or_within`.
That is a precedent in the same family, though a weaker claim than `involved_in`.

## PAINT

- **PTN000140059 (GGH, PTHR11315), 142 IBA rows.** `GO:0046900` is seeded only by Arabidopsis
  GGH1 and GGH2, whose rows go in the same obsoletion. Zebrafish *ggh* is already a seed for
  `GO:0034722` here and could seed `GO:0006760` if its qualifier (above) allows. Otherwise the
  replacement depends on the Arabidopsis rows being modified, not deleted.
- **PTN000124000 (FPGS branch, PTHR11136), 167 IBA rows.** Remove `GO:0046901`. The root,
  PTN000123998, asserts `GO:0009396`. Its FPGS-branch seeds are Arabidopsis FPGS1, mouse Fpgs
  and human FPGS, and on all three the supporting curated row is `GO:0046901`. If those rows are
  all deleted, the remaining seeds are bacterial FolC and fungal dihydrofolate synthases. Moving
  the Arabidopsis row up to `GO:0009396` keeps one FPGS seed.

## S. pombe fol3

UniProt names fol3 a probable dihydrofolate synthetase (EC 6.3.2.12) by similarity. In
S. cerevisiae the first glutamate is added by FOL3 and the tail is extended by MET7
(PMID:10799479); S. pombe has an ortholog of each, fol3 and met7. The `GO:0004326` claim on fol3
comes from the family root, where bifunctional enzymes such as FolC justify both activities.
Two PomBase GO-CAMs give fol3 both activities on that same IBA evidence, so this is a deliberate
choice, and we have no S. pombe assay against it. We therefore ask for a check of the activity
and do not propose removing it.

The process row is different, because the term is going away. No replacement is needed: fol3
already has `GO:0006761`, inferred from `GO:0008841`, and `GO:0009396` by IBA. An earlier version
of this record proposed `GO:0046654`. That was wrong: fol3 forms dihydrofolate, and a later
enzyme reduces it to tetrahydrofolate. The `GO:0046654` row on S. cerevisiae FOL3 is no precedent
either; it is an RCA row from a pathway mapping, not an assay.

## Sources the issue does not list

| Source | Rows | Note |
|---|---|---|
| TreeGrafter, GO_REF:0000118 | 3,148 (`GO:0046901`), 3,234 (`GO:0046900`) | Will follow PAINT after a rebuild |
| ARBA00084573 to `GO:0046901` | 0 at present | Rule still served by UniProt |
| TAS on Q96DJ6 | 1 | 17-residue fragment |
| GO-CAM models | 5 | 66a3e0bb00002988, 6870555700003085, 671ae02600003666, 67369e7600001117, 67369e7600001890 |

Listed sources, for comparison: ARBA00084572 has 140 rows in QuickGO (the issue says 9), and
GO_REF:0000041 has 1,094 for `GO:0046901` (the issue says 146). PAINT supplies 309 IBA rows
(142 and 167; the issue says 242). The issue may be counting a
different or filtered set. The current InterPro2GO file (2026-08-03) has no entry for either term.

The 30,675 GO_REF:0000108 rows depend on `GO:0004326` being `part_of` `GO:0046901`. The issue
says these will follow the ontology change. They will disappear unless the link is moved to
`GO:0009396`.

## Genes reviewed in this repository

All nine reviews were written before the proposal. The terms are still live, so no review was
changed. When the terms are obsoleted:

| Review | Current verdict | Change needed |
|---|---|---|
| human FPGS, yeast MET7, S. pombe met7 | `GO:0046901` accepted, core process | Core process becomes `GO:0009396` |
| E. coli folC | `GO:0046901` accepted | As above for the FPGS activity; `GO:0009396` rows are now `TOO_GENERAL` and need another look |
| P. falciparum DHFS-FPGS | `GO:0046901` accepted | Core process becomes `GO:0009396` |
| human GGH | `GO:0046900` accepted, only folate process | Core process becomes `GO:0006760` |
| yeast FOL3 | `GO:0046901` over-annotated | None; the row disappears |
| S. pombe fol3 | `GO:0046901` non-core, and a listed replacement for `GO:0009396` | Drop that replacement; align `GO:0004326` with FOL3 once the query is settled |
| yeast RMA1 | `GO:0046901` undecided | None; the row disappears |

The modules `folate_uptake_transport` and `tetrahydrofolate_biosynthesis` and the PTHR11136
family review also use `GO:0046901`.

## What remains

- Update the reviews, modules and family review above after the obsoletion.
- Compare with the upstream spreadsheet at rating time.
