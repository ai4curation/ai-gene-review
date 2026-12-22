# Q582U7 / Tb927.3.2340 manual deep research

Manual deep research notes, 2026-12-13.

Automated deep research was attempted with `just deep-research-falcon TRYB2 Q582U7 --fallback perplexity-lite`, but the configured Falcon and Perplexity providers were unavailable in this checkout. I therefore used the fetched UniProt record, the seeded GOA rows, cached publications, the existing PTHR23350 family review, and live TrypTag JSON for the direct TrypTag localization evidence.

## Key findings

- Q582U7 is Tb927.3.2340 / Tb03.48O8.580, an unreviewed 332-aa *Trypanosoma brucei* protein annotated in UniProt as Peroxin-2. Its UniProt cross-references place it in InterPro PEX2/PEX10 and RING-HC_PEX2 signatures, PANTHER PTHR23350:SF4 PEROXISOME BIOGENESIS FACTOR 2, Pfam PF04757 Pex2_Pex12, and a C-terminal PROSITE RING-type domain spanning residues 278-320.
- Guerra-Giraldez, Quijada and Clayton identified *T. brucei* PEX2 and depleted it by tetracycline-inducible RNAi. The cached abstract reports that bloodstream forms died rapidly after PEX2 depletion and that procyclic PEX2 depletion relocated most tested glycosomal matrix proteins to the cytosol, supporting a direct role for PEX2 in protein import into the glycosomal/peroxisomal matrix.
- The TrypTag resource for Tb927.3.2340 had one N-terminal tagging attempt, which failed at growth, and one successful C-terminal endogenous mNeonGreen tag. The C-terminal record lists one localization, `glycosome`, across five fields, with signal-intensity flags `fainterThanParental: "n"` and `faint: "n"`.
- PTHR23350 is a PEX10-centered RING-peroxin family but explicitly includes a fungal PEX2-type SF4 subfamily; the existing family review treats the generic PAINT `GO:0005778` peroxisomal membrane and `GO:0016558` protein import into peroxisome matrix rows as sound at Eukaryota node PTN000598603 and scoped across SF0 PEX10 and SF4 PEX2 members.
- The same PTHR23350 review identifies `GO:0061630` ubiquitin protein ligase activity and `GO:0016562` protein import into peroxisome matrix, receptor recycling as family-wide terms missing from PAINT. No *T. brucei* PEX2 ubiquitination assay was found, so the RING E3 activity is a homology-supported inference from the PEX2/PEX10/PEX12 RING-peroxin family rather than direct target-species biochemistry.

## Annotation decisions

- Keep the glycosome and glycosome-membrane localization. TrypTag directly places the C-terminally tagged protein at glycosomes, the PTHR/InterPro family supports membrane residence, and the 2002 *T. brucei* RNAi paper supports PEX2 as the peroxin whose depletion disrupts glycosomal matrix-protein import.
- Keep the generic peroxisomal membrane IEA row as a valid family-level peroxisome-branch localization. The directly supported glycosome-membrane row captures the kinetoplastid-specific child location.
- Modify the general `peroxisome organization`, `peroxisome membrane biogenesis`, and `protein import` process rows to `protein import into peroxisome matrix`; the cached RNAi abstract and PTHR23350 family assessment both support matrix-protein import specifically.
- Mark the glycolysis IMP row as over-annotated. PEX2 loss is lethal and disrupts compartmentation of glycosomal glycolytic enzymes, but PEX2 acts in matrix-protein import rather than catalyzing or directly organizing the glycolytic pathway.
- Keep zinc ion binding as a non-core consequence of the C-terminal RING domain.
- Record a candidate PAINT/GO-Central request for the missing `GO:0061630` and `GO:0016562` PTHR23350 family-wide rows. Because *T. brucei* receives PAINT IBA rows in other families, these are concrete missing terms rather than the zero-IBA taxon-export pattern seen for *L. donovani*.
