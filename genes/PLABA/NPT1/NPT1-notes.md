# PLABA NPT1 notes

## Summary

NPT1 / `PBANKA_0208300` encodes the *P. berghei* cationic amino acid
transporter `A0A509AE54` / `AT8_PLABA`, also called PbApiAT8 or PbNPT1.
UniProtKB curates it as a 12-pass SLC43A-family cell-membrane transporter whose
experimentally tested substrates are L-arginine, L-lysine, and, to a lesser
extent, L-histidine and ornithine.

Boisson et al. first found that `npt1` disruption severely compromised
gametocyte production and left the few gametocytes that were produced unable to
differentiate into fertile gametes [PMID:21752110]. The cached AIGR record for
that paper is abstract-only, so this review quotes only the abstract and relies
on UniProtKB's curated `CC:SUBCELLULAR LOCATION` statement for the
PMID:21752110-backed cell-membrane localization.

Rajendran et al. then showed that PbNPT1 is the cationic amino acid transporter
behind that gametocyte phenotype. HA-tagged PbNPT1 expressed in *Xenopus*
oocytes transported radiolabeled L-arginine and L-lysine, with apparent Km
values of 41 uM and 130 uM respectively. A reconstructed `npt1` knockout in
*P. berghei* cut arginine and lysine uptake by isolated parasites to about
12-13% of wild-type uptake, without decreasing 2-deoxyglucose uptake
[PMID:28205520].

The existing GOA rows cover the core function directly. The plasma-membrane
rows capture the expected surface location for the parasite import route, and
the four molecular-function and biological-process rows capture the measured
L-arginine and L-lysine transmembrane transporter activities and import across
the plasma membrane. The lesser L-histidine and ornithine activities were not
added in this pass because the direct oocyte uptake assays and the parasite
knockout assay most strongly support arginine and lysine.

## PANTHER and PAINT

The cached 2026_04 Swiss-Prot record maps `A0A509AE54` to PANTHER family
`PTHR20772` and subfamily `PTHR20772:SF2`, but `just paint-losses PLABA NPT1`
reported:

> PTHR20772: A0A509AE54 is not a leaf of this tree; losses not checked.
> No IRD or IKR loss on this gene's lineage.

There is therefore a family cross-reference that could be curated by PAINT, but
no current PAINT terminal for PLABA NPT1 to receive IBA annotations. A candidate
PAINT follow-up is to add the apicomplexan NPT1/ApiAT8 members to the
PTHR20772 tree, or otherwise split the apicomplexan NPT clade where needed, and
place cationic amino acid transporter activity plus parasite cell-membrane
localization on the experimentally characterized PbNPT1/TgNPT1 branch. As with
other *P. berghei* genes, terminal IBAs would also require adding `PLABA` to the
PAINT export set described in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`.

## Deep Research

`just deep-research-falcon PLABA NPT1 --fallback perplexity-lite` failed because
neither Falcon nor the Perplexity fallback provider was available in this
checkout. This review used the fetched Swiss-Prot entry, the cached
abstract-only PMID:21752110 record and the cached full text of PMID:28205520.
