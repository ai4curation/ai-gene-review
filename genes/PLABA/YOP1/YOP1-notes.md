# YOP1 notes

## Deep research

`just deep-research-falcon PLABA YOP1 --fallback perplexity-lite` failed in this
checkout because the Falcon and Perplexity Lite providers were not available;
only the `claude_code` provider was listed by the wrapper. The reviewer-suggested
`just deep-research PLABA YOP1 --provider perplexity` check failed for the same
reason. I therefore used the cached GOA-driven publication files, the
Swiss-Prot record, QuickGO context, and the PANTHER family assignment in
UniProt.

## Literature

`PMID:27484902` is the direct biochemical source for the IDA
`GO:1990809` row. After refetching from PMC XML, the cached publication file
contains the full paper and directly reports that purified PbYOP1 bends
liposomes into membrane tubules in vitro. It also supports the Swiss-Prot
`CC:DOMAIN` summary that the C-terminus is dispensable for membrane tubule
formation and the `CC:SUBUNIT` summary that PbYOP1 may oligomerize.

`PMID:32432369` is the P. berghei localization and knockout paper. Its cached
PMID file remains abstract-only after PMC XML/HTML and local full-text-provider
attempts. The abstract directly supports the abnormal ER architecture, enlarged
digestive vacuole, attenuated asexual blood-stage growth, reduced virulence,
and sporozoite motility/invasion phenotypes. I accepted the ER membrane and ER
tubular-network rows, but treated `GO:0007033 vacuole organization` as an
over-annotation because the digestive-vacuole defect is downstream of YOP1's
ER-shaping role rather than a direct vacuole-assembly activity.

## QuickGO and PANTHER

QuickGO returned the five rows seeded into `YOP1-ai-review.yaml`: ER membrane
by UniProt SubCell IEA and IMP, ER tubular-network membrane organization by IDA
and IMP, and vacuole organization by IMP. There is no molecular-function row
for `UniProtKB:A0A509ADH4`, so the review adds the curated membrane-bending
activity supported by the 2016 biochemical work.

`A0A509ADH4` (`PBANKA_0414500`) is in the DP1/REEP/Yop1 family
`PTHR12300` and in `PTHR12300:SF161`, but P. berghei ANKA still has no
terminal IBA export. `just paint-losses PLABA YOP1` reports that
`A0A509ADH4` is not a leaf of the PAINT tree, so no IRD or IKR on the
P. berghei lineage can be inspected in this checkout.

A candidate PAINT request is to review `PTHR12300:SF161` for conserved
membrane bending activity and endoplasmic reticulum tubular-network membrane
organization while avoiding propagation of the P. berghei digestive-vacuole and
virulence phenotypes.
