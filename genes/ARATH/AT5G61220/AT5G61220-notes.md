# At5g61220 / ISD11 (A0A1P8BB33) — curation notes

## Why this gene was picked up

The whole-proteome module check reported the mitochondrial iron-sulfur cluster
assembly module as unsatisfied for Arabidopsis, with the ISD11 step unsupported. The
step is in fact filled: the gene exists, is annotated only by InterPro mappings and a
localization prediction, and carries an ND root molecular-function row, even though
the Arabidopsis protein has been characterized biochemically.

## What the protein is

An 87-residue LYR-domain protein, essentially the domain alone (Pfam PF05347 over
residues 6-61), with InterPro assigning the LYRM4-specific entry IPR045297. The
Arabidopsis protein was purified and shown to activate the cysteine desulfurase
[source: PMID:32917022 "We found that the small mitochondrial chaperone, AtISD11, and AtFH are positive regulators for AtNFS1 activity in Arabidopsis."],
with the measurement made at equimolar ratios
[source: PMID:32917022 "However, found that AtNFS1 activity shows a greater activity increase in the presence of AtFH, AtISD11, or AtFH/AtISD11 (1:1:1 molar ratio)."],
and the three proteins interact physically
[source: PMID:32917022 "Using pull-down assays, we found that these three proteins physically interact"].
A recent review names the locus and adds the yeast complementation result
[source: PMID:40654039 "In Arabidopsis, ISD11 was confirmed to interact with the FXN homolog (FH) and NFS1 through in vitro pull-down assays, with NFS1 activity increased in the presence of ISD11 and FH"],
and a 2026 paper extends the same subcomplex to heme synthesis
[source: PMID:42966307 "thaliana, specifically focusing on the NFS1-ISD11-FH subcomplex."].

## Decisions

- The ND row is REMOVEd with `nd_case: STALE`. Literature on this gene product in
  this species now exists and identifies a molecular function, which is exactly the
  condition under which an ND is stale rather than sound. IBA or IEA rows would not
  have made it stale; a paper does.
- Two NEW rows replace it: `GO:0008047` enzyme activator activity (IDA, from the
  kinetics) and `GO:1990221` L-cysteine desulfurase complex (IPI, from the
  pull-downs). The comparator check is positive for both, since yeast Isd11 (Q6Q560)
  and human LYRM4 (Q9HD34) carry molecular adaptor activity by IDA and the complex
  term by IPI or IBA; human frataxin carries `GO:0008047` itself by IDA. Molecular
  adaptor activity would also fit the family, but what was measured in Arabidopsis is
  activation, so that is what the row asserts.
- The mitochondrion rows (IEA from the LYR domain, ISM from AtSubP) are ACCEPTed. For
  a synthesis row the question is what it rests on, and here the family, the assayed
  partners and the rescue of a yeast deletion strain all agree.
- `GO:0009536` plastid (HDA) is marked as an over-annotation, because the cited survey
  bins proteins into categories that merge the two organelles
  [source: PMID:28887381 "endomembrane system (Golgi, endoplasmic reticulum, plasma membrane, nucleus, peroxisome), plastid/mitochondria, or cytosolic/secreted"].
  A PROBABLE source defect with a candidate correction to mitochondrion is filed as a
  CHECK. Plants do have a plastid sulfur-mobilization system, so a plastid pool is not
  excluded; it is simply not what this survey shows.

## Naming

UniProt carries the entry with the gene name MAF19.16, a BAC-clone label. The
literature calls it ISD11 and names the locus
[source: PMID:40654039 "ISD11 (At5g61220)"],
but there is no confirmed TAIR symbol, so the review uses the AGI locus AT5G61220 as
the gene symbol, matching the folder. The companion human review is
`genes/human/LYRM4`.

## Process notes

- `just deep-research ARATH AT5G61220 --provider falcon` failed with a 403 from the
  Edison/FutureHouse endpoint; no report file was written, so there is no provider
  deep-research file for this gene.
- PMID:32917022, PMID:40654039 and PMID:28887381 are cached with full text;
  PMID:42966307 is abstract-only, and nothing in this review depends on more than its
  abstract.
- The gene has no published mutant, which is recorded as a knowledge gap along with
  the unresolved question of whether the plant complex contains an acyl carrier
  protein as the human heterodecamer does.
