# CANAR GWT1 notes

## Scope

The review was seeded with `just fetch-gene CANAR A0A2H1A692 --alias GWT1`.
GOA has eight electronic rows for this protein: TreeGrafter/PANTHER rows for
endoplasmic reticulum, glucosaminyl-phosphatidylinositol O-acyltransferase
activity, GPI anchor biosynthesis, and protein localization to the plasma
membrane; a UniProtKB-SubCell row for endoplasmic reticulum membrane; an ARBA row
for the GPI anchor metabolic-process parent; and InterPro2GO rows for membrane
and acyltransferase activity.

Candida auris is absent from the current PAINT leaf-GAF inventory, so there are
no GO_REF:0000033 IBA rows to review for this gene. `just paint-losses CANAR
GWT1` reports that UniProt A0A2H1A692 is not a leaf of the cached PTHR20661 tree,
so IRD/IKR losses cannot be assessed on this lineage.

## Literature

- Umemura et al. used S. cerevisiae gwt1 and Deltagwt1 mutants to show that GWT1
  is required for formation of GlcN-(acyl)PI from GlcN-PI during GPI-anchor
  synthesis [source: PMID:12714589 "GWT1 is required for acylation of inositol during the GPI synthetic pathway"].
- Watanabe et al. showed that E1210 inhibited C. albicans and A. fumigatus Gwt1
  inositol-acylation activity while sparing human Pig-Wp at the tested
  concentrations [source: PMID:22143530 "E1210 inhibited the inositol acylation activity of C. albicans Gwt1p and A. fumigatus Gwt1p"].
- McLellan et al. identified gepinacin as a selective fungal Gwt1 inhibitor and
  used the compound to show that disrupting GPI-anchor synthesis causes ER stress
  and unmasks cell-wall beta-glucan in C. albicans [source: PMID:22724584 "selectively inhibits Gwt1, a critical acyltransferase required for the biosynthesis of fungal GPI anchors"].
- Hager et al. tested APX001A/manogepix against 16 C. auris clinical isolates and
  APX001/fosmanogepix in an immunocompromised mouse model of disseminated C.
  auris infection [source: PMID:29311065 "APX001A demonstrated significantly lower MIC50 and MIC90 values"].
- Kapoor et al. found that serial broth passage produced at most two-fold
  manogepix MIC shifts in C. auris and connected a conserved Gwt1 valine to
  reduced manogepix susceptibility in C. glabrata, C. albicans, and S. cerevisiae
  Gwt1 proteins [source: PMID:31611349 "all demonstrated reduced susceptibility to MGX versus control strains"].
- Hirayama et al. selected a stable C. auris isolate with elevated manogepix MIC
  and used reciprocal CRISPR-Cas9 editing to show that GWT1 A397T modestly
  reduced manogepix susceptibility, TAC1B F214I had a larger effect, and the
  combined substitutions had the largest effect [source: PMID:42678188 "GWT1 A397T, TAC1B F214I, and the combined substitutions increased the MIC"].

## Review decisions

- Keep the exact `GO:0032216` GPI glucosaminyl-phosphatidylinositol
  O-acyltransferase molecular function.
- Keep `GO:0006506` GPI anchor biosynthetic process as the pathway context for
  the ER precursor-acylation reaction.
- Keep both ER and ER membrane. The ER root is informative under the organelle
  policy, and ER membrane is supported by the C. auris transmembrane prediction
  plus the conserved reaction.
- Mark generic `membrane` as too general because ER membrane is retained.
- Modify `GPI anchor metabolic process` to the exact biosynthetic branch.
- Modify generic `acyltransferase activity` to the exact GWT1/PIGW activity.
- Mark `protein localization to plasma membrane` as over-annotated: the row
  describes a downstream outcome for GPI-anchored client proteins rather than the
  immediate GWT1 reaction, and the conserved core pathway is already captured by
  GPI anchor biosynthetic process.
- Do not add a drug-resistance GO term. Manogepix and fosmanogepix evidence
  confirms GWT1 as the drug target, but the wild-type protein's evolved molecular
  function is ER GPI-precursor acylation.
