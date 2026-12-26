# PP_2757 in the PP_2757–PP_2761 ABC importer locus

The predicted N-terminal export signal covers residues 1–22. Its mature sequence carries the type I periplasmic binding-protein fold (IPR028082) and bacterial solute-binding domain IPR025997. [UniProtKB Q88J92](https://www.uniprot.org/uniprotkb/Q88J92/entry)

In KT2440, PP_2757 and PP_2758 encode predicted solute-binding proteins immediately upstream of the PP_2759 ABC ATPase and the PP_2760 and PP_2761 permeases on the same strand. The five coding sequences span bases 3141084–3146564. The juxtaposition supports a binding-protein-dependent importer. It does not establish which receptor delivers which substrate, whether the two permeases assemble together, or the stoichiometry. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_2757+ppu:PP_2758+ppu:PP_2759+ppu:PP_2760+ppu:PP_2761)

Mowbray and Cole measured ribose binding by Escherichia coli RbsB and resolved the ligand between its domains. The PTHR46847:SF1 subfamily also includes E. coli AlsB and the Mycolicibacterium xylitol-binding protein XypA. The fold supports solute binding while leaving the native ligand open. [Primary study](https://pubmed.ncbi.nlm.nih.gov/1583688/) · [PANTHER subfamily entries](../../../interpro/panther/PTHR46847/PTHR46847-entries.csv)

The existing KT2440 comparison found a closer sequence match to LsrB than to RbsB for PP_2757. Miller et al. resolved an AI-2 derivative bound to Salmonella LsrB. Neither study identifies a ligand for PP_2757. Its small-molecule binding assignment leaves open whether its substrate is a sugar. [Binding-protein comparison](../../../projects/P_PUTIDA/deep-research/PSEPK__bacterial_ribose_uptake_and_entry__rbs-locus-deep-research-openscientist.md) · [LsrB crystal structure](https://pubmed.ncbi.nlm.nih.gov/15350213/)

Clifton et al. reassembled the E. coli RbsABC system and recovered complexes containing its periplasmic binding protein, cytoplasmic ATPase and membrane subunits. It provides an architectural comparison for the KT2440 locus. [Clifton et al.](https://pubmed.ncbi.nlm.nih.gov/25533465/)

The separate PP_2454–PP_2459 locus includes ribokinase and is the candidate assigned to the D-ribose uptake module. No substrate-specific assay on the PP_2757–PP_2761 system was located. Searches by locus tags, UniProt accessions, rbsA-II, ribose, binding and transport found genome assignments and homolog studies. The published KT2440 fitness sample table contains no ribose or allose condition. [KT2440 ribose module](../../../modules/bacterial_ribose_uptake_and_entry.yaml) · [Borchert et al. sample table](https://github.com/fModules/putida-code/blob/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data/updated_sample_table.csv)

Falcon and its Perplexity fallback were unavailable. The FEBA service returned no locus report. The literature and the deposited Borchert sample metadata were checked directly.

Wu et al. describe PP_2757–PP_2761 as sugar transport genes in KT2440 region 31, which lacks synteny with W619 and GB-1. This is a comparative-genome assignment. The paper reports no ligand or uptake assay on this locus. [Wu et al.](https://pubmed.ncbi.nlm.nih.gov/20796030/)

The ribose module describes PP_2759 and PP_2760 as lacking a neighboring substrate-binding protein. The KT2440 sequence places two candidates immediately upstream, PP_2757 and PP_2758, and a second permease, PP_2761, downstream. The identity of the receptor that docks to either permease and the evidence for a ribose-specific module assignment remain open. [Ribose module](../../../modules/bacterial_ribose_uptake_and_entry.yaml)

QuickGO records GO:0030288 as directly part_of GO:0030313. [GO relationship](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030288/paths/GO%3A0030313?relations=part_of)

The family review accepts periplasmic localization at PAINT node PTN000794993. In the pinned PANTHER 19.0 tree, PTN000794993 is AN13 in SF1. The release leaf index has no entry for Q88J92, and its GOA file has no IBA row. Target-specific ancestry under that node remains unresolved. The two receptors may dock transiently. Physical association of either with a specified PP_2759–PP_2761 assembly has not been shown, so stable complex membership remains open. [Family assessment](../../../interpro/panther/PTHR46847/PTHR46847-review.yaml)

UniProt also lists an electronic carbohydrate-binding assignment from ARBA. The QuickGO export lacks this row. The binding-protein fold and subfamily admit alternative small ligands, so carbohydrate binding remains a hypothesis. Either receptor may dock with the membrane complex. Which one associates with these permeases in vivo remains unknown.

QuickGO is_a ancestry places GO:0048029 (monosaccharide binding) below both GO:0036094 (small molecule binding) and GO:0030246 (carbohydrate binding). GO:0030246 itself lacks GO:0036094 as an ancestor. The proposed binding term covers the small ligands represented in this family. [Monosaccharide binding ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0048029/ancestors?relations=is_a) · [Carbohydrate binding ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030246/ancestors?relations=is_a)
