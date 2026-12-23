# CFAP157 evidence notes

## Human cilia and the mouse donor

The [HPA v24 CFAP157 fallopian-tube record](https://v24.proteinatlas.org/ENSG00000160401-CFAP157/tissue/fallopian+tube), accessed 2026-12-21, reports for antibody HPA021786: “Multiplex immunofluorescence staining of ciliated cells in fallopian tube shows signal overlap in cilia axoneme.” The multiplex panel records >75% overlap for the axoneme and no antibody overlap with the basal body marker. This panel concerns differentiated epithelial cilia. It does not resolve the distribution of CFAP157 in a human spermatid.

On 2026-12-21, QuickGO returned mouse Q0VFX2 IDA microtubule binding, IMP sperm axoneme assembly, and IDA located_in ciliary basal body from PMID:27965440. The mouse accession and Ensembl ENSMUSP00000099877 represent the same donor. PANTHER places human and mouse in SF1, joining at a speciation with 68% identity over 458 aligned columns.

[Weidemann et al., PMID:27965440](https://doi.org/10.1242/dev.139626) examined two mouse mutant alleles. The sperm flagellar midpiece contained loops and extra axonemal profiles. Their results do not distinguish folding of a single axoneme from excess nucleation in every case. Figure 1E places tagged CFAP157 beside the ciliary base in IMCD3 cells by overlap with γ-tubulin. Figure 1F shows corresponding puncta in Xenopus multiciliated epidermal cells. In Figure 2A, tagged CFAP157 co-immunoprecipitated with TUBA4A, TUBB5 and CEP350 from cell lysates. The authors allow indirect association. The experiment did not test binding to an assembled microtubule. The Human Protein Atlas observations in the paper and the newer fallopian-tube multiplex record concern epithelial tissue. Neither shows basal-body activity in human sperm.

**Checked primary-source passages.** The Figure 1E legend in PMID:27965440 identifies the construct and compartment: “Localisation of CFAP157-GFP protein at the basal body of IMCD3 cells”. Figure 2A used HA-tagged CFAP157ΔPEST in a co-immunoprecipitation assay. In the corresponding Results, the authors describe “A direct or indirect interaction of CFAP157 with tubulins and CEP350”. This distinguishes associations in lysate from binding to a microtubule polymer.

Weidemann et al., Results for Figure 1F: “Consistently, GFP-labelled CFAP157 expressed in Xenopus embryos … multiciliated epidermal cells, … basal bodies”. The tagged protein in Xenopus epidermis overlapped with γ-tubulin. Results for Figure 2A: “Co-immunoprecipitation assays using CHO cells … CFAP157 with TUBA4A, TUBB5 and CEP350”. This was a lysate co-immunoprecipitation in transfected cells.

HPA v24 lists the following multiplex readouts for HPA021786 in fallopian tube (channel names and values transcribed in display order).

| Channel | Antibody overlap |
| --- | --- |
| Cilia axoneme | >75% |
| Cilia basal body | No antibody overlap |

## Family and model scope

QuickGO returned 650 human records for exact GO:0005930, including CFAP43, CFAP206 and SPAG6. Neither human Q5JU67 nor mouse Q0VFX2 had this term in the accession-specific query. Human DNAH6 returned an axoneme record in the same query. QuickGO defines the axoneme as the bundle of microtubules and associated proteins at the core of a cilium or flagellum. Its human epithelial localization is independent of the evidence for the basal body. The production GO-CAM activity index contains no entry for Q5JU67 or CFAP157. The motile-cilium dynein-arm assembly module concerns assembly of dynein arms by ZMYND10 and CFAP298. The CFAP157 experiments establish neither that step nor an ordered reaction with CEP350. The molecular contribution to axoneme organization remains open.

Perplexity was unavailable in the retained runtime. Manual research covered the Weidemann Results and Discussion, the HPA tissue panel, the reviewed UniProt record, mouse GOA and the release-19 PAINT tree. The chromosome-9 sequence and MGC transcript reports on UniProt provide sequence provenance.

The three GO:0036064 source rows use two relations. The transfer of location is supported. PAINT's stronger is_active_in relation requires evidence that the molecule acts there. The same-term validator reports the difference, so the review remains DRAFT.
