# ADSS manual deep research

`just deep-research-falcon LEIDO ADSS --fallback perplexity-lite` failed in this environment because only the `claude_code` deep-research provider was available. I therefore used the UniProt record, the local PANTHER/PAINT files and newly cached ADSS literature.

## Direct L. donovani evidence

- Boitz, Strasser, Yates, Jardim and Ullman made L. donovani `Delta-adss` and `Delta-asl` null mutants and found that neither line could grow on ordinary purine nutrients unless supplied with a 6-aminopurine plus deoxycoformycin: "Unlike wild type L. donovani, Delta-adss and Delta-asl parasites in culture exhibited a profoundly restricted growth phenotype in which the only permissive growth conditions were a 6-aminopurine source in the presence of 2'-deoxycoformycin, an inhibitor of adenine aminohydrolase activity." The same abstract states that both ASL and ADSS are cytosolic enzymes. The repository cache for PMID:23404497 is abstract-only, so this review does not quote full-text details from that paper.
- Boitz and Ullman's adenine/adenosine follow-up puts the ADSS lesion into the flux map: "As previously reported, Delta-hgprt/Delta-xprt and Delta-adss L. donovani cannot utilize adenine or adenosine as a purine nutrient indicating that the 6-aminopurines are funneled through hypoxanthine, a metabolically useless purine for the Delta-hgprt/Delta-xprt null mutant, and then to IMP, which cannot serve as a source of adenylate nucleotides in Delta-adss parasites (Fig. 1)." The paper's PMC full text is cached as PMID:23845934.
- Mochi, Jani, Tak and Pappachan (PMID:38676997) studied purified LdAdSS ATP/GTP selectivity. The abstract reports that LdAdSS is GTP-specific but can hydrolyze ATP with lower efficiency, so ATP side activity is a biochemical detail rather than a separate curated core activity.
- Mochi, Jani, Shah and Pappachan (PMID:39462612) studied IMP-dependent dimerization and active-site organization in purified LdAdSS. The abstract reports that IMP binding favored dimerization, stabilized the protein and helped close the switch loop for subsequent GTP binding.

## PANTHER and IBA gap

The UniProt record places A7LBL2 in PTHR11846:SF0:

```text
A7LBL2,Adenylosuccinate synthetase,protein,5661,Leishmania donovani,Leishmania donovani,ADSS,710,PTHR11846:SF0,ADENYLOSUCCINATE SYNTHETASE,True
```

The committed PAINT slice for PTHR11846 places the family-wide IBDs at `PTN000217844` for `GO:0005737`, `GO:0004019`, `GO:0044208`, and `GO:0046040`. The PTHR11846 family review assesses the ADSS molecular function and de novo AMP biosynthetic process as family-wide. A7LBL2 already receives PANTHER/TreeGrafter-derived `GO_REF:0000118` and `GO_REF:0000120` electronic rows, so the missing GO-Central IBA evidence code should be treated as an export/scope query for taxon 5661 rather than as a bad or absent PAINT placement.

## Curation decisions

- Keep `GO:0004019` adenylosuccinate synthase activity as the core molecular function. LdADSS is the characterized GTP-dependent enzyme that condenses IMP and L-aspartate to adenylosuccinate.
- Keep `GO:0044208` as the specific IMP-to-AMP pathway branch. The name says "'de novo' AMP", but for this enzyme it is the two-step AMP-from-IMP branch that L. donovani also uses during salvage of 6-oxypurines.
- Mark `GO:0000166`, `GO:0006164`, `GO:0046040`, and `GO:0005737` as correct but imprecise. `GO:0005737` is especially broad under the eukaryotic cytoplasm policy because ADSS is directly reported to be cytosolic.
- Add `GO:0005829` cytosol as a direct L. donovani localization row.
