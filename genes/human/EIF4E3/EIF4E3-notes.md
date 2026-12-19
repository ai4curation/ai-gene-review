# EIF4E3 manual notes

Automated Falcon and Perplexity deep-research generation were not available in
this checkout; only `claude_code` is configured as a deep-research provider. I
therefore used the fetched GOA/UniProt/PANTHER context, Reactome, and the cached
EIF4E3 primary papers directly.

Joshi et al. first characterized mammalian EIF4E3. The abstract reports that
"both eIF4E-2 and eIF4E-3 can bind to the mRNA cap-structure" and that
EIF4E3 "interacts with eIF4G, but not with 4E-BPs." Weiss et al. later showed
that endogenous eIF4E3 forms a stress-induced eIF4F complex: "In this
manuscript, we have dissected the function of eIF4E3. We demonstrate that it
forms a functional eIF4F complex during Torin1 induced stress."

The PANTHER root IBDs for translation initiation factor activity and
translational initiation are too deep because all of their seeds sit in
PTN000238767 while EIF4E3 sits outside that clade. That PAINT repair is
family-level: the human EIF4E3 rows still keep the terms because PMID:15153109
and PMID:33893802 directly support cap binding, eIF4G interaction, eIF4F complex
assembly, and stress-specific translation initiation activity for EIF4E3.
