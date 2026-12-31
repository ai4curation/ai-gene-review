# SAH1 (YER043C, P39954) notes

Evidence journal (no paid deep research; built from UniProt and cached publications).

## Identity and activity
- S-adenosyl-L-homocysteine hydrolase, EC 3.13.2.1, NAD+-binding adenosylhomocysteinase family [source: file:yeast/SAH1/SAH1-uniprot.txt "Reaction=S-adenosyl-L-homocysteine + H2O = L-homocysteine + adenosine;"].
- Only route for AdoHcy degradation in eukaryotes [source: PMID:18591246 "In eukaryotes, S-adenosyl-L-homocysteine hydrolase (Sah1) offers a single way for degradation of S-adenosyl-L-homocysteine, a product and potent competitive inhibitor of S-adenosyl-L-methionine (AdoMet)-dependent methyltransferases."].
- Equilibrium favours synthesis in vitro; hydrolysis driven in vivo by removal of adenosine/homocysteine [source: PMID:18591246 "Whereas in vitro the equilibrium of the Sah1 reaction is in the biosynthetic direction"].

## Phenotypes
- SAH1 knockdown: AdoHcy accumulation, reduced de novo PC synthesis, TG accumulation [source: PMID:18591246 "Here we show that down-regulation of SAH1 expression in yeast leads to accumulation of S-adenosyl-L-homocysteine and decreased de novo PC synthesis in vivo."].
- Essential when sulfur assimilation is blocked (met25 background) [source: PMID:18591246 "it indicated to us that the essential function of Sah1 may be related to methionine or cysteine homeostasis"].
- PC/TG effects are indirect (AdoHcy inhibits Cho2/Opi3 methylation) -> PC kept non-core, TG marked over-annotated.

## Localization
- Cytoplasm (Huh 2003 GFP, PMID:14562095); cytosolic per IBA.

## Interactions
- Caf16 (P43569) in AP-MS/Y2H screens (PMID:16429126, PMID:18719252, PMID:37968396); bare protein binding removed per policy.

## Pathway context
- YeastPathways PWY-5041 (SAM cycle II) step AdoHcy -> Hcy + adenosine; correct. Core BP: GO:0033353 L-methionine cycle.
