# BHMT review notes

## 2026-12-09 family review

BHMT is the glycine-betaine donor paralog in PTHR46120. UniProt and the human
enzyme papers support the core EC 2.1.1.5 reaction, where BHMT transfers a
methyl group from glycine betaine to homocysteine to make dimethylglycine and
L-methionine.

Manual full-text read of PMID:18230605: "Although BHMT had no AdoMet-HMT activity, BHMT-2 exhibited some activity with this substrate."

That result supports the experimental NOT row against BHMT participating in
S-adenosylmethionine-dependent homocysteine methylation, while the same paper
found weak S-methylmethionine-dependent BHMT activity in vitro. The latter is
kept under L-methionine salvage but is not treated as the enzyme's preferred
donor branch; the authors' abstract argues that most SMM-dependent
homocysteine methylation is carried by BHMT2.

No human GO-CAM for the BHMT/BHMT2 reactions was present in the local index.
Two rat models, `gomodel:6918f23700005081/693b3c0900006233` and
`gomodel:693b3c0900005618/693b3c0900005619`, use RGD:621496/Bhmt for rat
betaine-homocysteine S-methyltransferase activity and cross-check the rat seed
used by PAINT. The production Drosophila L-methionine-cycle GO-CAM
`gomodel:696022cd00003098` uses human BHMT2 as an orthology source for a fly
activity, so it does not need a human GO-CAM review in this PR. The family also
does not form an obligate multi-part module: BHMT and BHMT2 are alternative
homocysteine-remethylating enzymes with different methyl donors.
