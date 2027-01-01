# ABHD17A (Q96GS6) review notes

Reviewed 2026-12-23 in the inflammasome batch as the depalmitoylase arm: ABHD17A reverses ZDHHC5-mediated NLRP3
palmitoylation. No provider deep-research file was present; PANTHER was unreachable, so there is no `ABHD17A-phylo.yaml`
and no PAINT node placement is asserted.

## What the gene is

A serine hydrolase (triad Ser-190/Asp-255/His-284, EC 3.1.2.22) of the ABHD17 family, the first protein depalmitoylases
found beyond APT1/APT2 [PMID:26701913]. Its own N-terminal cysteine cluster is palmitoylated, anchoring it to the
cytoplasmic face of the plasma membrane and of Rab5/Rab11 endosomes
[source: PMID:26701913 "We found ABHD17A localized to the plasma membrane and to Rab5- and Rab11-positive endosomes"]; both
catalysis and that anchoring are needed, since neither the catalytically dead nor the cytosolic mutant depalmitoylates
N-Ras or PSD-95. Substrates: N-Ras, PSD-95/DLG4, MAP6 (rodent, by similarity) and NLRP3
[source: PMID:38092000 "ABHD17A depalmitoylates NLRP3, and one human-heritable disease-associated mutation in NLRP3 was found to be associated with defective ABHD17A binding and hyper-palmitoylation."].

## Obsolete term handling

Rows 0 and 1 carry `GO:0002084` **obsolete** protein depalmitoylation (IGI with ABHD17B/C, and IMP, both from
PMID:26701913). QuickGO (checked 2026-12-23) reports the term obsolete with no `replaced_by` and the comment: "The reason
for obsoletion is that this term represents a molecular function, not a biological process. Consider instead annotating
to the molecular function 'palmitoyl-(protein) hydrolase activity' (GO:0008474)." There is no live process term for
protein depalmitoylation (`GO:0098734` is obsolete too; `GO:1990697` is depalmitoleylation, a different acyl group). Both
rows are therefore **MODIFY** to `GO:0008474`, which this gene already carries on four rows, all ACCEPTed — the
replacement is a claim the review accepts, as the decomposition check requires.

## Other judgements

- **Three bare `GO:0005515` rows removed** with partners named: mouse Hoxa1 (PMID:23088713) and HPGDS twice
  (PMID:25416956, PMID:31515488).
- **Plasma membrane, endosome membrane and hydrolase activity ACCEPTED** on every row, including the three IBA rows
  (PTN000957814), which agree with the direct human evidence; human ABHD17A is itself among the seeds.
- **Neuronal rows (postsynaptic density and its membrane, dendritic spine, recycling and postsynaptic recycling endosome
  membrane, glutamatergic synapse, regulation of postsynapse organization) kept as non-core**: PSD-95 is a real substrate,
  but these rows are rat/mouse transfers and PANTHER could not be consulted for the two IBA rows.
- **`GO:1902817` (microtubule) and `GO:1905668` (endosome localisation) kept as non-core**, the first resting on the
  by-similarity MAP6 claim, the second restating the N-Ras relocalisation result as a process.
- **Four rows left UNDECIDED**: `GO:0031339` negative regulation of vesicle fusion (IEA + ISS) and `GO:0043417` negative
  regulation of skeletal muscle tissue regeneration (IEA + ISS). Their donors are mouse annotations that no publication in
  this folder and no UniProt statement cites, so the underlying experiments could not be read; both outcomes are also far
  downstream of a thioesterase activity. Neither was removed, per the rule against overruling transfers whose source is
  invisible to the review.
- **`GO:0016020` membrane (2 rows) TOO_GENERAL** against the accepted plasma-membrane and endosome-membrane rows.

## Cross-references

`Reactome:R-HSA-9647994` ("RAS proteins are depalmitoylated") was cached and its title filled in; `R-HSA-9647991` is not
in the cache, so its placeholder title was left alone rather than guessed.
