# CHIB notes

Re-review, December 2026 (second look; the earlier review had no history record).

## The main correction: the evidence was better than the review said

The previous version supported almost every row with fragmentary quotes from the
deep-research file (`"its primary biochemical function is"`, `"producing
chitooligosaccharides."`). CHIB is in fact one of the few genes in this family with
**measured** biochemistry, and the review now cites it:

- Purified from maize seed with its paralog ChitA [PMID:1551872 "We have purified two
  28-kDa chitinases, designated Chitinase A (Chit A) and Chitinase B (Chit B), from maize
  seeds to homogeneity"].
- Antifungal in vitro against three fungi [PMID:1551872 "When tested in vitro for
  antifungal activity against the growth of Trichoderma reesei, Alternaria solani, and
  Fusarium oxysporum, Chit A showed greater antifungal activity than Chit B."].
- A third of ChitA's specific activity and a tenfold weaker substrate-analogue binding
  constant [PMID:1551872 "The specific activity of Chit A was determined to be 3-fold
  higher than that of Chit B."].

The `NEW` defence-response-to-fungus row accordingly changed from `IEA` with a keyword
reference to **IDA on PMID:1551872**, which is the same evidence GO already uses for the
identical annotation on the paralog P29022.

## Withdrawn claim

The previous description and the `defense response` row read the fall-armyworm data as
support for an anti-herbivore function of CHIB. The study implicates a different
chitinase [PMID:34056671 "Analysis of chitinase transcript abundance after caterpillar
feeding and proteomic analysis of maize leaf trichomes in the two inbreds implicated
chitinase PRm3 found in Tx601 as a potential insecticidal protein."]. Wound and herbivory
induction of chitinase B at transcript level, and a rise in bulk chitinase activity, do
hold [PMID:34056671 "The results indicated that both chitinase transcript abundance and
enzymatic activity increased in response to FAW feeding and mechanical wounding."]. No
insect-defence term is proposed, and the question is left in `suggested_questions`.

## Source defect raised

UniProt places P29023 in the **class I** subfamily while its 87%-identical paralog
P29022 is **class IV**, and the literature treats both as class IV [PMID:24627966
"polyglycine hydrolases, as proteases that selectively cleave glycine-glycine peptide
bonds within the polyglycine linker of plant class IV chitinases"; PMID:39202446 "Most
GH19 chitinases presented a basic isoelectric point, specifically Zm00001eb078730 and
Zm00001eb425600 (Cta1 and Ctb1) from class IV"]. The architecture agrees: hevein domain,
short Gly-rich linker, no C-terminal extension. Raised as `OUTDATED_STATEMENT` /
`PROBABLE`, since class assignment is a nomenclature judgement and the correction is
inferred rather than read from a curation note. No annotation depends on it.

## Smaller changes

- `GO:0004568` ACCEPT → MODIFY to endochitinase activity, matching the three poplar
  reviews in this batch; the new IBA row for the same term is treated the same way.
- `GO:0005975` stays MARK_AS_OVER_ANNOTATED, but for a checked reason: GO does not place
  chitin catabolism under carbohydrate metabolic process (chitin is a carbohydrate
  *derivative*), so the row is a family-signature over-reach, not a true parent.
- `GO:0000272` MODIFY → KEEP_AS_NON_CORE, for the same hierarchy reason.
- The gene model identifier in the description is updated to Zm00001eb425600 (Ctb1).

## Residues

All six GH19 positions of ChitA are retained in CHIB (Glu145, Glu154, Ser186, Tyr189,
Glu248, Arg260), and the protein ends at the final cysteine with no C-terminal vacuolar
sorting extension, consistent with the secreted location. Reproducible in
`genes/POPTR/WIN6.2B/WIN6.2B-bioinformatics/`, which covers all four genes of this batch.
