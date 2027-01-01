# IFNA7 (interferon alpha-7, IFN-alpha J / J1; UniProt P01567)

## Inputs consulted

- `IFNA7-goa.tsv`: 32 rows, none with positive experimental evidence. 10 IBA
  (GO_REF:0000033), 3 IEA (InterPro2GO; combined IEA), 2 NAS (ComplexPortal, both citing the
  review PMID:30936491), 4 PINC TAS rows on PMID:2995168, and 14 Reactome TAS rows, all of
  them for extracellular region (GO:0005576).
- `IFNA7-uniprot.txt`: the only ECO:0000269 tag on the entry is the signal peptide (1..23),
  from N-terminal sequencing of protein purified from virus-induced leucocyte interferon
  (PubMed:9425112). The FUNCTION and SUBCELLULAR LOCATION comments carry no evidence tags,
  and the FUNCTION text is generic IFN-alpha boilerplate.
- `IFNA7-deep-research-affinage.md` (3 PMIDs; audited below).
- Europe PMC searches: IFNA7 / "IFN-alpha7" / "IFN-alpha 7" / "interferon alpha 7" /
  "alpha J1"; IFN-alpha subtype comparison series; IFN-alpha J plus natural killer cells
  (Ortaldo/Pestka papers); IFNA7 with poly(I:C)/dsRNA. QuickGO for GO:0051607 on P01567,
  P01563 and P01562, and for human GO:0043330 usage. OLS for every id authored here.
- Comparator in this repo: `genes/human/IFNB1/IFNB1-ai-review.yaml`.
- Unreachable here: PANTHER (so no `IFNA7-phylo.yaml`) and reactome.org. All 14 cited
  Reactome events do have cached `reactome/R-HSA-*.md` summaries; each was read and is
  quoted on its row.

## What the gene product is

IFNA7 is one of the 13 functional human IFN-alpha genes in the type I interferon cluster on
chromosome 9p. It encodes a 189-residue precursor: a 23-residue signal peptide plus a
166-residue mature chain with two disulfides and no N-glycosylation site. Older names are
IFN-alpha J (the 1982 genomic clone) and IFN-alpha J1 (the Namalwa cDNA of PMID:2995168);
UniProt keeps both as alternative names.

The mature protein is a genuine product of virus-induced human leucocytes: it was purified
from a Sendai-virus-induced leucocyte IFN preparation and identified by N-terminal
sequencing and mass mapping [source: PMID:9425112 "The highly purified leucocyte IFN-alpha preparation was found to contain at least nine different IFN-alpha species: IFN-alpha1a, IFN-alpha2b, IFN-alpha4b, IFN-alpha7a, IFN-alpha8b, IFN-alpha10a, IFN-alpha14c, IFN-alpha17b and IFN-alpha21b."], and it is likewise a separable component of
lymphoblastoid IFN [source: PMID:10638703 "Nine interferon-alpha subtypes, IFN-alpha1, IFN-alpha2, IFN-alpha5, IFN-alpha7, IFN-alpha8, IFN-alpha10, IFN-alpha14, IFN-alpha17, and IFN-alpha21, were separated from purified human lymphoblastoid IFN."]. Both lines are
direct evidence that the endogenous protein is secreted and recoverable from the
extracellular medium.

Allelic form: a PCR survey of pooled genomic DNA from over 28,000 individuals found only
one circulating variant [source: PMID:8910771 "The results show that only one variant form for each of IFN-alpha 7, IFN-alpha 14, and IFN-alpha 21, namely, IFN-alpha 7a, IFN-alpha 14c, and IFN-alpha 21b, is detectable in the genomic DNA of the population examined."]. This matters
for the older literature, where "IFN-alpha J" and "IFN-alpha J1" denote sequences differing
at one residue (position 107 of the mature chain: Lys in alpha J, Glu in alpha 7/J1)
[source: PMID:2817813 "IFN alpha J and IFN-alpha 7 differ only by one amino acid, at position 107, where a lysine in IFN-alpha J has been replaced by a glutamic acid in the IFN-alpha 7."].
The P01567 mature chain has Glu at mature position 107 (checked against the SQ block), i.e.
it is the IFN-alpha 7 / J1 form, not alpha J. Several NK-cell papers are about alpha J and
are therefore evidence about a one-residue variant of this protein, not about it directly
(see "Natural killer cells" below).

## Molecular function

**Type I interferon receptor binding and cytokine activity (core).** Every functional
property measured for this subtype runs through IFNAR. Purified bacterial IFN-alpha J1 has
antiviral activity on human cells at a specific activity of 1.3 x 10^8 units/mg
[source: PMID:2995168 "The bacterial IFN-alpha J1 was purified (to over 90% purity) to a specific activity of 1.3 X 10(8) units/mg."], [source: PMID:2995168 "IFN-alpha J1 exhibits a distinct antiviral activity."]. Lavoie 2011 measured association of all 12 subtypes with the
isolated receptor ectodomains [source: PMID:21856167 "we have determined the binding affinities and rate constants of 12 human Alpha-IFN subtypes to isolated interferon receptor chains 1 and 2."]; the abstract gives the ranges but not per-subtype values, so the paper establishes
that IFN-alpha7 was assayed against IFNAR1 and IFNAR2, not its individual constants. Direct
receptor binding by the one-residue variant alpha J was shown on cells
[source: PMID:2941494 "We demonstrate here directly that IFN-alpha J can bind to NK cells and can compete with [125I]IFN-alpha A for binding sites."], and the same study reports that the
affinity is within an order of magnitude of IFN-alpha A on Daudi cells
[source: PMID:2941494 "The relative Kd values for IFN-alpha A and IFN-alpha J are similar when measured with Daudi cells, where both IFN-alphas have potent antiproliferative effects."].
For the subtype itself, binding affinity in a human cell system tracked its biological
output [source: PMID:10638703 "The relative effects with ACHN cells correlated well with their relative binding affinities."].

Potency relative to other subtypes is middling and assay-dependent. In an IFN-inducible
luciferase reporter line IFN-alpha7 sits in the third of four activity groups
[source: PMID:25149396 "Group 3 consists of IFNα4 and IFNα7 with EC50 values of 29.7 ± 4.7 pM and 40 ± 4.3 pM."]; in primary endothelial cells and fibroblasts it is in the high-activity
class [source: PMID:20943413 "the classification of IFN-α subtypes with low (IFN-α1), intermediate (IFN-α2a, -4a, -4b, -5, -16, -21) and high (IFN-α2b, -6, -7, -8, -10, -14) activity"], and
PMID:25149396 explicitly notes the discrepancy with its own ranking. The honest summary is
that the protein is a bona fide IFNAR agonist of intermediate potency whose rank order
varies with cell type.

**No evidence for any non-IFNAR molecular function.** No paper found here reports a second
receptor, a catalytic activity or a non-receptor partner for this subtype.

## Biological process

**Type I interferon-mediated signalling and antiviral defence (core).** Downstream
signalling of the subtype was measured as 2'-5'-oligoadenylate synthetase induction in human
renal carcinoma cells, alongside growth inhibition and virus suppression
[source: PMID:10638703 "We tested their inhibitory effects on cell growth and replication of Semliki Forest virus (SFV) and vesicular stomatitis virus (VSV) and their induction of 2',5'-oligoadenylate synthetase (2', 5'-OAS) in ACHN renal cell carcinoma cells."],
[source: PMID:10638703 "In terms of all three activities, the nine subtypes had similar relative activities, with IFN-alpha10 the most active and IFN-alpha1 the least."]. The strongest
antiviral evidence in a human tissue is the influenza A experiment in human lung explants,
where exogenous IFN-alpha7 suppressed H3N2 replication more strongly than IFN-alpha2
[source: PMID:31826721 "All of these subtypes (α4, α5, α6, α7, α10, α16 and α21) also exhibited antiviral activity, however, the degree of suppression strongly differed between the individual subtypes (Figure 4(B)). Direct comparison with the inhibitory effect of IFN-α2 revealed that subtypes α1, α21 and α8 are less antiviral, while subtypes α6, α17, α10, α14, α7, α4, α5 and α16 displayed higher antiviral activity against H3N2 IAV (Figure 4(C))."].
That is recombinant protein applied to human tissue, so it supports the defence-response and
signalling claims for the protein, and it is the basis for the one NEW row proposed here
(GO:0051607 defense response to virus).

**Natural killer cells: the one place where this subtype is genuinely unusual.** The IBA row
for GO:0002323 is a family-level inference, but the primary literature on this particular
subtype is partly adverse. Recombinant IFN-alpha J was found not to boost NK cytotoxicity at
concentrations up to 10,000 units/ml on a 2 h exposure, while seven other subtypes did
[source: PMID:6589637 "In contrast, recombinant human IFN-alpha J was found to be incapable of augmenting NK activity after exposure of cells for 2 hr to concentrations as high as 10,000 units/ml."], and it blocked boosting by other subtypes
[source: PMID:6589637 "IFN-alpha J appeared to interact with receptors for IFN on NK cells since it was found to interfere with the boosting of NK activity by other species of IFN-alpha."].
The defect was not absolute: longer exposure restored it
[source: PMID:6589637 "This inability of IFN-alpha J to boost NK activity was not complete because, after exposure of cells to a high concentration of IFN-alpha J (10,000 units/ml) for 18 hr, boosting of cytolysis was observed."], and the deficiency is not explained by receptor
occupancy [source: PMID:2941494 "This suggests that the difference in receptor binding on NK cells in terms of equilibrium binding constants does not explain the inactivity of IFN-alpha J relative to IFN-alpha A on NK cells following a 2-h incubation."].

Against that, the one paper on IFN-alpha 7 itself reports the opposite result, and says so in
its title: Platsoucas 1989 found reproducible NK augmentation by IFN-alpha 7, blocked by
anti-IFN-alpha antibody, albeit requiring higher concentrations than alpha 2 or alpha 4
[source: PMID:2817813 "IFN-alpha 7 augmented regularly and reproducibly NK cytotoxicity in 15 of 19 normal donors examined (79%)."], [source: PMID:2817813 "whereas IFN-alpha 7, IFN-alpha 1 and IFN-delta 4 alpha 1 required significantly higher concentrations (3 ng/ml or higher)"],
[source: PMID:2817813 "Sequential treatment of PBMC first with IFN-alpha 7 and then with other interferons did not prevent the augmentation of NK."]. The authors attribute the difference
to the single residue 107 change. A later structure-activity study concluded that NK
stimulation is conformational rather than sequence-local
[source: PMID:2201435 "The observations suggest that the tertiary structure rather than any specific linear sequence of amino acids regulates the ability of the interferons to stimulate natural killer cell activity."].

Reading for the review: the NK row is kept (non-core), because the subtype's own paper
supports augmentation in human PBMC, while the adverse alpha J data are about a
one-residue variant and even there the block is kinetic rather than absolute. The
discrepancy is recorded in `suggested_questions`, and no NEW NK term is proposed.

**Adaptive immunity, T cells, B cells, humoral response.** Nothing subtype-specific was
found for IFNA7 for the GO:0002250 / GO:0002286 / GO:0002312 / GO:0006959 group. The
underlying biology is well established for type I interferon as a class: pDC-derived
IFN-alpha/beta generates plasma blasts [source: PMID:12932356 "Two pDC cytokines act sequentially, with IFN-alphabeta generating non-Ig-secreting plasma blasts and IL-6 inducing their differentiation into Ig-secreting plasma cells."], type I IFN reshapes human Th2 commitment
[source: PMID:20554961 "type I IFN (IFN-alpha/beta) blocked human Th2 development and inhibited cytokine secretion from committed Th2 cells"], and IFN-alpha/beta is required for induction
of NK cytotoxicity in the mouse LCMV system [source: PMID:11987821 "the importance of IFN-alpha/beta for induction of NK cell cytotoxicity"] (rodent in vivo; stated as such). Subtype-level
differences in T-cell responses exist but were measured for other subtypes
[source: PMID:14607926 "In dendritic cells, it was highly induced by IFN-alpha2 and IFN-alpha21 but much less efficiently by IFN-alpha1."]. All four rows are therefore kept as non-core,
class-level inheritance, with no NEW rows.

**Induction of the gene (not a function of the protein).** The IFNA7 promoter is
preferentially activated by IRF-7 rather than IRF-3
[source: PMID:10938111 "the human IFNB, IFNA1, and RANTES promoters were stimulated by IRF-3 coexpression, whereas the IFNA4, IFNA7, and IFNA14 promoters were preferentially induced by IRF-7 only."], and a patient IRF7 E331V allele reduces IFNA7 promoter activation
[source: PMID:31172279 "expression of IRF7 E331V in HEK293 cells demonstrated significantly reduced activation of both IFNA7 and IFNB promoters in a luciferase reporter gene expression assay compared to IRF7 wild type."]. This is regulation of the gene by IRF7; it is evidence that
the gene is virus-inducible, which is what the kept GO:0098586 and GO:0043330 rows record,
and it is emphatically not a molecular function of the secreted protein. The one dsRNA-
specific point worth noting is that this subtype was among those NOT induced during H3N2
infection of human lung explants [source: PMID:31826721 "Next, we also investigated the antiviral potential of the seven remaining subtypes, which were not induced during H3N2 IAV infection."], which weakens any strong induction claim in that tissue and is why GO:0043330
is kept as non-core rather than accepted.

## Row-by-row reading of the GOA file

- **GO:0005125 cytokine activity (IBA)** — ACCEPT, core. A soluble extracellular protein that
  engages IFNAR and changes target-cell behaviour is exactly the term's definition, and the
  subtype's own antiviral, antiproliferative and 2'-5'-OAS data are measurements of that
  activity on human cells.
- **GO:0005132 type I interferon receptor binding (IBA; TAS PMID:2995168)** — ACCEPT on both
  rows, core. Supported for the subtype (Lavoie 2011 measured all 12 subtypes against
  IFNAR1/IFNAR2; binding correlated with activity in ACHN cells) and for the one-residue
  variant alpha J by direct competition binding on cells.
- **GO:0005126 cytokine receptor binding (IEA, InterPro2GO IPR000471)** — TOO_GENERAL. The
  specific child GO:0005132 is asserted on the same gene by two rows. Deliberately not
  MODIFY: this row's own evidence is a family signature, which supports only the general
  term (2026-11-14 maintainer ruling). This diverges from the IFNB1 review in this repo,
  which MODIFYed *both* of its cytokine-receptor-binding rows — the IDA row on PMID:10556041
  (which names ifnar2, so its own evidence plainly reaches the child) **and** the InterPro2GO
  IEA row on the same IPR000471 signature that IFNA7 carries, arguing that IPR000471 is a
  type-I-IFN-specific rather than a generic cytokine signature and filing a WRONG_TERM
  request against the InterPro mapping. (An earlier draft of these notes said the IFNB1
  rows all carried IPI/IDA evidence naming the receptor; that is wrong for its IEA row and
  is corrected here.) Both readings are arguable and the difference is purely about whether
  a family signature counts as this row's own evidence for the child; this review follows the
  maintainer ruling and keeps the row at the general term, flagging the inconsistency across
  the two reviews as a question for the maintainer rather than re-filing the same upstream
  mapping request per subtype.
- **GO:0005576 extracellular region (IBA is_active_in; IEA located_in; TAS PMID:2995168; 14
  Reactome TAS)** — ACCEPT on all 17 rows. The signal peptide is experimentally determined
  (ECO:0000269, PubMed:9425112) and the mature protein was isolated from virus-induced
  leucocyte and lymphoblastoid interferon preparations. `is_active_in` is the right
  qualifier: the protein does its work outside the cell, on IFNAR.
- **GO:0060337 type I interferon-mediated signaling pathway (IBA; NAS PMID:30936491)** —
  ACCEPT on both, core. The gene product initiates this pathway; 2'-5'-OAS induction in
  human cells is a readout of it.
- **GO:0098586 cellular response to virus (NAS PMID:30936491)** — KEEP_AS_NON_CORE. True: the
  gene is virus-inducible (IRF7-driven promoter; the protein is recovered from
  Sendai-virus-induced leucocytes). Non-core because the protein's own activity is receptor
  engagement, not virus sensing.
- **GO:0009615 response to virus (TAS PMID:2995168)** — TOO_GENERAL, since GO:0098586 (kept)
  and the NEW GO:0051607 row are both its descendants.
- **GO:0006952 defense response (IEA, InterPro2GO)** — TOO_GENERAL. It is the direct is_a
  parent of the NEW GO:0051607 row, and is also an ancestor of the accepted GO:0060337
  (checked in QuickGO: GO:0060337 -> GO:0098542/GO:0140546 -> GO:0006952).
- **GO:0007267 cell-cell signaling (TAS PMID:2995168)** — KEEP_AS_NON_CORE, not TOO_GENERAL.
  I checked every other BP term on this gene in QuickGO and none of them is a descendant of
  GO:0007267 (GO:0060337's ancestors run through GO:0019221/GO:0007166 and GO:0007154 cell
  communication, not through GO:0007267), so there is no asserted descendant to make it
  redundant. The claim itself is true of a secreted cytokine.
- **GO:0043330 response to exogenous dsRNA (IBA)** — KEEP_AS_NON_CORE. Induction of IFN-alpha
  genes by dsRNA sensing is well established for the family, and 15 of the human type I IFN
  genes carry this IBA from the same PAINT node, but nothing subtype-specific was found, and
  in the one human tissue experiment that resolves subtypes this one was among those *not*
  induced during influenza infection. Also, the term describes the cell's response to dsRNA,
  in which this gene product is the output rather than a performer.
- **GO:0002250 adaptive immune response, GO:0002286 T cell activation involved in immune
  response, GO:0002312 B cell activation involved in immune response, GO:0002323 natural
  killer cell activation involved in immune response, GO:0006959 humoral immune response
  (all IBA)** — KEEP_AS_NON_CORE. All are real class-level properties of type I interferon,
  but each describes work done by the responding lymphocyte after IFNAR engagement, not work
  done by the ligand, so none belongs in the core set. GO:0002323 additionally carries the
  alpha J/alpha 7 discrepancy discussed above.

No row was removed. Nothing in GOA for this gene is contradicted by the literature; the
corrections are all about granularity (two TOO_GENERAL parents of kept specific terms, one
over-general InterPro2GO molecular-function row) plus one missing specific term.

## NEW row proposed

**GO:0051607 defense response to virus (IDA, PMID:31826721).** Recombinant human IFN-alpha7
applied to human lung explants before H3N2 influenza A infection suppressed viral
replication, more strongly than IFN-alpha2 did. Justification for a descendant of terms
already on the gene: GOA carries only the vague ancestors GO:0009615 (TAS) and GO:0006952
(IEA, from a family signature), with no antiviral term anywhere on the entry, and the
validator forbids NEW only for terms already present under some evidence code — GO:0051607
is not present. Comparator check (QuickGO, by term id, so that a positive can be returned):
IFNA2/P01563 carries GO:0051607 by IDA (PMID:22783022), while P01567 and P01562 carry it
not at all, i.e. the query returns positives and the absence on this subtype is a real gap
rather than a convention. Participation test: the term covers reactions "triggered in
response to the presence of a virus that act to protect the cell or organism", and the
secreted interferon is the trigger of that protection rather than a bystander, which is how
GO annotates the other type I interferons.

## Reactome rows

All 14 cited events have cached summaries and were read. Twelve are steps of IFNAR
signalling or its negative regulation (R-HSA-909718, -909719, -909720, -909722, -909724,
-909726, -909729, -909730, -909732, -997309, -997311, -997314) and two are the expression
events that produce the interferons (R-HSA-994034, R-HSA-9604499). Each supplies only the
extracellular-region location, which is right for this protein. R-HSA-909720 is the event
that actually involves the ligand ("IFN alpha/beta binds to IFNAR2") and its summary is the
most informative about what IFNA7 is doing there; the downstream phosphorylation and
dephosphorylation events reach P01567 only because the IFNA/B ligand set is carried through
the pathway, and the expression events reach it as the gene product being made and secreted.
None of the cached summaries names a ligand accession, so whether Reactome's "IFNA/B" set
resolves to P01567 individually is not readable from the cache; this is recorded in
`reference_review` as UNVERIFIED rather than as a defect, and the 14 rows are kept because
the location they assert is independently established.

## Affinage record audit

The record is narrow but, where checkable, accurate. Its three findings verify against the
cited abstracts: the IRF-7 versus IRF-3 promoter preference and the GAAA half-site result
[source: PMID:10938111 "a single nucleotide substitution in either of the GAAA half-site motifs eliminated IRF-3 binding and transactivation activity but did not affect IRF-7 interaction or transactivation activity"]; the IRF7 E331V reporter result; and the S/MAR affinities
[source: PMID:12515550 "The promoters of the IFNA10 and the IFNA7 genes have a moderate approximately 20% binding affinity to the nuclear matrix; the termination sequences show stronger association (70-80%) under our standardized conditions."].

Three problems, recorded in `references[].reference_review` and as source defects:

1. **Wrong level of description.** Everything in the "mechanistic narrative" is about
   transcriptional and chromatin-level regulation of the *gene*, not about the function of
   the *protein*. Its own Reactome grounding makes this concrete: it lists "R-HSA-74160 Gene
   expression (Transcription)" as a pathway for a secreted cytokine, and otherwise only the
   top-level "R-HSA-168256 Immune System". It asserts no molecular activity, no
   localization, no partners and no complexes, and the entry has a curated
   ComplexPortal complex (CPX-5997, interferon alpha receptor-ligand complex, IFNA7 variant)
   that it does not mention.
2. **Recall gap.** It concludes that "the secreted protein's downstream signaling has not
   been characterized in the available corpus". That is true of its three-paper corpus and
   false of the literature: it misses the protein's identification in leucocyte interferon
   (PMID:9425112), the receptor-binding survey of all 12 subtypes (PMID:21856167), the
   subtype activity series in human cells (PMID:10638703, PMID:25149396, PMID:20943413), the
   human lung explant antiviral data (PMID:31826721), and the whole NK-cell literature on
   this subtype and its alpha J variant (PMID:2817813, PMID:6589637, PMID:2941494).
3. **No GO grounding to import.** Because of (1) and (2) the record contributed nothing to
   the molecular-function or location verdicts here. It is cited in the review for the point
   it does carry honestly: that induction of this particular gene is IRF7-dependent rather
   than IRF3-dependent, which is the evidence behind keeping GO:0098586 and GO:0043330 while
   declining to make either core.

## Open questions

1. Does IFN-alpha7 augment NK cytotoxicity? Platsoucas 1989 says yes for IFN-alpha 7 (79% of
   donors), the Ortaldo/Langer series says no for IFN-alpha J and attributes the block to
   something downstream of receptor occupancy, and the two proteins differ by one residue
   (mature position 107, Lys in alpha J, Glu in alpha 7). The GO:0002323 row is kept on the
   strength of the subtype-matched paper, but a modern repeat would settle it.
2. Should the IFNA7 entry carry a subtype-specific potency statement? Its rank among the 13
   subtypes is inconsistent between a reporter line (third of four groups) and primary human
   endothelial cells and fibroblasts (high-activity class), which GO cannot express but which
   matters to anyone reading "cytokine activity" as if the subtypes were interchangeable.
3. Does the ComplexPortal complex CPX-5997 warrant a protein-containing complex annotation on
   this entry? The entry cross-references it, but GOA carries no complex term for IFNA7.
4. Is the Reactome IFNA/B ligand set meant to resolve to individual subtype accessions? All
   14 Reactome rows on this gene assert the same location, and 12 of them are events in which
   the ligand itself does nothing; a curator decision on set membership would settle them
   together.

---

## Verification pass (second writer)

The first writer was cut off before the YAML was written. Everything above was re-checked
against the cached sources before it was used; all 32 inline quotes in the sections above
verify as verbatim substrings of their cached `publications/PMID_*.md` files. The points
below are what changed, what was added, and what was confirmed.

### Corrections to the sections above

1. **PMID:20943413 did not test IFN-alpha7 for antiviral protection.** The subtype ranking
   that places IFN-alpha7 in the high-activity class is an **ISG-transcript** ranking
   (IFIT1, ISG15, CXCL10, CXCL11, CCL8) in primary human lymphatic and blood endothelial
   cells and fibroblasts [source: PMID:20943413 "Primary human LECs, BECs and fibroblasts isolated from the same donor samples were treated with 100 pg/ml of recombinant"],
   [source: PMID:20943413 "IFN-α2b, -6, -7, -8, -10 and -14 were the most potent inducers of ISG expression with a 4–5-fold higher median level than elicited by IFN-α1."]. The paper's
   influenza-protection experiment used only three subtypes as class representatives
   [source: PMID:20943413 "IFN-α1, -2b and -4b were applied in representation of the established"],
   so it is evidence for signalling by IFN-alpha7, not for antiviral activity of
   IFN-alpha7. The rows are cited accordingly.
2. **The PMID:25149396 EC50 is a human reporter-cell measurement**, which is worth stating
   because it is the one dose-response curve for this subtype: the assay is the HL116
   IFN-inducible firefly luciferase line [source: PMID:25149396 "The bioactivity of each IFNα subtype was evaluated using an HL116 reporter cell line, which contains an IFN-inducible firefly luciferase reporter gene"], i.e. a direct readout of IFNAR-driven transcription by
   purified recombinant IFN-alpha7.
3. **The IFNB1 comparator claim was wrong** and is corrected in the GO:0005126 bullet above.
4. **Mature position 107 was recomputed, not taken on trust.** Mature chain 24..189 of
   P01567; mature residue 107 is precursor residue 130, which is Glu in the SQ block. So
   P01567 is the IFN-alpha7 / J1 form and the Ortaldo/Langer NK papers on "IFN-alpha J"
   are about a protein differing from it at that one position.
5. **WITH/FROM donors were resolved where possible.** The non-MGI seeds are human
   paralogues and relatives: UniProtKB:P01563 = IFNA2_HUMAN (interferon alpha-2),
   UniProtKB:P01574 = IFNB_HUMAN (interferon beta, gene IFNB1), UniProtKB:Q9P0W0 =
   IFNK_HUMAN (interferon kappa), each checked against the EBI proteins API. The six MGI
   ids in the WITH/FROM columns (MGI:107657, 107659, 107662, 107664, 107668, 2448469) could
   **not** be resolved here: MGI and the Alliance host are not reachable from this
   environment and QuickGO returned nothing for them, so no mouse gene symbol is asserted
   anywhere in the review.

### New paper added: PMID:30952679 (human pDC response to EBV)

The one genuinely new piece of evidence found in this pass, and the only subtype-resolved
**human** measurement of virus-driven induction of this gene. Purified human plasmacytoid
dendritic cells were exposed to EBV and IFN-alpha subtype transcripts were measured
[source: PMID:30952679 "IFN-α subtype transcription was characterized in purified pDCs at 1 and 5 hours post-EBV exposure"], [source: PMID:30952679 "At 5 hours, EBV elicited mainly IFN-α1, IFN-α2, IFN-α5, IFN-α7, IFN-α14, and IFN-α17."], [source: PMID:30952679 "Thus, EBV sensing by pDCs results in the preferential production of IFN-α1, IFN-α2, IFN-α5, IFN-α7, IFN-α14, and IFN-α17."].

Two limits on what this shows, both respected in the review:

- It is induction of the **gene** by a virus, in the cell that senses the virus. It is the
  best available support for the NAS `GO:0098586 cellular response to virus` row, and it is
  why that row is kept; it is not evidence of a molecular function of the secreted protein,
  which is why the row stays non-core.
- The subtypes this paper went on to test for inhibiting EBV entry and
  EBV-transformed-B-cell proliferation were **IFN-alpha14 and IFN-alpha17**, not
  IFN-alpha7, so nothing here adds to the antiviral case. That still rests on the human
  lung explant experiment (PMID:31826721).
- EBV is a DNA virus sensed through TLR9 in pDCs, so this paper says nothing about
  `GO:0043330 response to exogenous dsRNA`, which remains without subtype-specific support.

### Re-run checks

- **Ancestry, by QuickGO (is_a + part_of), over every term on the gene plus the proposed
  one.** Only three terms on this gene have an asserted descendant anywhere in the review:
  `GO:0006952` (descendants on the gene: `GO:0060337`, `GO:0002323`, and the new
  `GO:0051607`), `GO:0009615` (`GO:0098586`, `GO:0051607`) and `GO:0005126`
  (`GO:0005132`). Those three, and only those three, are `TOO_GENERAL`. `GO:0007267`
  cell-cell signaling has **no** asserted descendant on this gene — checked, not assumed —
  so it is `KEEP_AS_NON_CORE`, not `TOO_GENERAL`. None of the 16 ids checked is obsolete.
- **Comparator check for the NEW row, re-run by term id so a positive can come back.**
  `GO:0051607` has 824 human annotations in total, and among the type I interferons
  IFNA2 (P01563) carries it by IDA from PMID:22783022 and IFNB1 (P01574) by ISS and TAS;
  P01567, P01562, P05014 and P01568 carry it not at all. The query therefore returns
  positives, and the gap on this subtype is a gap and not a convention: the paradigm
  ligand in exactly the same role carries the term.
- **PMID:2995168 and the receptor-binding TAS.** The cached record is abstract-only and the
  abstract reports purification, specific activity and antiviral activity on a panel of
  cell cultures — it reports no binding assay. The ProtInc TAS row for
  `GO:0005132` presumably rests on an author statement in the full text (Dev. Biol. Stand.
  60:111-122, 1985, not obtainable here). The row is accepted on the subtype's independent
  binding evidence, and a `full_text_request` is attached to that row so whoever can get the
  1985 volume can check the statement. No source defect is filed: per the repository's
  rule, a TAS faulted only because the abstract does not assay the process is a query, not
  a confirmed mis-citation.
- **Reactome.** All 14 cached summaries were read in this pass and each row now quotes its
  own event. Two of the 14 (R-HSA-994034, R-HSA-9604499) state in terms that the
  interferons "are secreted", which is the cleanest curated support for the location the
  rows assert; R-HSA-909720 and R-HSA-909724 are the two events the ligand itself acts in.
  None of the cached summaries lists participant accessions, so whether Reactome's IFNA/B
  set resolves to P01567 individually still cannot be read from the cache.
- **Literature re-sweep for anything newer.** Europe PMC searches for IFNA7 2018-2026, for
  the quoted subtype spellings, and for subtype-resolved antiviral work returned no further
  primary paper on this protein's function; the hits are transcriptomic signature papers
  in which IFNA7 appears only as a probe. PANTHER and reactome.org remain unreachable, so
  no `IFNA7-phylo.yaml` exists and no IBA row is overruled.

## Independent review fixes

An independent reviewer went over `IFNA7-ai-review.yaml` and raised ten points; all were
applied. Where a statement in the sections above now contradicts this section, **this
section supersedes it**.

1. **Affinage source defect filed against the wrong resource.** The `source_defects` entry
   on the Affinage record carried `resource: NCBI`. The schema has an `AFFINAGE` value for
   exactly this case (an Affinage synthesis defect, with `record` the record URL and `slot`
   the field within it), used by `genes/human/PSPN`. Changed to `resource: AFFINAGE` on
   both defect entries.

2. **The alpha-J / alpha-7 identity claim was overstated; superseded.** The sections above
   (and the "What the gene product is" paragraph in particular) state that P01567 "is the
   IFN-alpha 7 / J1 form, not alpha J" and that the adverse Ortaldo/Langer NK results are
   therefore about a *different* protein. That reading goes beyond the source. PMID:2817813's
   abstract says only "at position 107" and does not state whether the numbering is of the
   mature chain or of the precursor. Read as mature numbering, P01567 has Glu there
   (precursor residue 130), matching IFN-alpha 7; read as precursor numbering, P01567
   residue 107 is **Lys**, which would match IFN-alpha J instead. Checked directly against
   the SQ block of `IFNA7-uniprot.txt`. Furthermore the UniProt entry carries
   `AltName: Full=Interferon alpha-J` and `AltName: Full=Interferon alpha-J1` on P01567
   itself (lines 6-11), so alpha-J is best described as a one-residue allelic or clonal
   variant of this same gene product, not a separate protein. The review now says mature
   numbering is the reviewer's reading, records the precursor-107 = Lys alternative, and
   cites the DE AltNames; the hedge is mirrored in the description, in the reference reviews
   for PMID:2817813, PMID:2941494, PMID:8910771 and PMID:6589637, in the `GO:0002323` and
   `GO:0005132` reasons, in the core function, and in the suggested question and experiment.
   The `GO:0002323` verdict stays `KEEP_AS_NON_CORE`: the subtype-matched positive result
   (PMID:2817813) and a conflicting negative result on a near-identical form (PMID:6589637,
   itself kinetic rather than absolute) is exactly the "true for the class, unresolved for
   this entry" case that non-core records.

3. **Description attributed natural interferon to recombinant protein.** PMID:10638703
   separated its nine subtypes **from purified human lymphoblastoid interferon**; they were
   not recombinant. The description now reads "IFN-alpha7 separated from purified human
   lymphoblastoid interferon inhibits growth and the replication of Semliki Forest and
   vesicular stomatitis virus in human renal carcinoma cells, while purified recombinant
   IFN-alpha7 induces interferon-stimulated genes ...". The recombinant attributions that
   remain (PMID:25149396, PMID:20943413, PMID:31826721, PMID:2817813, PMID:6589637) were
   each re-checked against their cached files and are correct.

4. **Three Affinage problems described, one recorded.** The `review_notes` said three
   defects "were found and are recorded below" while only one `source_defects` entry
   existed. A second entry is now filed for the omission of Complex Portal CPX-5997
   (`slot: complexes`, `ADD`, quoting the `DR   ComplexPortal; CPX-5997; ...` line of
   `IFNA7-uniprot.txt`), and the wrong-level-of-description problem is folded into the
   existing molecular_activity defect; the prose now says which problem is recorded where.
   This supersedes the "Affinage record audit" section's claim that all three are filed as
   separate source defects.

5. **GO:0005126 ancestry path was backwards; superseded.** The `GO:0005132` TOO_GENERAL
   reason said GO:0005132 is a descendant of GO:0005126 "via GO:0005102". Re-checked in
   QuickGO: GO:0005132 **is_a** GO:0005126 directly, and GO:0005126 in turn is_a GO:0005102
   signaling receptor binding. Reworded accordingly. The TOO_GENERAL verdict is unaffected -
   a direct is_a child is if anything a stronger entailment.

6. **PMID:21856167 names no subtypes in its abstract.** The cached record is abstract-only
   and says "12 human Alpha-IFN subtypes" without listing them; IFN-alpha7's inclusion rests
   on the paper's title, "Binding and activity of all human alpha interferon subtypes". The
   finding statement, the reference review, the `GO:0005132` reason, the core function and
   the suggested experiment now say so. No `full_text_request` was added, because the
   per-subtype tables are in the full text and the title claim is not in doubt; a reviewer
   who wants the constants themselves is already served by the existing note that only
   ranges are published.

7. **GO:0043330 reason contradicted itself.** "the one human measurement of subtype-resolved
   virus induction available here used Epstein-Barr virus" was followed immediately by the
   lung-explant measurement, which is a second one. Reworded to "the only human measurement
   showing virus induction of this subtype used Epstein-Barr virus".

8. **PMID:30936491 section type.** The quote used on `GO:0060337` and `GO:0098586` is from
   the Figure 1 legend of a review, not from a results section. Both occurrences are now
   `reference_section_type: LITERATURE_REVIEW` (the finding in `references[]` too).

9. **GO:0098586 cited the Affinage synthesis for a primary result.** The IRF7-versus-IRF3
   point is stated by PMID:10938111 itself and quoted from it elsewhere in the file; the row
   now carries that primary quote. The Affinage citation is kept **alongside** it rather
   than dropped, both because it is an honest citation of the one point that record carries
   and because dropping the last Affinage citation brings back the validator's
   "No annotations reference available deep research files" warning.

10. **GO:0002286 supported_by carried a caveat as support.** PMID:14607926's IP-10 result is
    about IFN-alpha2 and IFN-alpha21 in dendritic cells and says nothing about IFN-alpha7, so
    it argues the caveat, not the row. Removed from `supported_by` and stated in the reason
    prose instead, with the PMID named.

Also fixed while checking: the `GO:0005576` row's UniProt `supporting_text` was
`SIGNAL 1..23 /evidence="ECO:0000269|PubMed:9425112"`, which is not a verbatim substring of
`IFNA7-uniprot.txt` (the feature and its evidence line are separate `FT` lines). Replaced
with the verbatim `SIGNAL          1..23`; the evidence tag is still quoted in the reason
prose. All other `supporting_text` values in the file were re-checked programmatically
against their cached sources and verify as verbatim substrings.

Reactome: all 14 cited events have cached files under `reactome/`, all were read, each row
quotes or paraphrases its own cached summary, and no "could not be read" claim remains. The
statement that the cached summaries list no participant accessions (so set membership of
P01567 cannot be settled locally) was re-verified and stands.
