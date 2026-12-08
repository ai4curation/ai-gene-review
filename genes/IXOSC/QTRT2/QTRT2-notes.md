# QTRT2 curation notes

## Setup

- `just fetch-gene IXOSC B7Q5K1 --uniprot-id B7Q5K1 --alias QTRT2` created the
  QTRT2 seed review, GOA and UniProt files.
- The Perplexity deep-research provider was unavailable in this environment
  (`Provider 'perplexity' not available. Available: claude_code`), so this note
  records the manual literature review rather than a provider artifact.
- `just paint-losses IXOSC QTRT2` reported no IRD or IKR loss on the B7Q5K1
  lineage.
- `just phylo IXOSC QTRT2` could not run because
  `.cache/panther_release/PANTHER19.0.sqlite` is absent in this worktree; the
  current GOA seed has no IBA rows.

## Literature summary

B7Q5K1 is a reviewed *Ixodes scapularis* member of the QTRT2 subfamily
(HAMAP MF_03043, InterPro QTRTD1 IPR028592 and PANTHER PTHR46064:SF1). The
entry has no *Ixodes*-specific publications; its function, cofactor, subunit and
cytoplasm comments are inferred from HAMAP.

The primary human biochemical study established that QTRT1 and QTRTD1/QTRT2
form the human eukaryotic TGT heterodimer. hQTRTD1 copurified with His-tagged
hQTRT1, crosslinking, mass spectrometry and size-exclusion chromatography were
consistent with a heterodimer, and human transglycosylase activity was observed
only when QTRT1 and QTRTD1 were co-expressed and copurified
[PMID:20354154].

The human heterodimer structure paper crystallized human TGT in complex with a
25-mer stem-loop RNA. Its abstract reports UV-crosslinking and mutagenesis
evidence that the catalytically inactive QTRT2 subunit has a betaE-betaF sheet
acting as an additional RNA-binding motif, which supports curating QTRT2 as an
enzyme-substrate adaptor rather than as the catalytic transglycosylase
[PMID:34241577].

The original mouse study found functional cooperativity between mouse TGT/QTRT1
and QTRTD1/QTRT2 and reported that the predominant adult Qv1 splice form was
stably associated with mitochondria, possibly recruiting TGT weakly to the outer
mitochondrial membrane [PMID:19414587]. Mouse QTRT2/B8ZXI1 carries a curated
cytoplasmic-side-of-mitochondrial-outer-membrane annotation, so that location is
a real mammalian lead, but the B7Q5K1 UniProt entry itself propagates only
cytoplasm by HAMAP and does not curate a mitochondrial membrane association. I
therefore kept the cytoplasm row as non-core and marked the two ARBA
organelle-membrane rows as over-annotated queries rather than deletion requests.

## PAINT candidate

`fetch-gene` refreshed InterPro metadata for PTHR46064 locally and showed
B7Q5K1, human QTRT2 (Q9H974), mouse QTRT2 (B8ZXI1), *Aedes aegypti* Q16RF5 and
*Anopheles gambiae* Q7Q727 in PTHR46064:SF1. The current QTRT2 GOA seed
contains ARBA, UniRule, InterPro2GO and SubCell IEAs but no IBA rows. Given the
human and mouse QTRT2 experimental anchors and the absence of local PAINT loss
on B7Q5K1, PTHR46064:SF1 is a candidate family for PAINT propagation of:

- GO:0140767 enzyme-substrate adaptor activity
- GO:0120507 tRNA-guanine transglycosylase complex
- GO:0002099 tRNA wobble guanine modification
