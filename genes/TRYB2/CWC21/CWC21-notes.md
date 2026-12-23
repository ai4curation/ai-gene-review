# CWC21 - Trypanosoma brucei TREU927 - curation notes

## Scope

- UniProt Q38FI2 is reviewed as CWC21_TRYB2. The current TREU927 locus is Tb927.9.3480; the older ORF name in UniProt and GOA is Tb09.160.2110. TrypTag's live record for Tb927.9.3480 lists alias Tb09.160.2110, product CWC21, description U5Cwc21 small nuclear ribonucleoprotein, and UniProt ID Q38FI2.
- `just deep-research-falcon TRYB2 Q38FI2 --alias CWC21 --fallback perplexity-lite` could not run in this environment on 2026-12-05 because the deep-research client exposed only `claude_code`; neither `falcon` nor `perplexity` was available. The manual fallback is in `CWC21-deep-research-manual.md`.

## Evidence

- PMID:19429779 cached only an abstract locally, so I read the PMCID:PMC2708463 full text manually. PTP-tagged U5-Cwc21 coprecipitated efficiently and predominantly with U5 snRNA.
- PMID:19429779 full text: U5-Cwc21 RNAi caused defects in both cis-splicing and trans-splicing.
- PMID:19429779 full text: U5-Cwc21 immunofluorescence placed the protein predominantly in the nucleus, with a smaller cytoplasmic pool.
- PMID:28727848 S1 Table was downloaded from `https://doi.org/10.1371/journal.pone.0181884.s002` and inspected. Goos 2017 S1B Table lists Tb927.9.3480 with p-value 4.82052246073439e-05 and NES 6.44903230942062 in the nuclear proteome.
- TrypTag live JSON for Tb927.9.3480 lists Q38FI2 with N-terminal nucleoplasm, strong and cytoplasm localizations and C-terminal nucleoplasm, 50% localization.

## Annotation decisions

- Accept `GO:0000398` mRNA splicing, via spliceosome. U5-Cwc21 is a U5 snRNP-associated protein recovered in the SmD1 spliceosomal proteomics experiment, and its depletion impairs both splicing modes assayed in the 2009 paper.
- Modify `GO:0097525` spliceosomal snRNP complex to `GO:0005682` U5 snRNP. The same paper's reciprocal U5-Cwc21 pulldown directly resolved the associated U-rich snRNA as U5.
- Accept the `GO:0005634` nucleus rows and the TrypTag `GO:0005654` nucleoplasm row. The directed 2009 localization, the 2017 nuclear proteome, and the 2023 TrypTag record agree.
- Mark `GO:0005737` cytoplasm as too general under the eukaryotic cytoplasm policy because GOA also carries a direct `GO:0005829` cytosol row supported by the same 2009 localization. Keep the cytosol row as non-core because the functionally characterized splicing-factor pool is nuclear.

## PANTHER

- Q38FI2 has InterPro IPR013170, Pfam PF30328, and SMART SM01115 entries for the Cwf21/Cwc21 domain, but its UniProt record has no DR PANTHER line and `just fetch-gene` reported no PANTHER family. No candidate PAINT request is recorded because there is no current PANTHER family or PTN node to correct.
