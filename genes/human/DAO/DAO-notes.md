# DAO review notes

## Core function

DAO encodes the human D-amino-acid oxidase, a peroxisomal FAD flavoprotein that
oxidatively deaminates neutral D-amino acids to the corresponding 2-oxo acids,
ammonium and hydrogen peroxide. Its best-supported physiological substrates in
this review are D-serine and D-alanine; the broad EC=1.4.3.3 UniProt catalytic
activity and many primary structural/enzymology papers support the generic
D-amino-acid oxidase activity.

The curated UniProt record explicitly describes broad D-amino-acid oxidative
deamination, D-serine turnover in the brain, the D-DOPA side reaction, and the
intestinal/microbicidal hydrogen-peroxide context. Those statements support
keeping D-serine and D-alanine catabolism as core, the D-DOPA-derived dopamine
row as real but secondary, and the mouse-propagated digestion and bactericidal
rows as non-core rather than as core human functions.

## Locations

Human DAO is a peroxisomal matrix enzyme with a transient cytosolic pool before
peroxisomal import. UniProt also records secreted intestinal DAO and a
by-similarity presynaptic active-zone pool; both are peripheral to the reviewed
core peroxisomal oxidase function. PMID:21679769 places newly synthesized DAO in
the cytosol before import and reports its interaction with pLG72/DAOA at the
external mitochondrial membrane, so the mitochondrial outer membrane row is kept
as a regulatory localization, not as the core activity site.

## Over-annotations

- GO:0043799 glycine oxidase activity is experimentally measurable but much too
  inefficient to represent an evolved physiological activity of human DAO.
  PMID:29326945 states that human DAO can oxidize glycine but that its apparent
  Km is about 1000-fold above physiological glycine, hindering real glycine
  degradation.
- GO:0006562 L-proline catabolic process is the wrong enantiomer: the UniProt
  catalytic activity and human DAO enzymology support D-proline oxidation, not
  L-proline catabolism.
- GO:0070179 D-serine biosynthetic process reverses the cited result.
  PMID:21679769 reports pLG72-dependent inactivation of newly synthesized DAO as
  protection against D-serine depletion, i.e. DAO is catabolic for D-serine.
- GO:0008718 D-amino-acid dehydrogenase activity is an Ensembl transfer from
  mouse that uses a different electron-acceptor chemistry; human DAO is an
  O2-dependent oxidase.
