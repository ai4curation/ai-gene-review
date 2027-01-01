# ME49 ENR in apicoplast fatty acid synthesis

Checked 2027-01-01 08:22 UTC against main at `42becc61cfb5fe95688a24ae38bf38713609016a`. Session history is `history/modules/type_ii_fatty_acid_synthesis/2027-01-01T082042Z-codex-105cfc.yaml`.

- Afanador et al. describe the physiological reduction of trans-2-enoyl-ACP. Their kinetics on recombinant TgENR used crotonyl-CoA and NADH. Native ACP-linked chain-length preference remains open. All three member quotes and the NADH assay quote match the cached full text. [Afanador et al.](https://pubmed.ncbi.nlm.nih.gov/24295325/)
- Figure 2c localizes endogenous ENR to the tachyzoite apicoplast. The specimen strain is unspecified. The quote matches the verified signed excerpt. Rerunning the gene review’s sequence comparison reproduced the complete 417-residue RH–ME49 match. [Ferguson et al.](https://pubmed.ncbi.nlm.nih.gov/15821140/)
- The ligand-bound structure supports triclosan binding. The quoted sentence matches the cached abstract. [Muench et al.](https://pubmed.ncbi.nlm.nih.gov/17327670/)
- The PTHR43159 review assigns GO:0004318 family-wide. The ENR member cites the assay and localization papers directly, and the module evidence links the completed gene review.
- Strict `just validate TOXGM ENR`, module validation, quote validation, rendering and history validation passed. The four module warnings match main. All seven edited quotes were checked against the cited text or signed excerpt.
- Trial merges applied cleanly alongside the FabD and FabG changes. The trial with #5076 reproduced the nine conflict blocks present on main.

| Receipt | SHA-256 |
| --- | --- |
| Module | `ed23deb1ee8a7eff1d844c8ab6aff05b7b6297b9273771c934031fea2d75fe5d` |
| Module validation | `a77197182b3719e7bbadcdebcefc6905fd4350cb3ea2f91b88248230357ba1a1` |
| Strict ENR validation | `2a6bf50b1a48c0cdfa9e14f72258be16e9eac26e4c0e237ed2467734f8f460fc` |
| Quote validation | `c932d048d34be6d41e9a4bb087dac15bc9bfe5930b25e374fdb3783800061702` |
