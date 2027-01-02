# allE (PP_3530, Q88H35) notes

## 2026-12-31 review session

Question carried over from the `bacterial_allantoin_catabolism` module (PR 10079):
UniProt calls PP_3530 an (S)-ureidoglycine aminohydrolase (the E. coli AllE
reaction), but the module places it on the allantoicase step because it belongs
to the UGLYAH2 branch of the family. I re-weighed that call here.

### Evidence for the allantoicase placement

- Family. Q88H35 matches the NCBIfam UGLYAH2 model NF040771, and E. coli AllE
  (P75713) does not (UniProt cross-references, InterPro API). The NCBIfam model
  description says the UGLYAH2 family acts primarily as allantoicase, with
  ureidoglycine aminohydrolase activity at the same site considered secondary.
- The UGLYAH2 group was defined experimentally: Puggioni et al. showed UGLYAH2
  proteins release urea from allantoate as well as ammonia from
  (S)-ureidoglycine [source: PMID:24417435 "The other group (UGLYAH2) encodes proteins that are able to release ammonia from (S)-ureidoglycine as well as urea from allantoate"]
  and argued that the in vivo reaction is allantoate hydrolysis
  [source: PMID:24417435 "the in vivo function of this group of enzymes must be the release of urea from allantoate (allantoicase activity)"].
  Only the abstract is cached, so I could not check which UGLYAH2 proteins were
  assayed or whether any pseudomonad protein was among them.
- Gene content. The paper's rule is that UGLYAH2 marks genomes without
  allantoate amidohydrolase (AAH)
  [source: PMID:24417435 "The presence of a gene encoding UGLYAH2 implies the absence of AAH in the same genome"].
  KT2440 has no protein matching the AllC-specific models TIGR03176 or NF006768
  (see `allE-bioinformatics/RESULTS.md`), and no classical allantoicase
  (IPR005164; module proteome evidence), so PP_3530 is the only candidate for the allantoate step.
- Low identity to the characterized AllE: 30.7% to E. coli AllE and 29.5% to
  Arabidopsis UGLYAH (`allE-bioinformatics/RESULTS.md`), so the ureidoglycine
  aminohydrolase name is a family-level transfer, not a close ortholog call.

### Evidence that weakens it

- No KT2440 protein has been assayed. Nothing here is lab evidence on PP_3530.
- PP_4034 (hyuC) and PP_0614 sit in PANTHER PTHR32494:SF5 with E. coli AllC and
  match the broad PRK09290 "allantoate amidohydrolase" models. If either turned
  out to hydrolyse allantoate, KT2440 would produce (S)-ureidoglycine and the
  aminohydrolase activity would matter. The hyuC review leaves their substrate
  open (beta-ureidopropionase, allantoate or N-carbamoyl amino acids).
- PP_3530 is not in a purine cluster. Its neighbours are sulfonate and
  dimethyl-sulfide genes (PP_3528, PP_3529), whereas PuuE and AllA sit in the
  PP_4285-PP_4290 purine cluster. The Puggioni analysis was built on genes
  found in purine-catabolism clusters, so PP_3530 is outside the setting where
  the rule was derived, although its family match still holds.
- RB-TnSeq (Schmidt et al. 2022) tested adenine as a sole nitrogen source
  [source: PMID:35285712 "we have tested the purine base adenine and the pyrimidine bases cytosine and uracil as sole nitrogen sources using BarSeq"]
  and say the downstream steps were indicated by BarSeq, but the text names no
  gene for the allantoin-to-glyoxylate steps; the values are only in Fig. 5A.
  Allantoin itself was not tested. The Fitness Browser (fit.genomics.lbl.gov),
  which has the per-gene values, is blocked from this session.

### Verdict

The review supports the module's call, with moderate confidence: the UGLYAH2
family match is the direct evidence, and the gene-content argument holds for the
AllC-specific models but not for every AllC-family protein. The
ureidoglycine aminohydrolase row is kept as over-annotated (an activity the family
has, whose substrate KT2440 should not make) rather than removed, and
allantoicase activity is proposed as NEW (ISS).
