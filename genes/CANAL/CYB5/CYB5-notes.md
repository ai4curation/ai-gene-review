# CYB5 notes

## Literature and PAINT

- `CYB5` (`A0A1D8PQP7`, CGD `CAL0000192012`) is the *Candida albicans*
  `PTHR19359:SF150` member and is itself one of the CGD seeds for the fungal
  `PANTHER:PTN000451736` sterol-biosynthesis PAINT node.
- Rogers et al. disrupted *C. albicans* `CYB5` and recovered viable mutants with
  low ergosterol and increased azole/terbinafine sensitivity, supporting the
  CGD `IMP` `GO:0006696 ergosterol biosynthetic process` and `GO:0009055
  electron transfer activity` rows rather than a pleiotropic membrane effect
  [source: PMID:15328107 "low ergosterol levels"].
- The root CGD `GO:0005575` ND row remains a true gap. UniProt and PAINT both
  infer that CYB5 is at the endoplasmic reticulum membrane, but I did not find a
  C. albicans CYB5 paper with direct localization or topology data.

## Newer Searches

- PubMed/web searches for *Candida* `CYB5` and PTHR19359 found a 2026 full-text
  paper on *N. glabratus* CYB5 [PMID:41891695], which I used for the
  `CANGA/CAGL0L03828g` review. I did not find post-2004 *C. albicans* papers
  with direct CYB5 biochemical or genetic data beyond the Rogers et al. sterol
  phenotype.

## Update (2026-12-07): the topology half is settled; the compartment half is sharpened, not closed

The OpenScientist run for the topology gap
(`CYB5-hypotheses/kgap-cyb5-topology/openscientist.md`) completed today, after the local sequence
analysis (`CYB5-bioinformatics/RESULTS.md`) had been written in its place. It goes further on both
halves of the question.

**Topology.** The local analysis could not decide whether the C-terminal segment crosses the
bilayer or forms a hairpin, because the flanking charges are weak and nearly balanced. The run
decides it on segment length instead, using a scale-free boundary criterion rather than a
Kyte-Doolittle threshold: the anchor is 18 uncharged, non-polar residues, which spans once and
cannot form a hairpin
[source: file:CANAL/CYB5/CYB5-hypotheses/kgap-cyb5-topology/openscientist.md "The C-terminal segment is an 18-residue anchor long enough to span the bilayer once, with no capacity for a hairpin"]. It also
takes the charge argument off the table properly: the family-specific Borgese tail-charge rule is
real in mammalian cytochrome b5 but inverts in fungi
[source: file:CANAL/CYB5/CYB5-hypotheses/kgap-cyb5-topology/openscientist.md "The family-specific Borgese charge rule is real in mammals and inverts in fungi"], so the local form of the positive-inside
rule points the wrong way here.

**Compartment.** Still unmeasured, but now with an account of why nothing available settles it.

- No sequence rule separates ER from mitochondrial outer membrane for this family with useful
  power; those tested place this protein at the decision boundary while misclassifying proteins
  whose localisation is known.
- Three named proteomics endpoints return no peptide for A0A1D8PQP7, and no C. albicans ER or
  microsomal fractionation proteome appears to have been published at all. That is a retrieval
  result, not a biological negative, and it is now cited as the literature search behind the
  accepted ND row.
- The co-localisation argument does not close: none of the ten proteins of the sterol
  electron-transfer module has an experimental ER annotation in this organism
  [source: file:CANAL/CYB5/CYB5-hypotheses/kgap-cyb5-topology/openscientist.md "functional genetics also fails to close: none of the ten proteins in the sterol electron-transfer"].

**The correction that matters for curation.** PANTHER subfamily membership, S. cerevisiae orthology
and sequence analysis are not three independent lines of support for the ER membrane term; they are
one inference checked three ways, and the sequence line does not discriminate the compartment at
all. The GO:0005789 row's `reason` previously cited the curated TRANSMEM alongside the PAINT
transfer, which read as a second line; it now says that TRANSMEM supports only the single-pass
anchor. The row stays ACCEPT at inferred strength and is not upgraded.

The mitochondrial outer membrane is **not** positively excluded. The composition benchmark scores
the anchor at P(MOM) = 0.50, and ER and MOM are known to compete for the same tail-anchored
cytochrome b5 polypeptide [PMID:11514630]. It is recorded as an untested alternative with no
supporting evidence, not a refuted one.

Declined from the run: the optional `GO:0031227` intrinsic component of ER membrane addition. It
would restate the single-pass anchor at the same inferred strength without adding a measured
claim. `RESULTS.md` is left unedited as a dated record that other files quote.
