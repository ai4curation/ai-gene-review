# xylR Gene Review Notes

## Identity And Organism Context

- Requested target: `genes/PSEPK/xylR`, but the canonical reviewed accession recovered for `xylR` is `P06519`, where UniProt explicitly records `OG   Plasmid TOL pWW0.` and `OX   NCBI_TaxID=303;` [source: file:PSEPK/xylR/xylR-uniprot.txt "OG Plasmid TOL pWW0."] [source: file:PSEPK/xylR/xylR-uniprot.txt "OX NCBI_TaxID=303;"].
- The xylR literature is therefore anchored to the plasmid-borne TOL regulator from the `P. putida` mt-2 lineage, not to the native KT2440 chromosome "Genetic, functional and sequence analysis of the xylR and xylS regulatory genes of the TOL plasmid pWW0." (PMID:2430049) (Genetic, functional and sequence analysis of the xylR and xylS regulatory genes of the TOL plasmid pWW0).
- KT2440 is still a relevant experimental host for this system, because later work explicitly studies `Pseudomonas putida KT2440 pWW0` [source: PMID:16085802 "Toluene degradation in Pseudomonas putida KT2440 pWW0 plasmid is subjected to catabolite repression."] (Integration of signals through Crc and PtsN in catabolite repression of Pseudomonas putida TOL plasmid pWW0).

## Core Biological Role

- `xylR` is the positive transcriptional regulator of the TOL plasmid `xyl` operons for toluene/xylene utilization [source: PMID:2993247 "The xylR gene is a regulatory gene on the TOL plasmid, which acts in a positive manner on xyl operons for degradation of toluene and xylenes in Pseudomonas putida."] (Determination of the transcription initiation site and identification of the protein product of the regulatory gene xylR for xyl operons on the TOL plasmid).
- The reviewed UniProt entry summarizes the same regulatory scope and notes induction by aromatic effectors: `In the presence of m-xylene or m-methylbenzyl alcohol XylR activates both the xylCMABN operon and the regulatory gene xylS` [source: file:PSEPK/xylR/xylR-uniprot.txt "In the presence of m-xylene or m-methylbenzyl alcohol XylR activates both the"].
- `xylR` encodes a 566 aa, ~67 kDa protein [source: PMID:3169574 "The 1698-bp sequence for a 566-amino acid (aa) protein (Mr 63741) was identified as the XylR-encoding sequence."] (Nucleotide sequence of the regulatory gene xylR of the TOL plasmid from Pseudomonas putida) [source: PMID:2993247 "The product of the xylR gene was identified by the maxicell system as a protein with an approximate molecular weight of 67,000."] (Determination of the transcription initiation site and identification of the protein product of the regulatory gene xylR for xyl operons on the TOL plasmid).

## Mechanism

- XylR is an NtrC/NifA-like enhancer-binding regulator with a central sigma-factor interaction region and a C-terminal DNA-binding region [source: PMID:3169574 "The central region of XylR (aa 234-473) corresponds to the region that was proposed to interact with RNA polymerase having a sigma factor, NtrA"] (Nucleotide sequence of the regulatory gene xylR of the TOL plasmid from Pseudomonas putida) [source: PMID:3169574 "The C-terminal region (aa 515-558) has a putative DNA-binding structure."] (Nucleotide sequence of the regulatory gene xylR of the TOL plasmid from Pseudomonas putida).
- UniProt also marks the ATP-binding and DNA-binding features directly: `FT   BINDING         263..270` / `ligand="ATP"` and `FT   DNA_BIND        534..553` [source: file:PSEPK/xylR/xylR-uniprot.txt "BINDING 263..270"] [source: file:PSEPK/xylR/xylR-uniprot.txt "/ligand= ... ATP"] [source: file:PSEPK/xylR/xylR-uniprot.txt "DNA_BIND 534..553"].
- ATP is mechanistically relevant because activation involves ATP-dependent multimerization of XylR at upstream activating sequences (UAS) [source: PMID:9489676 "The addition of ATP, known to trigger multimerization of the regulator at the UAS, enhanced the repression of Pr by XylR."] (Activation of the toluene-responsive regulator XylR causes a transcriptional switch between sigma54 and sigma70 promoters at the divergent Pr/Ps region of the TOL plasmid).
- Activated XylR drives a promoter switch: it activates the sigma54-dependent `Ps` promoter while repressing the divergent `Pr` promoter [source: PMID:9489676 "These results support the notion that activation of XylR by aromatic inducers in vivo triggers a transcriptional switch between Pr and Ps."] (Activation of the toluene-responsive regulator XylR causes a transcriptional switch between sigma54 and sigma70 promoters at the divergent Pr/Ps region of the TOL plasmid).

## Regulatory Context

- Catabolite repression acts on the TOL system partly by reducing translation of `xylR` and `xylS` [source: PMID:20529863 "This study reports that Crc binds to sites located at the translation initiation regions of the mRNAs coding for XylR and XylS"] (The Crc global regulator inhibits the Pseudomonas putida pWW0 toluene/xylene assimilation pathway by repressing the translation of regulatory and structural genes).
- In KT2440 carrying pWW0, the global regulators Crc and PtsN modulate XylR-dependent expression from `Pu`/`Ps` [source: PMID:16085802 "Pu and P(S1) promoters of the pWW0 TOL plasmid are down-regulated in vivo during exponential growth in rich medium."] (Integration of signals through Crc and PtsN in catabolite repression of Pseudomonas putida TOL plasmid pWW0).

## GO Assessment

- `GO:0043565 sequence-specific DNA binding`: strong keep. Supported by the C-terminal DNA-binding structure and the UAS-binding regulatory mechanism [source: PMID:3169574 "The C-terminal region (aa 515-558) has a putative DNA-binding structure."] (Nucleotide sequence of the regulatory gene xylR of the TOL plasmid from Pseudomonas putida) [source: PMID:9489676 "which overlap the upstream activating sequences (UAS) for XylR"] (Activation of the toluene-responsive regulator XylR causes a transcriptional switch between sigma54 and sigma70 promoters at the divergent Pr/Ps region of the TOL plasmid).
- `GO:0006355 regulation of DNA-templated transcription`: real but too broad. `GO:0045893 positive regulation of DNA-templated transcription` is a better primary BP term because XylR is mainly an activator of `Pu`/`Ps`, even though it also participates in autoregulatory repression at `Pr`.
- `GO:0005524 ATP binding`: mechanistically valid, but generic and less biologically informative than the activator function.
- Missing terms worth adding:
  - `GO:0141097 ligand-modulated transcription activator activity`
  - `GO:0042203 toluene catabolic process`
  - `GO:0042184 xylene catabolic process`

## Review Position

- This review should explicitly state that the curated protein is the plasmid-borne `xylR` regulator (`P06519`, taxon 303) placed under the `PSEPK` folder only because the request was framed around the KT2440 project bucket.


## 2026-12-18 — final calibration boundary review

P06519 remains the pWW0 XylR from the mt-2 lineage (taxon 303), reviewed in this PSEPK folder for the KT2440(pWW0) experimental context. It is outside the native KT2440 chromosomal TF census. The existing alternative_records, record-evidence and sequence-comparison artifacts are unchanged; the A0A1L7N7J0 reference-proteome candidate has not been promoted to the same locus.

Withdrew the two authored NEW proposals GO:0042203 toluene catabolic process and GO:0042184 xylene catabolic process, and removed them from core directly_involved_in. XylR regulates expression of the enzymes; it does not carry out those reactions. The toluene/xylene upper pathway remains regulated biological context in the description and notes. Original GOA rows are retained. ATP binding is core mechanistic work and changes from KEEP_AS_NON_CORE to ACCEPT.

The original regulation IEA maps through IPR002078, whose description was checked at https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002078/ on 2026-12-18:

> Some bacterial regulatory proteins activate the expression of genes from promoters recognised by core RNA polymerase associated with the alternative sigma-54 factor.

That source supports the existing positive-transcription-regulation refinement. It does not establish the negative sign. The separate primary [PMID:9489676](https://pubmed.ncbi.nlm.nih.gov/9489676/) abstract describes Pr autorepression, so GO:0045892 is proposed as NEW/TAS. In vitro experiments used the constitutively active N-terminal deletion XylRdeltaA, alongside in vivo observations in P. putida(pWW0). These are not purified full-length ligand-binding measurements. The source remains abstract-only; it was not refreshed or manually edited.

Provider reports are preserved as literature guides, not independent experimental corroboration. No KT2440-only regulatory sidecar is created because its identity class requires a KT2440 locus and taxon160488. Pu/Ps activation and Pr repression remain explicit in the review and this primary-source account rather than coercing the plasmid protein into the wrong identity.
