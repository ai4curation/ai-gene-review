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

## Primary evidence for U5 membership and localization

- The tagged protein associates predominantly with U5 snRNA. A minor specific U2 signal also coprecipitates. [source: PMID:19429779 "Extracts were prepared from cells expressing the spliceosomal proteins SmD1, LSm2, U1A, PRP4, U5-40K, and U5-Cwc21 as C-terminals PTP fusions."] (Fig. 2) [source: PMID:19429779 "The pulldown of the PTP-tagged version of this protein coprecipitated efficiently and predominantly the U5 snRNA, identifying it as another U5 snRNP-specific protein (Fig. 2, lanes 13 and 14)."] [source: PMID:19429779 "Interestingly, the pulldown of U5-Cwc21 but not that of the U5-40K orthologue coprecipitated a minor but specific amount of U2 snRNA (Fig. 2, compare lanes 11 and 13)."] The assays establish complex association, leaving the direct molecular activity open. The genetic evidence covers both splicing modes. [source: PMID:19429779 "The RNAi cell lines were derived from the 29-13 strain and were selected as published previously (41)."] [source: PMID:19429779 "Together, these results show that LSm2 and U5-Cwc21 are essential cis- and trans-splicing factors required for parasite growth."]
- [source: PMID:28727848 "Nuclei of procyclic Trypanosoma brucei Lister 427 cells were purified in four independent experiments essentially as described in [10,16]."] S1A row 32 identifies Tb927.9.3480 with 15 peptides, four nuclear LFQ values and four missing whole-cell values. S1B D32 (measured NES) is empty. E32 (imputed NES) is 6.44903230942062. The earlier journal entry reports this number without its imputation qualification.
- [source: PMID:36804636 "We generated cell lines and microscopy data in the procyclic life cycle stage by endogenous N- or C-terminal tagging, using the workflow outlined in the project announcement12."] [source: PMID:36804636 "We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74."] TableS3 A2942 identifies Tb927.9.3480. N2942 records `nucleoplasm[50%]` for the C-terminal fusion and Y2942 records `nucleoplasm[strong],cytoplasm` for the N-terminal fusion. The directed localization study also found a smaller cytoplasmic pool. [source: PMID:19429779 "U5-Cwc21 is also predominantly localized in the nucleus; however, we consistently found some of the protein in the cytoplasm, indicating that this protein may have functions in addition to its role as a component of the U5 snRNP."]

The earlier cytosol decision is now unresolved. In Fig. 4 the anti-protein A panel shows an extranuclear signal. The text describes its location as cytoplasm [source: PMID:19429779 "U5-Cwc21 is also predominantly localized in the nucleus; however, we consistently found some of the protein in the cytoplasm, indicating that this protein may have functions in addition to its role as a component of the U5 snRNP."]. In the independent atlas the N-terminal fusion likewise reads `nucleoplasm[strong],cytoplasm` [PMID:36804636, TableS3 A2942 and Y2942, Tb927.9.3480]. Together these support a secondary cytoplasmic pool. Neither observation resolves cytosol specifically.
