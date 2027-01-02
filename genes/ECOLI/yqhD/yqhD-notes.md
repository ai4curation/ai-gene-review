# yqhD (Q46856, b3011) notes

## Provenance and data availability (2026-12-09)

- `just fetch-gene ECOLI yqhD`: UniProt, GOA (22 rows) and review stub fetched.
- Deep research: `just deep-research-falcon ECOLI yqhD --fallback perplexity-lite` failed.
  Falcon returned "403 Failed to authenticate"; the perplexity-lite fallback returned
  HTTP 401 "insufficient_quota". A cyberian (Claude Code) run was then started; see the
  end of this file for its outcome.
- `just fetch-fitness ECOLI yqhD` failed: no FEBA data source was reachable.
- `just phylo` was unavailable (no PANTHER 19.0 release cache); no IBA row is overruled.
- Literature checked: the five GOA/UniProt EC papers (PMID:15327949, PMID:18211903,
  PMID:19429550, PMID:19609521, PMID:20543070), plus PMID:34248896, PMID:33430436,
  PMID:20924577, PMID:20676725, PMID:16285515, PMID:19139229, PMID:20499228 and
  PMID:19626321 (PubMed searches "yqhD AND propanediol", "yqhD AND Escherichia coli",
  "yqhD AND (hydroxypropionaldehyde OR 3-HPA OR kinetic)").

## Function

YqhD is an NADPH-dependent aldehyde reductase
[source: PMID:18211903 "Purified YqhD catalyzes the in vitro reduction of acetaldehyde, malondialdehyde, propanaldehyde, butanaldehyde, and acrolein in a NADPH-dependent reaction."]. The structural study first called it an alcohol dehydrogenase
[source: PMID:15327949 "The current interpretation of our findings is that YqhD is an alcohol dehydrogenase (ADH) with preference for alcohols longer than C(3)."]. Its zinc site:
[source: PMID:15327949 "The active site contains a Zn atom, as verified by EXAFS on the crystals."].
Glyoxal: [source: PMID:20543070 "YqhD is an aldehyde reductase converting GO to ethandiol using NADPH."]. Methylglyoxal is reduced to hydroxyacetone, but this activity does not affect
methylglyoxal sensitivity in vivo [source: PMID:20543070 "yqhD mutants showed greater sensitivity to GO but no difference in MG sensitivity"].

## Metabolic model (iML1515) assignment

iML1515 (Monk et al. 2017, PMID:29020004; not cached here) assigns b3011 to three
reactions. Equations and rules were read from the BiGG iML1515 JSON in the local
gem-reaction-alignment cache.

| Reaction | Equation in iML1515 | Gene rule | Verdict |
|---|---|---|---|
| ALDD2y "Aldehyde dehydrogenase (acetaldehyde, NADP)" | `acald + h2o + nadp -> ac + 2 h + nadph` | b3588 or b3011 or b3003 or b0493 or b4269 | Not supported for yqhD |
| ALDD3y "Aldehyde dehydrogenase (propanal, NADP)" | `h2o + nadp + ppal -> 2 h + nadph + ppa` | b3588 or b4269 or b3011 | Not supported for yqhD |
| 13PPDH2 "1,3-propanediol dehydrogenase" | `3hppnl + h + nadph <=> 13ppd + nadp` | b3011 | Supported |

**Verdict: the yqhD assignment is partly wrong.** The two aldehyde dehydrogenase
reactions run in the wrong chemical direction for this enzyme. The 1,3-propanediol
reaction is correct.

- ALDD2y and ALDD3y oxidise an aldehyde to a carboxylic acid (acetate, propionate), which
  is aldehyde dehydrogenase chemistry. Every activity measured for YqhD reduces aldehydes
  to alcohols with NADPH. It reduces acetaldehyde and propanal, the substrates of these
  two reactions, to ethanol and 1-propanol [source: PMID:18211903 "Purified YqhD catalyzes the in vitro reduction of acetaldehyde, malondialdehyde, propanaldehyde, butanaldehyde, and acrolein in a NADPH-dependent reaction."]. The review literature describes it the same
  way [source: PMID:20924577 "YqhD has reductase activity for a broad range of short-chain aldehydes"]. I found no report of YqhD oxidising an aldehyde to an acid.
- The only oxidative activity ever reported is alcohol to aldehyde, the reverse of its
  reductase reaction, and it is weak or absent. Sulzenbacher et al. measured
  NADP+-dependent alcohol oxidation [source: PMID:15327949 "a result confirmed by activity measurements with several alcohols"]. UniProt's curated note records the low affinity
  [source: file:ECOLI/yqhD/yqhD-uniprot.txt "but the affinity for the substrates is poor, suggesting that these compounds are not the physiological substrates"]. Perez et al.
  found none [source: file:ECOLI/yqhD/yqhD-uniprot.txt "Perez et al. did not detect dehydrogenase activity with short and medium chain alcohols such as methanol, ethanol, propanol, butanol or isopropanol"]. This weak alcohol-oxidising activity still does not support
  ALDD2y or ALDD3y, which oxidise an aldehyde to an acid.
- Acetaldehyde is a poor substrate even in the reductive direction (UniProt records
  KM = 28.47 mM for acetaldehyde from PMID:18211903, compared with 0.67 mM for butanal).
- 13PPDH2 (3-hydroxypropanal + NADPH -> 1,3-propanediol) is supported. YqhD is the standard
  3-HPA reductase in engineered 1,3-propanediol production [source: PMID:19139229 "encodes the 1,3-propanediol oxidoreductase isoenzyme YqhD"]; [source: PMID:20499228 "NADPH participation in transforming 3-HPA to 1,3-PD"]; [source: PMID:33430436 "Later studies characterized this enzyme as a NADPH-dependent aldehyde reductase with a broad range of substrates, such as 3-hydroxypropionaldehyde"]. This evidence comes from engineering studies and reviews.
  The primary kinetic paper on 3-HPA cited by PMID:34248896 ("Li et al., 2008") was not
  located in PubMed or cached. Native E. coli K-12 does not make 3-HPA from glycerol, since
  it lacks glycerol dehydratase, so the reaction is correct but likely not physiological
  in the wild type.
- Reactions the model should carry for yqhD instead, all aldehyde + NADPH + H+ -> alcohol
  + NADP+: propanal -> 1-propanol (RHEA:64712), butanal -> 1-butanol (RHEA:64708),
  acrolein -> allyl alcohol (RHEA:12168), glyoxal -> glycolaldehyde -> ethylene glycol,
  isobutyraldehyde -> isobutanol, and acetaldehyde -> ethanol (weak). Methylglyoxal ->
  hydroxyacetone is a measured but secondary activity. iML1515 has ALCD2x (NADH,
  ethanol), but I did not find an NADPH alcohol dehydrogenase reaction (e.g. ALCD2y) in
  the model.

## Annotation decisions

- GO:0008106 rows (EXP x4, IDA, IBA, IEA): ACCEPT. The term is the reversible EC 1.1.1.2
  class and covers the physiological reductive direction.
- GO:0018455 (NAD(P)+, IDA): MODIFY to GO:0008106. The same paper shows NADP.
- GO:1990362 butanol dehydrogenase (NAD+), InterPro2GO IEA: REMOVE. The cofactor is wrong.
- GO:1990002 methylglyoxal reductase (IBA, IDA): KEEP_AS_NON_CORE. A real but secondary
  activity with no in vivo methylglyoxal phenotype.
- GO:0000302 response to ROS (IMP): KEEP_AS_NON_CORE.
- GO:0110095 cellular detoxification of aldehyde: NEW (IMP, PMID:20543070). Comparator
  check by term id in QuickGO (taxon 83333) returned 39 annotations, including DkgA,
  DkgB and YeaE.
- GO:0016491, GO:0016616 and GO:0046872: TOO_GENERAL.

## Deep research outcome

The cyberian fallback (`just deep-research ECOLI yqhD --provider cyberian`) also failed:
"Cyberian workflow failed: Agent did not complete within 1800s". No deep-research file
exists for this gene. The review rests on the cached publications listed above.

## 2026-12-19: review of PR 8086

- The GO:1990362 REMOVE now records an INTERPRO source defect against the IPR044731 to
  GO:1990362 InterPro2GO mapping (rules/arba/_interpro2go.txt line 29065), as PROBABLE. The
  NADH dependence of the clostridial BdhA/BdhB and Bacillus yugJ/yugK members comes from their
  UniProt names in `interpro/panther/PTHR43633/PTHR43633-entries.csv`, not from their papers.
- Glyceraldehyde (UniProt: "KM=1.36 mM for glyceraldehyde", PMID:20543070) and glutaraldehyde
  (PMID:34248896 "KM of YqhD for glutaraldehyde was calculated to be 0.55 ± 0.09 mM") were
  added to the substrate lists. The glutaraldehyde reduction product was not measured.
- Added a BIOLOGY knowledge gap for the physiological substrates.
