# PP_2761 in the PP_2757–PP_2761 ABC importer locus

PP_2761 contains the AraH/RbsC-type ABC permease domain (IPR001851, PF02653). UniProt predicts a multipass inner-membrane protein with a helix at residues 20–41. [UniProtKB Q88J88](https://www.uniprot.org/uniprotkb/Q88J88/entry)

In KT2440, PP_2757 and PP_2758 encode predicted solute-binding proteins immediately upstream of the PP_2759 ABC ATPase and the PP_2760 and PP_2761 permeases on the same strand. The five coding sequences span bases 3141084–3146564. The juxtaposition supports a binding-protein-dependent importer. It does not establish which receptor delivers which substrate, whether the two permeases assemble together, or the stoichiometry. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_2757+ppu:PP_2758+ppu:PP_2759+ppu:PP_2760+ppu:PP_2761)

The two adjacent KT2440 permeases differ in sequence and could form an asymmetric membrane pathway. Their physical association has not been tested. Park and Park mapped the membrane topology of Escherichia coli RbsC. The PTHR32196:SF21 subfamily includes E. coli RbsC and AlsC, permeases assigned to ribose and allose systems, respectively. The family identifies the membrane component but does not discriminate its substrate. [Primary study](https://pubmed.ncbi.nlm.nih.gov/9922273/) · [PANTHER subfamily entries](../../../interpro/panther/PTHR32196/PTHR32196-entries.csv)

Clifton et al. reassembled the E. coli RbsABC system and recovered complexes containing its periplasmic binding protein, cytoplasmic ATPase and membrane subunits. It provides an architectural comparison for the KT2440 locus. [Clifton et al.](https://pubmed.ncbi.nlm.nih.gov/25533465/)

The separate PP_2454–PP_2459 locus includes ribokinase and is the candidate assigned to the D-ribose uptake module. No substrate-specific assay on the PP_2757–PP_2761 system was located. Searches by locus tags, UniProt accessions, rbsA-II, ribose, binding and transport found genome assignments and homolog studies. The published KT2440 fitness sample table contains no ribose or allose condition. [KT2440 ribose module](../../../modules/bacterial_ribose_uptake_and_entry.yaml) · [Borchert et al. sample table](https://github.com/fModules/putida-code/blob/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data/updated_sample_table.csv)

Falcon and its Perplexity fallback were unavailable. The FEBA service returned no locus report. The literature and the deposited Borchert sample metadata were checked directly.

Wu et al. describe PP_2757–PP_2761 as sugar transport genes in KT2440 region 31, which lacks synteny with W619 and GB-1. This is a comparative-genome assignment. The paper reports no ligand or uptake assay on this locus. [Wu et al.](https://pubmed.ncbi.nlm.nih.gov/20796030/)

The ribose name in the UniProt SubName is an EMBL submitter assignment (ECO:0000313). It supplies no substrate measurement.

PTHR32196 supports inner-membrane localization family-wide. Its ribose-transporter assessment leaves specificity unresolved across the permease subfamilies. [Family assessment](../../../interpro/panther/PTHR32196/PTHR32196-review.yaml)

PP_2761 has 7 predicted transmembrane segments. Its plasma-membrane row carries PANTHER:PTN007948317. The other permease has a different graft and topology, consistent with a possible asymmetric membrane pathway. The nucleotide-binding partner PP_2759 (Q88J90) warrants a separate ATPase review.
