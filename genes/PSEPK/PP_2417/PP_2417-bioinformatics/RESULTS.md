# Candidate substrate of the PP_2418–PP_2416 importer

PP_2418 (binding protein), PP_2417 (permease) and PP_2416 (ATPase) are consecutive reverse-strand genes in KT2440. PP_2418 overlaps PP_2417 by four nucleotides. PP_2416 shares 141 identical residues over 252 aligned residue pairs with S. meliloti CbtL (Q92XA4). Both ATPases carry the PF00005 ABC ATPase domain. The arrangement matches the binding protein, permease and ATPase order of the S. meliloti cbtJKL locus. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_2418+ppu:PP_2417+ppu:PP_2416) · [S. meliloti locus records](https://rest.kegg.jp/get/sme:SM_b20056+sme:SM_b20057+sme:SM_b20058)

## Sequence comparison

PP_2418 shares 172 identical residues over 333 aligned residue pairs with S. meliloti CbtJ (Q92XA6). PP_2417 shares 220 over 336 with CbtK (Q92XA5). Both proteins are closer to the corresponding CbtJKL components than to the tested E. coli cobalamin and ferric dicitrate importer components. Cheng et al. measured reduced radiocobalt accumulation in S. meliloti cbtJKL mutants. The measurement concerns the importer as a whole. It does not measure cobalt binding by isolated KT2440 PP_2418 or establish whether the imported cobalt is delivered as a complex. [Cheng et al.](https://pubmed.ncbi.nlm.nih.gov/21725018/)

| Target | Comparator | Identical | Aligned residue pairs | Target length | Comparator length |
|---|---|---:|---:|---:|---:|
| Q88K73 | E. coli BtuF (P37028) | 70 | 247 | 364 | 266 |
| Q88K73 | S. meliloti CbtJ (Q92XA6) | 172 | 333 | 364 | 355 |
| Q88K73 | E. coli FecB (P15028) | 77 | 262 | 364 | 300 |
| Q88K74 | E. coli BtuC (P06609) | 127 | 311 | 339 | 326 |
| Q88K74 | S. meliloti CbtK (Q92XA5) | 220 | 336 | 339 | 347 |
| Q88K74 | E. coli FecC (P15030) | 116 | 325 | 339 | 332 |
| Q88K74 | E. coli FecD (P15029) | 123 | 309 | 339 | 318 |
| Q88K75 | S. meliloti CbtL (Q92XA4) | 141 | 252 | 262 | 266 |

E. coli BtuF and BtuCD are controls for intact vitamin B12 recognition and ATP-dependent uptake. BtuF has a B12-bound structure and BtuCD-F transports cobalamin in proteoliposomes. The comparison supports a CbtJKL-like role by sequence and gene order, without demonstrating the native ligand. [BtuF structure](https://pubmed.ncbi.nlm.nih.gov/12475936/) · [BtuCD-F reconstitution](https://pubmed.ncbi.nlm.nih.gov/16331991/)

## Proteome-wide comparison

Cheng et al. name the S. meliloti genes smb20056, smb20057 and smb20058 cbtJ, cbtK and cbtL, respectively. The strain 1021 locus records map SM_b20056 to Q92XA6, SM_b20057 to Q92XA5 and SM_b20058 to Q92XA4. [Cheng et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3165532/) · [Locus records and UniProt cross-references](https://rest.kegg.jp/get/sme:SM_b20056+sme:SM_b20057+sme:SM_b20058)

Searching all 5,527 KT2440 proteome sequences with CbtJ, CbtK and CbtL ranked PP_2418, PP_2417 and PP_2416 first, respectively. The first three matches per donor are shown below with local BLOSUM62 alignment scores. The reverse search tests competing candidates across KT2440. It does not prove one-to-one orthology or identify the substrate in KT2440. PP_2418 also matches PTHR30535:SF7, named iron(III) dicitrate-binding protein. Its own FecB-family domain and the discrepant label keep an iron chelate among the alternatives.

```text
Native proteome: 5527 sequences
Q92XA6	Q88K73:868	Q88DX9:148.5	Q88QG7:120
Q92XA5	Q88K74:1095.5	Q88DY0:490	Q88JQ5:280
Q92XA4	Q88K75:666	Q88DY1:426.5	Q88JQ7:364.5
```

Run the comparison script with `--rank-proteome KT2440.fasta.gz`. It scores complete donor sequences against every entry by local alignment using BLOSUM62, gap opening −10 and extension −0.5. The SHA-256 of the decompressed FASTA was `06c052069cbf914a93494ef6e144ab72266df002fa892ceec88de2b030999bb3`. [UniProt reference proteome UP000000556](https://rest.uniprot.org/uniprotkb/stream?query=proteome%3AUP000000556&format=fasta&compressed=true)

The second-ranked candidates form another KT2440 locus. Q88DX9 (PP_4689) is annotated as a heme-binding receptor, Q88DY0 (PP_4688) as its permease and Q88DY1 (PP_4687, HmuV) as its ATPase. These raw local alignment scores depend on alignment length. The donor-to-proteome ranking does not test reciprocal best hits in the donor proteome. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_4689+ppu:PP_4688+ppu:PP_4687)

## PANTHER graft

PANTHER v20 node PTN002020428 is an internal speciation node in PTHR30472:SF67. It lists vitamin transport positively and siderophore-iron import into cell with NOT. The KT2440 TreeGrafter row assigns siderophore-iron import positively using this node. The four leaves include Shewanella BtuC and P. aeruginosa PA2914. The origin of the displayed vitamin label is examined against the node assertions below. [PANTHER treeinfo](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30472)

```text
PANTHER release 20
PTN002020428 INTERNAL SPECIATION PTHR30472:SF67
(REVIEWED)-GO:0006826=iron ion transport(NOT)
(REVIEWED)-GO:0051641=cellular localization(NOT)
(REVIEWED)-GO:0009987=cellular process(NOT)
(REVIEWED)-GO:0098771=inorganic ion homeostasis(NOT)
(REVIEWED)-GO:0051179=localization(NOT)
(REVIEWED)-GO:0180060=siderophore-dependent iron import pathway(NOT)
(REVIEWED)-GO:1901678=iron coordination entity transport(NOT)
(REVIEWED)-GO:0051234=establishment of localization(NOT)
(REVIEWED)-GO:0048878=chemical homeostasis(NOT)
(REVIEWED)-GO:0000041=transition metal ion transport(NOT)
(REVIEWED)-GO:0019725=cellular homeostasis(NOT)
(REVIEWED)-GO:0050801=monoatomic ion homeostasis(NOT)
(REVIEWED)-GO:0055082=intracellular chemical homeostasis(NOT)
(REVIEWED)-GO:0006879=intracellular iron ion homeostasis(NOT)
(REVIEWED)-GO:0055080=monoatomic cation homeostasis(NOT)
(REVIEWED)-GO:0042592=homeostatic process(NOT)
(REVIEWED)-GO:0006812=monoatomic cation transport(NOT)
(REVIEWED)-GO:0098657=import into cell(NOT)
(REVIEWED)-GO:0006811=monoatomic ion transport(NOT)
(REVIEWED)-GO:0006873=intracellular monoatomic ion homeostasis(NOT)
(REVIEWED)-GO:0006810=transport(NOT)
(REVIEWED)-GO:0033214=siderophore-iron import into cell(NOT)
(REVIEWED)-GO:0033212=iron import into cell(NOT)
(REVIEWED)-GO:0051649=establishment of localization in cell(NOT)
(REVIEWED)-GO:0030003=intracellular monoatomic cation homeostasis(NOT)
(REVIEWED)-GO:0030001=metal ion transport(NOT)
(REVIEWED)-GO:0071705=nitrogen compound transport
(REVIEWED)-GO:0051180=vitamin transport
PTN002020429 SHEON|Gene_OrderedLocusName=SO_1034|UniProtKB=Q8EI19
PTN000766026 STRCO|Gene_OrderedLocusName=SCO7216|UniProtKB=Q9K469
PTN000766027 STRCO|Gene_OrderedLocusName=SCO0997|UniProtKB=Q9EX41
PTN002411957 PSEAE|Gene_OrderedLocusName=PA2914|UniProtKB=Q9HZT3
```

All 26 displayed NOT labels fall within the is_a/part_of ancestry of siderophore-iron import (GO:0033214) or intracellular iron ion homeostasis (GO:0006879), including the terms themselves. In this context the negative transition-metal label is a projection of iron biology and provides no independent evidence about cobalt. The positive vitamin and nitrogen-compound labels are compatible with cobalamin transport. [Iron import ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0033214/ancestors?relations=is_a,part_of) · [Iron homeostasis ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0006879/ancestors?relations=is_a,part_of)

The release 19.0 PAINT IBD.gaf assigns positive siderophore-iron import (GO:0033214, IBD) at PTN001253116 (AN17), an ancestor of the PP_2417 TreeGrafter node PTN002020428 (AN236). Its seeds are P23877, P15030, P15029, P06972 and P23876. The intervening release 19.0 path is AN17 → AN183 → AN227 → AN229 → AN236. The cobalamin transport gain (GO:0015889, IBD) and siderophore-iron import loss (GO:0033214, NOT/IRD) are both at PTN000767081 (AN230), outside the path to AN236. The PTN000767081 cobalamin assertion cites E. coli BtuC (P06609). No direct BP assertion was found at PTN002020428. Its descendant PA2914 has a positive GO:0033214 IBA citing PTN001253116 in QuickGO. The v20 slim display and the pinned node assertions therefore differ. The node assertions support the positive iron transfer as a family inference, while leaving the KT2440 ligand uncertain. The target has only IEA rows, so its gene phylogeny extractor produces no IBA sidecar. [Node-level PAINT assertions](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [PANTHER release 19.0](https://data.pantherdb.org/ftp/sequence_classifications/19.0/) · [PA2914 annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9HZT3)

The second KT2440 locus PP_4689–PP_4687 also resembles a BtuCD-like importer. Sequence-based family labels alone do not identify the transported ligand.

## Biological process terms

GO:0006824 asserts transport of cobalt ions. Import of intact cobalamin would instead be vitamin transport. In S. meliloti, cobalt supplementation rescued cbtJKL mutant growth and loss of cbtJKL reduced radiocobalt accumulation. Those are donor experiments. The three native homologs and the KT2440 cobalamin-responsive leader support testing cobalt and corrinoids without establishing either as the native cargo. The process assigned to the permease is import across plasma membrane (GO:0098739). The soluble receptor contributes to the importer through its predicted complex membership. [Cheng et al.](https://pubmed.ncbi.nlm.nih.gov/21725018/) · [Cobalt ion transport](https://www.ebi.ac.uk/QuickGO/term/GO:0006824) · [Cobalamin transport](https://www.ebi.ac.uk/QuickGO/term/GO:0015889)

## Reproduction

Run `uv run python genes/PSEPK/PP_2417/PP_2417-bioinformatics/compare_importers.py`. It aligns the complete precursors globally using BLOSUM62 with gap opening −10 and extension −0.5. Aligned residue pairs exclude gaps. The final rows are read from the PANTHER tree. The SHA-256 values below identify the amino acid sequences used.

- P06609 · `92da52f43308f0a5bb93bf07b0fa950c4b2f37edcfd2f68c5b2cddaaa20b3422`
- P15028 · `58de62a64e7d2f0c072ae6b2802bb7221a1701fc18683d6c136355fa035f4632`
- P15029 · `e88173aa0bea798b2734b47289db17b32432ac7c624e43bd8732cc31b937a593`
- P15030 · `6104dd8d9ad731a64a7acb45327f5bdf0091e18de7fce54ae5673a7534677e05`
- P37028 · `add20017390e3ba5e88a5c67a0ce84f6beba2507c9f407d0e39c9a0b5c1bf9fe`
- Q88K73 · `ca3abab4ca74e73aeecfef691aa343b2fdb69e40fbdd909e071711d20d86d090`
- Q88K74 · `6b9e3f753ddc38005fcd269f741be59e9672defdd80bc14e50620d50aa7f36a0`
- Q92XA5 · `9f378dfb5947c5aea23a1bbdb40e8f1d1f1014643731bb5fbdff3e01e1dce628`
- Q92XA6 · `d8ae4fbcb9fa8f3fa9244446e2a99c364724d17132339ef98cdf5c5f900b59bd`
- Q88K75 · `8c2c28b8e18e04dd8a242275e69e7dc9337f7c620eff106c9840d4d493057804`
- Q92XA4 · `97fd42c68507befe77c2e9b9c186dae8511028d161034d58cbe397fff25cfa82`

KEGG links KT2440 to the late cobalamin pathway M00122. The organism-to-module export does not list complete corrin-ring modules M00924 or M00925, although individual early-pathway orthologs include PP_4829 (K02229) and PP_3763 (K02228). The leader by itself does not identify the substrate or its chemical form. [KT2440 module links](https://rest.kegg.jp/link/module/ppu) and [KO assignments](https://rest.kegg.jp/link/ko/ppu)

The PP_2418 PANTHER family PTHR30535 is named vitamin B12-binding protein. Its SF7 subfamily is named iron(III) dicitrate-binding protein. These labels identify alternative family ligands and do not identify the KT2440 substrate. [PP_2418 sequence record](https://www.uniprot.org/uniprotkb/Q88K73/entry)
