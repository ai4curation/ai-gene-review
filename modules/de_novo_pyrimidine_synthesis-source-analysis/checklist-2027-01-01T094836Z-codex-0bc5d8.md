# Iowa II CTP synthase at the UTP amination step

Checked 2027-01-01 09:50 UTC against main at `5cc1b304bfcf34431ba81dfa87f12d926ab72c1e`. History record `history/modules/de_novo_pyrimidine_synthesis/2027-01-01T094836Z-codex-0bc5d8.yaml`.

- Table 1 identifies cgd5_1710, and the real-time PCR results place CTPS in expression subset 1. Both quotations match signed full-text excerpts. The Iowa II assignment comes from the locus and strain in UniProt Q5CRS1. [Mullapudi et al.](https://pubmed.ncbi.nlm.nih.gov/17212834/)
- Q5CRS1 carries both the CTP synthase N-terminal domain and the glutamine amidotransferase domain. The PTHR11550 review assigns CTP synthase activity (GO:0003883) family-wide. The experimental enzyme assay included in the module used recombinant *P. falciparum* protein. Catalytic activity remains a prediction for Q5CRS1. [Yuan et al.](https://pubmed.ncbi.nlm.nih.gov/16051382/)
- *C. parvum* depends on salvage for pyrimidines. Its participant entry is confined to the downstream UTP-to-CTP reaction. [Striepen et al.](https://pubmed.ncbi.nlm.nih.gov/14973196/)
- The cytosol entry is supported by purification of budding yeast Ura8 from that fraction. The compartment of Iowa II CTP production remains unresolved. [Nadkarni et al.](https://pubmed.ncbi.nlm.nih.gov/7559626/)
- Strict gene validation, module validation, history validation and rendering passed. All 71 module quotations verified. Module validation reported zero warnings on main and on this revision. The file-level trial with #5076 retained both Q5CRS1 and PTN000167473 and reproduced the same two conflict blocks seen on main.

| Validated artifact or output | SHA-256 |
| --- | --- |
| Module | `90da79359989ed57bb360b00c128b951f4174ce35f4884edb89a17b31a416d89` |
| Module validation | `2b959214d6a3dfcf0e7d391c30b523046a49a298c1eb2166dfa23de7a0a74b07` |
| Gene validation | `e0be7ed6ce2805a1c047dcf8abdb7a8678d3fd0f1797094077dd8fc111ac875c` |
| Quote validation | `956dab319ef910454e17de65351b45cc5dde50fb0209e088e652b81a6109038b` |
