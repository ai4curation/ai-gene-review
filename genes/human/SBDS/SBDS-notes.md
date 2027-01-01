# SBDS — curation notes

## The reaction

SBDS is the factor that finishes the large ribosomal subunit, and it is reviewed
here alongside EIF6, which is its substrate. With the GTPase EFL1 it evicts eIF6
from the cytoplasmic 60S subunit; because eIF6 sits on the face that contacts the
40S, that eviction is what makes the subunit competent to join and translate.
UniProt states the whole mechanism in one sentence
[source: file:human/SBDS/SBDS-uniprot.txt "Together with EFL1, triggers the GTP-dependent release of EIF6 from 60S pre-ribosomes in the cytoplasm, thereby activating ribosomes for translation competence by allowing 80S ribosome assembly and facilitating EIF6 recycling to the nucleus, where it is required for 60S rRNA processing and nuclear export."].

The genetics are unusually clean for a ribosomopathy: it is the *uncoupling* of
GTP hydrolysis from eIF6 release that causes the disease
"Uncoupling of GTP hydrolysis from eIF6 release on the ribosome causes Shwachman-Diamond syndrome." (PMID:21536732).

## Both sides of the nuclear envelope

Releasing eIF6 also sends it back to the nucleus, so SBDS is needed in the nucleolus
too. It is enriched there [source: PMID:17475909 "Human SBDS is enriched in the nucleolus, the major cellular site of ribosome biogenesis."],
and the localisation is not incidental — it depends on active rRNA transcription
[source: PMID:17475909 "SBDS nucleolar localization is dependent on active rRNA transcription"]. It
binds the large subunit and its rRNA directly
[source: PMID:17475909 "SBDS migrates together with the 60S large ribosomal subunit in sucrose gradients and coprecipitates with 28S ribosomal RNA (rRNA)."],
and depleting it disturbs pre-rRNA processing
[source: PMID:17643419 "Analysis of pre-rRNA processing in a stable SBDS knock-down HEK293-derivative cell line revealed accumulation of a small RNA which is a further indication of SBDS involvement in rRNA biosynthesis."].

`GO:0043022` ribosome binding is refined to `GO:0043023` ribosomal large subunit
binding, on this row's own evidence and consistently with the same refinement applied
to EIF6 in this batch. `GO:0003723` RNA binding is `TOO_GENERAL` beside the rRNA
binding row: it comes from a proteome-wide interactome capture, a method that cannot
say which RNA even in principle.

`GO:0042254` ribosome biogenesis is **not** redundant with `GO:0042256` cytosolic
ribosome assembly. I checked the ancestry: GO:0042256 sits under ribosome assembly →
membraneless organelle assembly → organelle assembly → cellular component assembly,
and GO:0042254 is not among its ancestors. Both are accepted.

## The microtubule activity is real, and non-core

The one genuinely difficult call. SBDS also localises to the mitotic spindle and
stabilises microtubules
[source: PMID:18324336 "SBDS colocalized with the mitotic spindle in control primary BMSCs, lymphoblasts, and skin fibroblasts and bound to purified microtubules."],
[source: PMID:18324336 "Recombinant SBDS protein stabilized microtubules in vitro."], with a
phenotype to match [source: PMID:18324336 "primary BMSCs and lymphoblasts from SDS patients exhibited an increased incidence of abnormal mitoses"],
and a second group placed it at the spindle independently
"SBDS expression and localization at the mitotic spindle in human myeloid progenitors." (PMID:19759903).

This is direct biochemistry in primary human cells from two groups, so it is not
second-guessed. It is nonetheless `KEEP_AS_NON_CORE`, not core: the eIF6 eviction
reaction is what SBDS is required for, what its disease mutations break, and what is
conserved to archaea, while the microtubule activity has no counterpart in that
mechanism. The two have never been separated genetically, which is recorded as the
knowledge gap: no variant is known that kills microtubule binding while leaving eIF6
release intact.

## The disease-phenotype rows

Three rows come from patient observations rather than from assays on the protein, and
they do not all deserve the same treatment.

- `GO:0002244` hematopoietic progenitor cell differentiation — `KEEP_AS_NON_CORE`.
  The best supported of the three: the spindle localisation was shown specifically in
  myeloid progenitors, so there is a cell type and a candidate mechanism, not just a
  clinical association.
- `GO:0048539` bone marrow development — `MARK_AS_OVER_ANNOTATED`. The reference is a
  single case report "Congenital aplastic anemia caused by mutations in the SBDS gene: a rare presentation of Shwachman-Diamond syndrome." (PMID:15342903).
  Aplastic anemia is failure of a formed marrow, not a defect in building one.
- `GO:0030282` bone mineralization — `MARK_AS_OVER_ANNOTATED`. The reference is a
  clinical prevalence study "Shwachman-Diamond syndrome is associated with low-turnover osteoporosis." (PMID:17920346).
  Reduced bone *turnover* is a remodelling rate, not mineral deposition, and nothing
  in it addresses mineralisation by a cell SBDS is in.

The common thread is necessity versus participation. Loss of SBDS breaks marrow and
bone because progenitors and osteoblasts are among the cells least able to tolerate a
shortfall in translation-competent subunits; that makes the gene necessary for those
outcomes without making its product a participant in them. The knock-down profiling
shows the shape of the connection, with bone morphogenesis genes among those whose
expression changes.

`GO:0030595` leukocyte chemotaxis is kept as non-core rather than over-annotated,
because here there *is* a mechanism that is not purely translational: chemotaxis
depends on the microtubule cytoskeleton, which SBDS stabilises. The defect itself is
well measured "The chemotaxis defect of Shwachman-Diamond Syndrome leukocytes." (PMID:14743349).
Neither has been shown to cause the other.

## Cytoplasm

`GO:0005737` ×3 is `TOO_GENERAL`: `GO:0005829` cytosol is asserted with the same
`located_in` qualifier and entails them. None can be refined on its own evidence — one
is a keyword propagation, and the two IDAs come from studies about the nucleolar and
spindle pools, where cytoplasmic signal is the complement of nuclear staining rather
than a resolved compartment.

## Correction: the GEF activity (added after PR review)

My first pass through this gene described the EFL1 partnership throughout but never named the
activity, and then removed eight bare protein-binding rows on the ground that the EFL1 interaction
was "stated by specific terms elsewhere in this review" — which was not true of any term in the
file. The review bot on PR #9540 caught it. The activity is directly measured, on human proteins:

- [source: PMID:25991726 "Association of EFL1 to SBDS did not modify the affinity for GTP but dramatically decreased that for GDP by increasing the dissociation rate of the nucleotide."]
- [source: PMID:25991726 "Thus, SBDS acts as a guanine nucleotide exchange factor (GEF) for EFL1 promoting its activation by the release of GDP."]

That is the definition of exchange factor activity rather than an inference from phenotype, so
`GO:0005085` is now a `NEW` row and a second core function. It also supplies the mechanism the rest
of the review kept gesturing at: SBDS hydrolyses nothing itself, and eIF6 comes off the 60S subunit
because SBDS loads EFL1 with GTP on the subunit surface, where hydrolysis then does the work.

The general lesson for this kind of review: a removal whose justification is "a better term says this
already" is only as good as that term's existence, and it is worth checking the term is in the file
rather than in my head.
