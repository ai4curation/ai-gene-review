# YWP1 manual curation notes

## Evidence triage

`just fetch-gene CANAL YWP1` seeded the current CGD and UniProt GOA rows for
the Q59Y31 Swiss-Prot record: one molecular-function ND row, ten cell-wall or
extracellular-region rows, two extracellular-vesicle rows, two host-adhesion
rows, and two biofilm rows. The UniProt flat file has Pfam flocculin type-3
repeat matches but no `DR   PANTHER` entry, so there are no PAINT IBA rows to
evaluate for this C. albicans review.

No direct molecular-function assay was found in the YWP1 GOA seed, the UniProt
record, the cached Granger et al. 2005 and 2012 primary papers, or a PubMed
title/abstract search for `(YWP1 OR Pga24 OR "Yeast wall protein 1" OR
CaO19.3618 OR CaO19.11101 OR Q59Y31) AND "Candida albicans"` on 2026-12-07,
which returned 31 YWP1/Pga24 title-or-abstract records.

## Decisions

Granger et al. 2005 is the primary characterization paper for Ywp1. Its
abstract reports the expected secretory/GPI precursor architecture, Ywp1
covalent linkage to the glucan wall matrix in yeast cultures, release of Ywp1
into the medium near stationary phase, and increased adhesiveness and biofilm
formation in Ywp1-deficient blastoconidia.

Granger 2012 follows the anti-adhesive mechanism. Its abstract confirms that
Ywp1 is a prominent GPI-anchored glycoprotein of the C. albicans yeast cell
wall, that cells lacking Ywp1 are more adhesive and make thicker biofilms, and
that forcing YWP1 expression in hyphae transfers the anti-adhesive effect to an
otherwise adhesive morphotype. Together these papers support negative
regulation of adhesion and biofilm formation by wall-resident Ywp1, not a
positive direct adhesin activity.

Tian et al. 2013 was one of the PubMed title/abstract search hits and is cited
by UniProt as ECO:0000269 support for Ywp1's anti-adhesive function and BDSF
induction. Its abstract reports that BDSF inhibited C. albicans adherence to
polystyrene and urinary catheters while increasing YWP1 expression in treated
yeasts, but it does not identify a direct Ywp1 molecular activity.

The broad `extracellular region` rows are true but peripheral. The mature
protein is abundant in the yeast cell wall, and both stationary-phase release
and secretome proteomics show a soluble pool. Extracellular-region and
extracellular-vesicle detections should therefore be retained as non-core
locations rather than used as the site of the anti-adhesive wall function.

The `hyphal cell wall` row from Castillo et al. 2008 is probably trace or
mixed-culture detection from the mycelial wall fraction. Later quantitative
hyphal-induction proteomics showed that Ywp1 levels fall strongly after hyphal
induction, and Granger 2012 states in the abstract that Ywp1 is absent from
filamentous forms, so hyphal wall is over-specific for the Ywp1 location.

Zeng et al. 2023 overexpressed YWP1 in a qcr7 mitochondrial complex-III mutant
background and partially rescued the qcr7 biofilm phenotype. That genetic
interaction is credible as a secondary, context-specific biofilm contribution,
but it does not overturn the native ywp1/ywp1 and forced-expression evidence
that the wall protein's primary role is anti-adhesive in yeast cells.
