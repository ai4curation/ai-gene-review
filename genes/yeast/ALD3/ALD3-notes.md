# ALD3 (YMR169C, P54114) notes

Batch review for the YeastPathways coenzyme_a_biosynthesis module (reaction: 3-aminopropanal + NAD+ + H2O -> beta-alanine + NADH, EC 1.2.1.3).

- Cytoplasmic, stress-inducible ALDH; tandem paralog of ALD2 [source: PMID:10407263 "We characterize here the tandem-repeated ORFs YMR170c and YMR169c as the cytoplasmic stress-inducible isoforms, with gene names ALD2 and ALD3, respectively."]
- Msn2/4-dependent stress induction [source: PMID:10407263 "ALD3 is induced by a variety of stresses, including osmotic shock, heat shock, glucose exhaustion, oxidative stress and drugs."]
- Physiological role: beta-alanine from spermine-derived 3-aminopropanal [source: PMID:12586697 "This study presents evidence that the closely related aldehyde dehydrogenase genes ALD2 and ALD3 are required for pantothenic acid biosynthesis via conversion of 3-aminopropanal to beta-alanine in vivo."]; [source: PMID:12586697 "Thus, in Saccharomyces cerevisiae, ALD2 and ALD3 are specialized for beta-alanine biosynthesis"]
- Reaction RHEA:30695 recorded by UniProt with experimental evidence [UniProt:P54114].
- Ald5 (mitochondrial) is not directly involved in this conversion [PMID:12586697].

Decisions: core MF GO:0102244 3-aminopropanal dehydrogenase (NAD+); core BP GO:0019483 beta-alanine biosynthesis; polyamine catabolic process kept as non-core; generic ARBA/InterPro terms MODIFY to specific ones. YeastPathways assignment verified.

Ehrlich-pathway follow-up: ALD3 is now recorded as a NEW, non-core participant in L-phenylalanine catabolism because it oxidizes phenylacetaldehyde in the oxidative fusel-acid branch, competing with 2-phenylethanol formation [source: PMID:23836015 "Ald3 is mainly responsible for phenylacetaldehyde oxidation, competing with 2-PE"].
