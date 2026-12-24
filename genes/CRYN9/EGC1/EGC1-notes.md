# EGC1 manual notes

## Scope and scaffold

- Target: *Cryptococcus neoformans* H99 `EGC1` / `CNAG_00623`, UniProtKB:H1AE12.
- `just fetch-gene CRYN9 EGC1` created ten GOA rows: direct and Rhea/EC-projected `GO:0004348` glucosylceramidase activity, ARBA `GO:0004553` O-glycosyl hydrolase activity, direct `GO:0006680` glucosylceramide catabolism, TreeGrafter `GO:0008422` beta-glucosidase activity, direct and UniProtKB-SubCell `GO:0016020` membrane rows, direct `GO:0043094` metabolic compound salvage, and TreeGrafter steryl-glucosidase MF/BP rows.
- CRYN9 has no PAINT IBA rows, so every EGC1 decision rests on the *C. neoformans* biochemical and lipidomic papers, reviewed UniProt features, or non-PAINT electronic projections.
- The PANTHER `PTHR31308` fetch run as a side effect of `fetch-gene` placed EGC1 in `PTHR31308:SF5`, currently labelled `ERGOSTERYL-BETA-GLUCOSIDASE`. That local PANTHER fetch was used only to diagnose the likely TreeGrafter source and was not staged for this gene PR.

## Literature read

PMID:22072709 is the primary EGC1/EGCrP1 paper. The cached local PMID is abstract-only because the PMC HTML fallback returned a 403, so I used the cached abstract for recombinant-EGCrP1 and `egcrp1`-mutant GlcCer-accumulation statements and checked the PMC HTML manually for the membrane-fraction GCase result and Fig. 7 salvage model.

PMID:25361768 characterizes the EGC1 paralog EGCrP2 as the C. neoformans steryl-beta-glucosidase. Its abstract says EGCrP1 is GlcCer-specific, EGCrP2 hydrolyzes ergosteryl-beta-glucoside and several other beta-glucosides, and the `egcrp2` mutant accumulates ergosteryl-3-beta-glucoside.

## Curation decisions

- ACCEPT direct and Rhea/EC-projected `GO:0004348` glucosylceramidase activity and direct `GO:0006680` glucosylceramide catabolism.
- TOO_GENERAL the ARBA `GO:0004553` hydrolase parent because the exact EGC1 reaction is already captured as glucosylceramidase activity.
- ACCEPT both membrane rows. Ishibashi et al. localized the neutral-pH GCase activity to the membrane fraction and UniProt predicts a C-terminal transmembrane helix, but the available evidence does not resolve the organelle membrane.
- ACCEPT `GO:0043094` metabolic compound salvage because the mutant accumulated immature GlcCer and the paper's model recycles immature GlcCer to immature ceramide.
- REMOVE the three TreeGrafter rows from the `PTHR31308:SF5` steryl-glucosidase node: `GO:0008422` beta-glucosidase activity, `GO:0050295` steryl-beta-glucosidase activity, and `GO:1904462` ergosteryl 3-beta-D-glucoside catabolic process. The local GO graph places `GO:0008422` in the glucosidase branch outside `GO:0004348` glucosylceramidase activity, and Watanabe et al. identify EGCrP2/Sgl1, not EGCrP1/Egc1, as the C. neoformans steryl-glucosidase and broad beta-glucosidase.
