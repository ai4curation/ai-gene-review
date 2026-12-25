# Manual deep research for T. brucei CWC21

Automated deep research was attempted with the Falcon provider and a Perplexity fallback on 2026-12-05, but only the `claude_code` provider was configured in this runtime. This file records the manual fallback used for the CWC21 review.

## Synthesis

CWC21/Q38FI2 is the T. brucei ortholog-like representative of the CWC21/Cwf21 spliceosome-factor family. The 2009 SmD1 tandem-affinity proteomics study recovered U5-Cwc21 as a spliceosome-associated protein, then reciprocally tagged U5-Cwc21 and showed that it preferentially copurified U5 snRNA, identifying it as a U5 snRNP-specific factor. The same study localized most PTP-tagged U5-Cwc21 to the nucleus with a smaller cytoplasmic signal and showed by RNAi that depletion of U5-Cwc21 impaired both the rare cis-splicing reaction and spliced-leader trans-splicing.

The nuclear localization was independently reinforced by the 2017 T. brucei nuclear proteome, whose S1B table contains Tb927.9.3480 with a nuclear enrichment score of 6.44903230942062 and a Welch-test p-value of 4.82052246073439e-05. TrypTag later localized both N- and C-terminally tagged Tb927.9.3480/CWC21 to the nucleoplasm in live genome-wide microscopy records, with the N-terminal tag also called as cytoplasm.

Q38FI2 has the Cwf21/Cwc21 domain signatures InterPro IPR013170, Pfam PF30328, and SMART SM01115. The UniProt record has no PANTHER cross-reference, so CWC21 is not currently a TriTrypDB no-IBA case caused by terminal taxon export or species coverage.
