# CFAP157 evidence notes

## Human cilia and the mouse donor

The [HPA v24 CFAP157 fallopian-tube record](https://v24.proteinatlas.org/ENSG00000160401-CFAP157/tissue/fallopian+tube), accessed 2026-12-21, reports for antibody HPA021786: “Multiplex immunofluorescence staining of ciliated cells in fallopian tube shows signal overlap in cilia axoneme.” The multiplex panel records >75% overlap for the axoneme and no antibody overlap with the basal body marker. This panel concerns differentiated epithelial cilia. It does not resolve the distribution of CFAP157 in a human spermatid.

On 2026-12-21, QuickGO returned mouse Q0VFX2 IDA microtubule binding, IMP sperm axoneme assembly, and IDA located_in ciliary basal body from PMID:27965440. QuickGO assigns the mouse Q0VFX2 GO:0008017 enables IDA (PMID:27965440, 2017-04-28) to UniProt. GO_Central assigned the distinct mouse IBA. The mouse accession and Ensembl ENSMUSP00000099877 represent the same donor. PANTHER places human and mouse in SF1, joining at a speciation with 68% identity over 458 aligned columns.

[Weidemann et al., PMID:27965440](https://doi.org/10.1242/dev.139626) examined two mouse mutant alleles. The sperm flagellar midpiece contained loops and extra axonemal profiles. Their results do not distinguish folding of a single axoneme from excess nucleation in every case. Figure 1E places tagged CFAP157 beside the ciliary base in IMCD3 cells by overlap with γ-tubulin. Figure 1F shows corresponding puncta in Xenopus multiciliated epidermal cells. In Figure 2A, tagged CFAP157 co-immunoprecipitated with TUBA4A, TUBB5 and CEP350 from cell lysates. The authors allow indirect association. The experiment did not test binding to an assembled microtubule. The Human Protein Atlas observations in the paper and the newer fallopian-tube multiplex record concern epithelial tissue. Neither shows basal-body activity in human sperm.

Figures 1E and 1F localize tagged CFAP157 in mouse IMCD3 cells and Xenopus multiciliated epidermis, respectively. Figure 2A co-recovers TUBA4A, TUBB5 and CEP350 with HA-tagged CFAP157ΔPEST in transfected CHO cells. The reported full-length construct gave similar results (data not shown). This assay leaves direct binding to either tubulin subunits or the assembled polymer open. The validated contiguous excerpts are attributed to the paper. [Weidemann et al., Figures 1–2](https://doi.org/10.1242/dev.139626)

HPA v24 lists the following multiplex readouts for HPA021786 in fallopian tube (channel names and values transcribed in display order).

| Channel | Antibody overlap |
| --- | --- |
| Cilia axoneme | >75% |
| Cilia basal body | No antibody overlap |

HPA v24 grades HPA021786 Enhanced for normal-tissue IHC and Approved for ICC/IF in ciliated cell lines. The tissue-expression reliability score is Enhanced. The fallopian-tube multiplex table reports channel overlap separately. [HPA v24 antibody validation](https://v24.proteinatlas.org/ENSG00000160401-CFAP157/summary/antibody) · [Versioned XML](https://v24.proteinatlas.org/ENSG00000160401.xml)

The single antibody detected the axoneme in differentiated human fallopian-tube cells but gave no basal-body overlap in that panel. A negative result there limits the human observation to the axoneme. The basal-body location is inferred separately from tagged-protein imaging in mouse and Xenopus.

## Family and model scope

QuickGO returned 650 human records for exact GO:0005930, including CFAP43, CFAP206 and SPAG6. Neither human Q5JU67 nor mouse Q0VFX2 had this term in the accession-specific query. Human DNAH6 returned an axoneme record in the same query. QuickGO defines the axoneme as the bundle of microtubules and associated proteins at the core of a cilium or flagellum. Its human epithelial localization is independent of the evidence for the basal body. The production GO-CAM activity index contains no entry for Q5JU67 or CFAP157. The motile-cilium dynein-arm assembly module concerns assembly of dynein arms by ZMYND10 and CFAP298. The CFAP157 experiments establish neither that step nor an ordered reaction with CEP350. The molecular contribution to axoneme organization remains open.

Perplexity was unavailable in the retained runtime. Manual research covered the Weidemann Results and Discussion, the HPA tissue panel, the reviewed UniProt record, mouse GOA and the release-19 PAINT tree. The chromosome-9 sequence and MGC transcript reports on UniProt provide sequence provenance.

The three GO:0036064 source rows use two relations. The transfer of location is supported. PAINT's stronger is_active_in relation requires evidence that the molecule acts there. The same-term validator reports the difference, so the review remains DRAFT.
