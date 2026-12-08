# YOP1 notes

## Deep research

`just deep-research-falcon PLABA YOP1 --fallback perplexity-lite` failed in this
checkout because the Falcon and Perplexity Lite providers were not available;
only the `claude_code` provider was listed by the wrapper. I therefore used the
cached GOA-driven publication files, the Swiss-Prot record, QuickGO context, the
PANTHER family assignment in UniProt, and the full PMC text only for orientation.
Because `publications/PMID_27484902.md` and `publications/PMID_32432369.md`
cached as `full_text_available: false`, the review quotes only their cached
abstract sections and UniProt's curated record text.

## Literature

`PMID:27484902` is the direct biochemical source for the IDA
`GO:1990809` row. The cached publication file contains no narrative abstract or
body text, so I used the Swiss-Prot `CC:FUNCTION` and `CC:DOMAIN` summaries to
record the liposome reconstitution result: purified PbYOP1 induces membrane
curvature and membrane tubule formation.

`PMID:32432369` is the P. berghei localization and knockout paper. Its cached
abstract directly supports the abnormal ER architecture, enlarged digestive
vacuole, attenuated asexual blood-stage growth, reduced virulence, and
sporozoite motility/invasion phenotypes. I accepted the ER membrane and ER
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
