# FP1 curation notes

## Evidence summary

FP1/P25805 is the 569-aa *P. falciparum* falcipain-1 precursor. UniProt curates
it as a peptidase C1-family precursor with a predicted type-II signal anchor at
aa 36-56 and a mature falcipain-1 chain at aa 333-569.

The local FP1 publication cache is abstract-only for every PMID fetched so far,
so the review quotes only abstracts plus curated UniProt CC/FT text. The 1992
Rosenthal and Nelson paper cloned the trophozoite cysteine proteinase gene that
UniProt now curates as FP1. The 1995 Salas et al. recombinant-expression paper,
the 2002 Greenbaum et al. active-protease-probe paper and the 2007 Kumar et al.
refolded-enzyme paper all support cysteine endopeptidase activity, although the
1995 hemoglobinase interpretation is no longer taken as FP1's physiological
role and the 2002 YA29 invasion phenotype is disputed by later knockout work.

The 2004 Eksi et al. FP1-disruption paper is the strongest in-vivo phenotype in
the local evidence: FP1-null parasites had no overt defect in asexual growth or
gametocytogenesis but produced far fewer oocysts after mosquito feeding. The
abstract supports FP1 participation in parasite development in the mosquito
midgut, but it does not identify the substrate FP1 cleaves in this stage or a
positive-regulation step that FP1 executes.

`just deep-research-falcon PLAF7 FP1 --fallback perplexity-lite` did not write a
provider research file in this checkout because Falcon and Perplexity were both
unavailable; the wrapper reported only `claude_code` as an available provider.
`just fetch-pmid 15166288 1565129` cached PMID:1565129 but PubMed returned an
HTTP 429 for PMID:15166288, so the Sijwali et al. FP1-knockout study is used
only through UniProt's curated CAUTION and DISRUPTION PHENOTYPE comments.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0004197 cysteine-type endopeptidase activity` | `ACCEPT` | Direct biochemical/activity-probe evidence supports FP1 as an active C1 cysteine endopeptidase. |
| `GO:0008234 cysteine-type peptidase activity` | `ACCEPT` | Correct InterPro2GO parent for the C1 family signatures; the exact endopeptidase activity is carried by the direct rows. |
| `GO:0006508 proteolysis` | `ACCEPT` | True broad process for FP1's peptide-bond hydrolysis; no physiological substrate/process descendant is known. |
| `GO:0016020 membrane` | `KEEP_AS_NON_CORE` | Predicted type-II signal anchor/precursor property; not demonstrated as the site of the mature mosquito-stage activity. |
| `GO:0020026 apicomplexan dense granule` | `KEEP_AS_NON_CORE` | UniProt interprets merozoite apical puncta as likely dense granules, but FP1-null parasites do not have a robust asexual invasion defect. |
| `GO:0044129 positive regulation of development of symbiont in host` | `MODIFY` | The FP1-null mosquito oocyst phenotype and UniProt's curated function statement support `GO:0044114 development of symbiont in host`, not a positive-regulation term; UniProt should also switch the evidence code from `IDA` to `IMP`. |

## PANTHER and PAINT note

UniProt places FP1 in `PTHR12411`. The cached PAINT export places
`GO:0004197 cysteine-type endopeptidase activity` and
`GO:0030163 protein catabolic process` at the broad `PTN000274640` C1-family
node, then has an IKR at `PTN004358293` with `taxon:36329` for both terms. The
family entries include seven PLAF7 members: FP1, FP2A, FP2B, DPAP1, FP3, SERA5
and SERA6. A loss that covers the active falcipains or DPAP1 is too broad for
`GO:0004197`; a protein-catabolism loss is more plausible on FP1 itself because
host hemoglobin is likely not its physiological substrate.

`just paint-losses PLAF7 FP1` could not map `P25805` to a PTHR12411 leaf even
though `P25805` is in `PTHR12411-entries.csv`, so the precise PTN branch needs
manual PAINT inspection before filing a request.
