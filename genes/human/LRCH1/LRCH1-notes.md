# LRCH1 literature notes

## Evidence overview

LRCH1 is a cytoplasmic leucine-rich-repeat/calponin-homology-domain protein whose
best-supported proximal mechanism is inhibition of DOCK8-dependent Cdc42 activation
during chemokine-guided T-cell migration. The decisive study reports that “LRCH1
competes with Cdc42 for interaction with DOCK8 and restrains T cell migration” and
that chemokine-triggered PKCα phosphorylation releases DOCK8 from LRCH1 for
leading-edge recruitment [source: PMID:28028151 "Using two screening systems, we found that LRCH1 competes with Cdc42 for interaction with DOCK8 and restrains T cell migration. In response to chemokine stimulation, PKCα phosphorylates DOCK8 at its three serine sites, promoting DOCK8 separation from LRCH1 and translocation to the leading edge to guide T cell migration."]. The paper combines human screening/cell
systems with mouse primary cells and experimental autoimmune encephalomyelitis;
its EAE protection/severity findings therefore remain mouse disease context
[source: PMID:28028151 "Importantly, Dock8 mutant mice or Lrch1 transgenic mice were protected from MOG (35-55) peptide-induced experimental autoimmune encephalomyelitis (EAE), whereas Lrch1-deficient mice displayed a more severe phenotype."].

Independent human evidence supports the migration phenotype. In peripheral CD4+
T cells from an ulcerative-colitis study, LRCH1 manipulation did not alter the
assayed differentiation/cytokine outputs, while LRCH1 inhibited CXCL12-directed
migration [source: PMID:32210709 "Up or down regulation of LRCH1 did not affect the differentiation of CD4+ T cells, and the related cytokines expression. Moreover, LRCH1 inhibited migratory capacity of CD4+ T cells toward CXCL12 by PKCα."]. Lower
LRCH1 expression in active-UC mucosa and PBMCs was inversely correlated with disease
activity, but this is an association rather than proof that LRCH1 initiates UC
[source: PMID:32210709 "LRCH1 expression was highly decreased in colonic mucosa and PBMCs from patients with A-UC, and negatively correlated with disease activity."].

## Additional immune contexts

LRCH1 also restrains LAT-dependent CD8+ T-cell signaling in a study dominated by
mouse mechanistic and in-vivo experiments: the abstract reports direct LAT binding,
reduced LAT phosphorylation/GRB2 interaction, and increased LAT endocytosis
[source: PMID:32727906 "Here we have demonstrated that LRCH1 (leucine-rich repeats and calponin homology domain containing 1) directly binds LAT, reduces LAT phosphorylation and interaction with GRB2, and also promotes the endocytosis of LAT."]. The explicitly
human experiment used engineered glypican-3 CAR T cells in vitro, where LRCH1 knockout
improved migration and proliferation [source: PMID:32727906 "Furthermore, knockout of LRCH1 in human chimeric antigen receptor (CAR) T cells that recognize the liver tumor-associated antigen glypican-3 could improve CAR T cell migration and proliferation in vitro."]. The cached record is abstract-only, so assay-level details
beyond those statements should not be inferred.

In NK-92 cells, LRCH1 knockout increased tumor-contact cytotoxicity and Src/Lck
activation [source: PMID:32173150 "Further experiments revealed that LRCH1 knockout enhanced the activation of Src and Lck kinase which are important for natural killer cell cytotoxicity."]. Primary human NK cells showed increased IFN-γ and TNF-α after
LRCH1 knockout [source: PMID:32173150 "Importantly, human primary natural killer cells exhibited a similar increase in the production of IFN-γ and TNF-α when LRCH1 was knocked out."]. This abstract-only paper does not demonstrate direct LRCH1 binding
to Src or Lck, and most mechanistic evidence is confined to the NK-92 cell line.

Rat primary-microglia knockdown increased inflammatory cytokine production in a
spinal-cord-injury study [source: PMID:32631435 "LRCH1 knockdown increased the production of pro-inflammatory cytokines such as IL-1β, TNF-α, and IL-6 after in vitro priming with lipopolysaccharide and adenosine triphosphate."]. The authors explicitly used
primary microglia and a rat SCI model [source: PMID:32631435 "To elucidate the significance of LRCH1 to microglial functions, we applied lentivirus-induced LRCH1 knockdown in primary microglia culture and tested the role of LRCH1 in microglia-mediated inflammatory reaction both in vitro and in a rat SCI model."]. This supports a
species- and injury-context hypothesis, not an established human microglial core
function.

## DOCK7, cytoskeletal, and complex boundaries

PMID:29467281 supplies focused evidence for LRCH1 association with DOCK7 and a useful
negative boundary: “no interaction between LRCH1 and MYO6 was observed, although
LRCH1 did co‐immunoprecipitate DOCK7” [source: PMID:29467281 "Although other LRCH family members such as LRCH1 were identified in the MYO6 and DOCK7 BioID data sets, no interaction between LRCH1 and MYO6 was observed, although LRCH1 did co‐immunoprecipitate DOCK7"]. The same paper's MYO6-linker,
DISP-complex, and septin-remodeling mechanism is mapped to LRCH3. It must not be
transferred to LRCH1, and the LRCH1-DOCK7 co-IP alone does not establish that LRCH1
inhibits DOCK7 or forms a constitutive stable complex.

Proteome-scale studies underlying other GOA/IntAct rows corroborate DOCK8 or DOCK7
contacts but do not define a shared biochemical activity. They should remain
screen-level evidence, with partner identity and tested DOCK8 isoform retained as
provenance rather than interpreted as LRCH1 isoform-specific biology
(PMID:24255178; PMID:25416956; PMID:31515488; PMID:33961781; PMID:35271311;
PMID:40205054).

A Drosophila study found that the single fly dLRCH stabilizes the mitotic cell cortex
[source: PMID:20805893 "Taking advantage of the existence of a single LRCH gene in flies, dLRCH, we explored its function in cultured cells, and show that dLRCH act to stabilize the cell cortex during cell division."]. It also establishes that human
LRCH1-4 share the combined LRR/CH architecture [source: PMID:20805893 "In human, only four highly-related proteins (hLRCH1-4) simultaneously harbor these two motifs."]. The
fly cortex, spindle-positioning, fertility, and stress-robustness phenotypes are
family-level evolutionary context, not direct functions of human LRCH1. Likewise,
the presence of a calponin-homology domain does not by itself establish direct actin
binding by human LRCH1.

## Isoforms and remaining uncertainties

The reviewed UniProt record lists three alternatively spliced products (Q9Y2L9-1,
Q9Y2L9-2, and Q9Y2L9-3). None of the focused functional papers establishes that the
DOCK8-Cdc42, LAT, DOCK7, or immune phenotypes are unique to one endogenous LRCH1
isoform. A screened DOCK8 isoform records the partner construct that was tested, not
an LRCH1 isoform-specific function. IntAct lists TMEM14A/TMEM14B contacts for
Q9Y2L9-3, but these were not among the seeded GO annotations and no functional
mechanism was established here.

Open questions include whether LRCH1 regulates DOCK7 nucleotide-exchange activity,
whether the LAT and DOCK8 mechanisms share an endogenous membrane-recruitment step,
how the LRR and CH regions contribute independently, and which immune-cell contexts
operate in unmanipulated human tissue.

## Re-review, 2026-12-25

Second pass over every `existing_annotations` row, against the row's own evidence.

**Cytoplasm (three rows).** The IBA (`is_active_in`), the UniProt vocabulary IEA and
the IMP from the focused study were all previously ACCEPTed and are now
`KEEP_AS_NON_CORE`, and `core_functions.locations` no longer names cytoplasm. In a
eukaryote `GO:0005737` subsumes every organelle, so it cannot say where the activity
happens. None of the three rows can be refined either: the IBA and the IEA are
propagated and stop at cytoplasm by construction, and the IMP rests on a
mutant-phenotype migration study, not on a fractionation or a resolved imaging call.
UniProt itself goes no further — `SUBCELLULAR LOCATION: Cytoplasm` with
PubMed:28028151 as its only evidence — so no `NEW` cytosol row is proposed. If someone
later shows diffuse cytosolic distribution or recovers LRCH1 in a high-speed
supernatant, `GO:0005829` becomes addable on evidence of its own.

**Bare protein binding (eight rows).** All eight are now `REMOVE`, migrating the
legacy `MARK_AS_OVER_ANNOTATED` and `KEEP_AS_NON_CORE` verdicts to the
protein-binding policy. None of the interactions is doubted — DOCK8 is reported by
five independent datasets and DOCK7 by four, including a focused co-IP
[source: PMID:29467281 "Although other LRCH family members such as LRCH1 were identified in the MYO6 and DOCK7 BioID data sets, no interaction between LRCH1 and MYO6 was observed, although LRCH1 did co‐immunoprecipitate DOCK7"]. `GO:0005515` is removed
because it names neither partner nor consequence, and no screen row carries evidence
for a more specific term of its own. The ninth row, the focused PMID:28028151 one,
stays `MODIFY` to `GO:1990624`, now with its supporting quotes attached.

**`GO:0034260` negative regulation of GTPase activity (IDA).** The previous review
MODIFYed this to the molecular function `GO:1990624`, switching aspect and qualifier.
Changed to `GO:2001107` negative regulation of Rho guanyl-nucleotide exchange factor
activity, which keeps the row in biological process with `involved_in` and states what
was actually measured. `GO:0034260` negatively regulates `GO:0003924` GTPase activity
and is a child of `GO:0051346` negative regulation of hydrolase activity, i.e. reduced
GTP hydrolysis; LRCH1 does the opposite half of the cycle, blocking exchange
[source: PMID:28028151 "Next, we identified that LRCH1 competes with Cdc42 for binding to the catalytic DHR-2 domain of DOCK8 and restricts the GEF activity of DOCK8."].
`GO:2001107` is a sibling under `GO:0043087` regulation of GTPase activity, so the
correction is lateral, not a refinement. UniProt's own curated text agrees with the
mechanism and not with its own term choice
[source: file:human/LRCH1/LRCH1-uniprot.txt "Acts as a negative regulator of GTPase CDC42 by sequestering CDC42-guanine exchange factor DOCK8."], which is recorded as a
`WRONG_TERM` source defect at `PROBABLE` — not `CONFIRMED`, because `GO:0043087` has
long been used loosely for the GTPase cycle as a whole and the choice may have been
deliberate shorthand.

**IBA rows (tree read).** `just phylo human LRCH1` was run against PANTHER 19.0.
PAINT node PTN002699694 is the LRCH1 orthologue group at Euteleostomi, 13 leaves in 13
species and a single subfamily; LRCH1 sits 8 steps below it across no duplication,
no horizontal transfer and no PAINT loss, and is itself a seed, which is the expected
marker of experimental grounding on the target rather than circularity. For the two
process rows the mouse seed is a one-to-one orthologue at 95% identity. The seeds do
not bracket the node — both are mammalian, with an MRCA at Euarchontoglires five steps
below it — so the vertebrate-wide extent of the T-cell role is asserted rather than
observed. That caveat is recorded in the family review and not acted on: T cells,
chemokines and DOCK8 are present throughout Euteleostomi, and no group member has been
shown to have lost the function. Both process IBAs stay `ACCEPT`.

**No new process terms proposed.** The LAT, NK-cell and microglial work was
re-examined and still does not meet the bar. PMID:32727906's mechanism is mouse, its
human result is engineered CAR T cells in vitro, and the cache is abstract-only;
PMID:32173150 is NK-92 with a bounded primary-cell cytokine result; PMID:32631435 is
rat microglia. These remain knowledge gaps and suggested questions.

**Nothing new in the literature.** A PubMed re-check found no functional LRCH1 paper
beyond those already cited.
