# ISP1 / Q4QFF0 manual deep research

Automated deep research was attempted for `LEIMA ISP1` with the Perplexity
provider, but the local `deep-research-client` configuration only exposed the
`claude_code` provider and exited without writing a provider report. The ISP1
review was therefore grounded manually in cached full-text primary literature.

## GO-focused synthesis

ISP1 is one of the three ecotin-like inhibitor of serine peptidase proteins
encoded on *Leishmania major* chromosome 15. The first ISP study identified
`ISP1` at `LmjF15.0300` and detected ISP1 protein in procyclic and metacyclic
promastigotes, not in lesion amastigotes [PMID:19016791].

The direct ISP1 paper measured recombinant ISP1 against representative
trypsin-family serine peptidases and found a much narrower, weaker inhibitor
profile than ISP2: ISP1 inhibited human neutrophil elastase at high molar excess,
did not inhibit bovine trypsin in the reported assay, and weakly inhibited sand
fly midgut serine peptidase activity [PMID:22486816]. That evidence supports the
broad molecular function `GO:0004867 serine-type endopeptidase inhibitor
activity` for Q4QFF0.

Morrison et al. then compared the previously made `isp2/isp3` double mutant with
an `isp1/isp2/isp3` triple mutant plus add-backs. ISP2/ISP3 add-back, not ISP1
add-back, rescued the enhanced macrophage uptake and poor early survival
phenotypes, so the ISP2-centered host-neutrophil-elastase mechanism should not
be assigned to ISP1. In promastigotes, however, ISP1 loss caused aggregation,
motility defects, altered flagellum length distributions, enrichment of
intermediate and haptomonad forms with fewer metacyclics, and vesicle/membrane
whorl accumulation in the flagellar pocket; these phenotypes were rescued by
ISP1 and not by ISP2/ISP3 [PMID:22486816].

The current mechanistic gap is the endogenous ISP1 target. The literature shows
that ISP1 has serine-peptidase inhibitor activity in vitro and that ISP1 is
required for normal flagellar-pocket membrane homeostasis in promastigotes, but
it does not identify a parasite peptidase substrate or a non-proteolytic partner
that links the ecotin domain to the flagellar-pocket phenotype.

## PAINT note

Q4QFF0 is in PANTHER family `PTHR35890`, subfamily `PTHR35890:SF3`. The cached
family PAINT table on `main` has a `GO:0004867` IBD only at `PTN002185576` with
`taxon:1236`, the Gammaproteobacteria clade seeded by *E. coli* ecotin. A new
kinetoplastid PTHR35890 IBD for `GO:0004867` would therefore be needed before
PAINT could propagate ISP1's molecular function to the *L. major* leaf.
