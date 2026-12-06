# CHD1 curation notes

## 2026-10-01 current-GOA and IBA re-review

Reviewed *Saccharomyces cerevisiae* **CHD1/YER164W** after a forced UniProt/GOA
refresh. Chd1 is the conserved SNF2-family ATP-dependent chromatin remodeler that
slides nucleosomal DNA and spaces nucleosomes during transcription-coupled chromatin
reassembly; its yeast activity is directly supported by the foundational in vitro
work on purified Chd1p [PMID:10811623 "Biochemical experiments using Chd1p purified
from yeast showed that it reconfigures the structure of nucleosome core particles"]
and by later domain, genome-wide and structural papers.

### Source refresh

- The old review had **65** rows; live GOA now has **66** rows. The extra live
  row is a duplicate `GO:0140658`/`IDA`/`PMID:10811623` assertion in GOA, so
  the refreshed review has **82** rows: 65 active, 17 explicitly `retired: true`.
- `just fetch-gene yeast CHD1 --force` backfilled qualifiers and exact IBA donor
  sets for the live rows, added 17 live GOA rows that were missing from the old
  review, and left 17 historical source rows no longer present as exact current GOA
  assertions.
- The stale rows retained as retired are:
  - 9 old non-`GO:0005515` rows: the pre-refresh `GO:0000123`, plus keyword and ARBA
    electronic rows for nucleotide binding, DNA binding, ATP binding, nucleus,
    chromatin organization, DNA-templated transcription, hydrolase activity and
    nucleosome organization.
  - 8 exact generic `GO:0005515 protein binding` IPI rows from older interactome
    screens: PMIDs 12242279, 14759368, 16429126, 16554755, 19536198, 20489023,
    21179020 and 37968396. These now all use `REMOVE`, because the bare protein
    binding term does not add an informative molecular function for a well
    characterized ATP-dependent remodeler.
- All 17 newly seeded live rows were reviewed. The new experimental/electronic rows
  restored SAGA/SLIK membership, ATP binding, nuclear/chromosomal localization,
  RNA Pol I/II transcription termination and elongation, ATP hydrolysis, and five
  IGI rows for `GO:2000104 negative regulation of DNA-templated DNA replication`;
  the latter were kept as non-core genetic-context phenotypes rather than core
  Chd1 process annotations.
- The broad experimental `GO:0008094 ATP-dependent activity, acting on DNA` row from
  PMID:10811623 was changed to `MODIFY`, with replacement
  `GO:0140658 ATP-dependent chromatin remodeler activity`, because the
  Chd1-specific assay is ATP-dependent nucleosome remodeling rather than generic
  activity on naked DNA.

### IBA / PAINT review

All eight live IBA rows were checked against `interpro/panther/PTHR45623`.

- `PTN002473914` carries the IBD assertions for `GO:0000785 chromatin`,
  `GO:0005634 nucleus`, `GO:0003677 DNA binding`, `GO:0003682 chromatin binding`,
  `GO:0016887 ATP hydrolysis activity`, `GO:0042393 histone binding`,
  `GO:0140658 ATP-dependent chromatin remodeler activity` and `GO:0006338
  chromatin remodeling`. This is the pan-CHD node, not a CHD1/CHD2-specific one:
  per `PTHR45623-entries.csv` its donor sets include human CHD3 (`Q12873`), CHD4
  (`Q14839`) and CHD5 (`Q8TDI0`), fly Mi-2/Chd3, worm chd-3 and PomBase mit1, so it
  spans the Mi-2/NuRD subfamily as well as the CHD1 clade. Budding-yeast Chd1
  (`SGD:S000000966`) is inside this clade and appears in the PAINT evidence for all
  rows except the histone-binding row, whose only donors are the three mouse CHD
  paralogs `MGI:MGI:1915022`, `MGI:MGI:2448567` and `MGI:MGI:3036258`. The
  distinction matters for that row in particular, because calling the node
  CHD1/CHD2-like made a mouse-NuRD-seeded transfer sound like tight CHD1-clade
  inheritance.
- `PTN001326511` carries `GO:0034728 nucleosome organization`. PAINT scopes it to
  `taxon:2759` (Eukaryota), so it is not a narrower fungal or Chd1-family node; what
  makes the IBA explicitly target-grounded is that its sole donor is
  `SGD:S000000966`, the gene under review.
- Self appearance in `WITH/FROM` was retained as expected PAINT descendant
  evidence, not circularity. No target-specific loss was found for the inherited
  chromatin/nucleus/remodeling/DNA-binding/ATPase/nucleosome-organization calls.
  `GO:0042393 histone binding` was retained as non-core, because histone/nucleosome
  binding is a reasonable inherited property but is less direct than
  nucleosome-dependent ATPase/remodeler activity.

### Literature checked

Cached deep-research reports from Falcon and Perplexity agreed on the central
biology: Chd1 is a nuclear, monomeric chromatin remodeler that couples ATP
hydrolysis at SHL2 to nucleosome sliding and helps re-establish nucleosome
organization across active gene bodies after RNA Pol II passage.

Cached primary references read during the pass included:

- PMID:10811623 for ATP-dependent chromatin remodeling by purified budding-yeast
  Chd1.
- PMID:21623345 for the C-terminal SANT/SLIDE DNA-binding domain required for
  DNA/nucleosome binding and remodeling.
- PMID:21940898 and PMID:26861626 for the Isw1/Chd1 nucleosome-spacing role in
  genome-wide nucleosome organization.
- PMID:22922743, PMID:23468649 and PMID:25395991 for Chd1 recruitment to active
  transcribed regions and its role in transcription-coupled chromatin structure.
- PMID:33174727 for ATP-dependent remodeling and nucleosome unwrapping.
- PMID:34520455 for the non-core but valid role at sites of double-strand breaks.

The newer PubMed search for 2024-2026 Chd1/yeast papers found several mechanistic
or structural studies. They reinforced the ATP-dependent
chromatin-remodeler/nucleosome-spacing model and did not motivate additional GO
assertions.

### Remaining uncertainty

`GO:0140002 histone H3K4me3 reader activity` remains `UNDECIDED`. Pray-Grant
et al. reported H3K4 methylation recognition for budding-yeast Chd1, but later
biochemical/structural studies argue that the yeast chromodomains lack the
aromatic cage used by human CHD1 and that Chd1 localization is mediated through
elongation factors rather than direct H3K4me3 reading. That is a real primary
literature conflict, not an IBA propagation issue, so the existing uncertainty was
left in place.

## 2026-12-06 update: second review round on PR 3730

The review flagged six inconsistencies between an action, its stated reason, and the evidence actually cited. All six are addressed; the GOA refresh mechanics, source preservation and PAINT adjudication were confirmed sound and are unchanged.

- **`GO:0006366 transcription by RNA polymerase II` was `ACCEPT` while its parent `GO:0006351` was `MARK_AS_OVER_ANNOTATED`.** The file asserted both that the parent overshoots and that the child is core. Resolved by making both rows rest on breadth alone: `GO:0006366` is now `KEEP_AS_NON_CORE`, matching its ARBA sibling `GO:0010468`, because it is the direct parent of the `GO:0006368` elongation and `GO:0006369` termination rows this review accepts with IPI/IGI/IMP support. The `GO:0006351` reason's "could be misread as Chd1 performing RNA synthesis" clause is withdrawn: taken seriously it would equally condemn the elongation and termination rows, which are well supported.
- **The DSB rows were `ACCEPT` (= core) while the notes called the role non-core and `core_functions` had no repair entry.** `GO:0000724`, `GO:0000729` and `GO:0035861` are now `KEEP_AS_NON_CORE`, matching this file's own description of [PMID:34520455 as "the non-core but valid role at sites of double-strand breaks"]. The claims are unchanged and the IMP evidence is not in doubt; the underlying activity is the core ATP-dependent remodelling deployed in a repair context. `GO:0000729`'s reason also called a BP term annotated `involved_in` a "core molecular function"; that aspect slip is fixed.
- **The same inconsistency in the Pol I/nucleolar cluster** (`GO:0000182`, `GO:0030874`, both `GO:0006363` rows) is resolved the same way: these are a locus-specific deployment of the core remodelling activity, and `core_functions` names nucleosome array spacing and transcription-coupled restoration, with no rDNA- or nucleolus-specific function.
- **The `GO:0042393 histone binding` rationale was contradicted by this repo's own research.** The summary had claimed Chd1 makes "minimal direct contacts with histone proteins", relying predominantly on DNA. That is withdrawn as wrong: [file:yeast/CHD1/CHD1-deep-research-perplexity.md "conserved acidic residues D729 and E669 in CHD1 contact the H4 tail, and these contacts are conserved across multiple classes of remodeling enzymes"] and ["The repositioning of ATPase lobe II upon ATP binding enables critical contacts with the histone H3 alpha-one helix and the histone H4 tail"]. Direct histone contact is central to catalysis. `KEEP_AS_NON_CORE` stands on two different grounds, now stated: the term names a contact that is one element of the remodeler activity already asserted as core, and this is the only IBA row on CHD1 with no yeast donor. The off-topic `supported_by` quote (PMID:12682017, on Spt4-Spt5/Spt16-Pob3 elongation-factor interaction) is replaced with the two histone-contact statements.
- **`PTN002473914` was described throughout as "the CHD1/CHD2-like ancestral node".** It is the pan-CHD node: per `PTHR45623-entries.csv` its donor sets include human CHD3 (`Q12873`), CHD4 (`Q14839`) and CHD5 (`Q8TDI0`), fly Mi-2/Chd3, worm chd-3 and PomBase mit1. All seven `propagation_review` comments and the notes are corrected. `PTN001326511` was called "the fungal Chd1 node" in the YAML and "the narrower eukaryotic Chd1-family node" in the notes; PAINT scopes it to `taxon:2759` with `SGD:S000000966` as its sole donor, which is what makes that IBA target-grounded.
- **`GO:0001178` misattributed the genetic interaction to Set2.** The GOA `WITH/FROM` is `SGD:S000000449`, which this same review resolves to ISW1 on the `GO:0140750` rows from PMID:26861626; the Set2 interaction belongs to the `GO:2000104`/PMID:18245327 rows. The `supporting_text` was the article title, which never mentions start-site selection, and is replaced with [PMID:19948887 "we found that a chd1 mutation caused cryptic initiation of transcription"] and ["We further observed enhancement of cryptic initiation in chd1 isw1 mutants"].
- **`description` asserted "heterochromatin organization"** with no support in any of the 82 rows, the UniProt record or the falcon report. The clause is dropped.
- Two 🔵 items also taken: the SAGA summary now says membership is curator-supported with stoichiometric/structural inclusion debated, noting that PMID:25216679 does not mention Chd1; and `GO:0000976`'s title-only `supporting_text` is replaced with the verified NDR-binding statements from PMID:23468649.

Still open from the 🔵 list: roughly a dozen other older rows still use an article title as `supporting_text` (notably `GO:0000123`, the `GO:0005634` NAS row, `GO:0000785`/PMID:12504018, `GO:0006369`/IMP and `GO:0034728`/IMP). Better quotes are cached in each case; bringing them up to the standard of the 17 newly seeded rows is a follow-up pass, not a change this round made.

Revalidated: `just validate yeast CHD1` → `✓ Valid`, `✓ All validations passed for yeast/CHD1`.
