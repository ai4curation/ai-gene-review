# Mid1 (CG33988, Nlf-1) review notes

UniProt Q9I7V0; NALF/FAM155 family (PTHR15819), homolog of yeast Mid1 and mammalian NALF1/2.

## Literature journal

- Predicted and validated as an NA-associated protein by homology to yeast Mid1
  [source: PMID:24639627 "the Mid1 homolog in Drosophila, encoded by the CG33988 gene, is coordinately expressed with NALCN, and that knockdown of either protein creates identical phenotypes in several behaviors associated with NALCN function"].
- Circadian locomotion: [source: PMID:24639627 "RNAi knockdown of CG33988 using the same pan-neural driver results in an identical circadian aberration (Figure 3)."]
- Social clustering: [source: PMID:24639627 "neurally induced RNAi knockdown of na and CG33988 similarly and significantly suppressed the social clustering"].
- CG33988 = Nlf-1 (NCA localization factor 1); clock-controlled regulator of NA current in DN1p neurons
  [source: PMID:26276633 "This current is driven by the rhythmic expression of NCA localization factor-1, linking the molecular clock to ion channel function."]
  [source: PMID:26276633 "Moreover, RNAi knockdown of Nlf-1 results in suppression of behavioral rhythms, NA expression and related current."]
  [source: PMID:26276633 "Conversely, NLF-1 overexpression increases NA current, firing frequency and membrane potential in the evening"].
- Worm NLF-1 is ER-resident [source: PMID:26276633 "NLF-1 protein is expressed in the endoplasmic reticulum and is required for the proper axonal localization of NCA-1 and −2"]; fly localization unknown.
- Developmental expression suffices for adult rhythms [source: PMID:28634443 "developmental expression of endogenous channel subunits and Nlf-1 is sufficient to promote robust rhythmic behavior in adults"].

## Curation decisions

- IBA channel regulator activity refined (MODIFY) to GO:0017080 sodium channel regulator activity, used as core MF (fly gain/loss of NA current; PR #4480 review).
- Complex term -> sodium channel complex (consistent with na, unc79, unc80).
- IBA cation import -> GO:0098719 sodium ion import across plasma membrane (keeps the import and plasma-membrane axes; PR #4480 review).
- Complex membership grounded on orthology to FAM155A in the human NALCN channelosome [source: PMID:34929720 "UNC79 and UNC80 are massive HEAT-repeat proteins that form an intertwined anti-parallel superhelical assembly, which docks intracellularly onto the NALCN-FAM155A pore-forming subcomplex."]
- RNAi caveat recorded as reference_review on PMID:24639627 [source: PMID:24639627 "the RNAi against CG33988 fails to induce CG33988 mRNA degradation"].

## Deep research

`Mid1-deep-research-falcon.md` (falcon) arrived after the review was first committed. It agrees with the review: fly Mid1/CG33988 is a NALF/FAM155-like NALCN auxiliary factor rather than a pore or enzyme. It stresses that fly localization is unresolved: nematode NLF-1 is ER-localized, while mammalian FAM155A has also been detected at the cell surface and sits on the extracellular side of NALCN in channelosome structures. This supports the plasma-membrane IBA caveat and the localization question in the review. It also notes that CG33988 RNAi did not measurably reduce CG33988 mRNA in Ghezzi et al. 2014. No annotation decision changed.
