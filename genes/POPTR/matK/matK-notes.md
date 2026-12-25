# matK notes

- Fetched with `just fetch-gene POPTR matK`.
- Curated as chloroplast maturase K. The cytoplasm ARBA-style localization is modified to chloroplast; RNA splicing/mRNA processing are accepted, and RNA binding is added from the UniProt reviewed entry as the molecular function supporting intron maturase activity.

- Addressed PR #469 review on 2026-05-10: added NEW GO:0008033 tRNA processing from the UniProt KW/DR line and included it in core_functions. Also changed NEW annotation original_reference_id values from file: references to GO_REF:0000120.

- Addressed PR #469 re-review on 2026-05-10: RNA binding support now uses the biological MatK group II intron splicing function text rather than the raw UniProt GO cross-reference line.

## 2026-12-25 — MatK substrates and annotation sources

The black cottonwood GOA snapshot and a fresh QuickGO query for A4GYP0 contain the same four annotation identities. The two additional terms in the earlier notes appear as keyword annotations in the UniProt flat file. The evidence below supports them by similarity in black cottonwood.

Purified mustard MatK bound the pre-tRNA substrate in vitro [PMID:7537369 "Both gel-shift and UV-crosslinking experiments revealed preferential binding to the trnK precursor transcript."]. Tobacco MatK associates with several parts of its host intron [PMID:20133623 "Mapping analyses of RNA binding sites revealed MatK to recognize multiple regions within the trnK intron."]. Co-overexpression of tobacco trnK and matK increased the abundance of the spliced tRNA. Both components vary in that experiment [PMID:39074058 "a trnK-matK over-expressor exhibited elevated levels of the spliced tRNA-K(UUU)."].

The rice protein enhanced splicing of one tested coding precursor. The comparison with rpl2 limits the inference to particular substrates [PMID:32185246 "increases efficiency of group IIA intron self-splicing for the second intron of rps12 but not the group IIA intron of rpl2."].

### Mapping excerpts

The ARBA output records the source of the cytoplasm annotation. [UniProt ARBA00026971](https://rest.uniprot.org/arba/ARBA00026971.json)

{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}

The GO external2go tables give the following keyword and location mappings. [Keyword table](https://current.geneontology.org/ontology/external2go/uniprotkb_kw2go) · [Location table](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

UniProtKB-KW:KW-0694 RNA-binding > GO:RNA binding ; GO:0003723
UniProtKB-KW:KW-0819 tRNA processing > GO:tRNA processing ; GO:0008033
UniProtKB-SubCell:SL-0049 Chloroplast > GO:chloroplast ; GO:0009507
