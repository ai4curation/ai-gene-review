# Iowa II Nep1 paralog cgd4_2840

## Protein identity and model

Q5CQY3 is a 223-residue fragment with the Nep1-specific IPR005304 signature and subfamily PTHR12636:SF5. UniProt marks residue 1 as nonterminal. In a local alignment, residues 6–223 match the longer C. hominis protein A0A0S4TGL8. The adjacent Iowa II paralog cgd4_2830 favors a different C. hominis copy. Both Iowa II proteins align across the same yeast core, supporting a duplication. Neither native protein start has been mapped. [UniProt record](https://www.uniprot.org/uniprotkb/Q5CQY3/entry) · [Sequence comparisons](../cgd4_2830/cgd4_2830-bioinformatics/RESULTS.md)

## Evidence from orthologs

The yeast structure places Arg88 and Asp90 in the conserved RNA-binding loop. [source: PMID:21087996 "Arg 88 and Asp 90 are located at the beginning of αA, and are surrounded by Pro 89 and Ile 91, which are also invariant."] The corresponding Q5CQY3 sequence is RPDI at residues 52–55. [Alignment](../cgd4_2830/cgd4_2830-bioinformatics/RESULTS.md)

Human Nep1 retains pseudouridine N1 methylation activity. [source: PMID:20047967 "The pseudouridine N1-methyltransferase activity is conserved in human Nep1 (HsNep1)."] The yeast 90S reconstruction locates an Emg1 dimer in the precursor particle. [source: PMID:28244370 "The crystal structure of Emg1 dimer in complex with substrate RNA was docked into a density between the basal and beak subdomains (Thomas et al., 2011) (Figure 11E, Figure 1—figure supplement 5M)."] Its substrate lies in helix 31 of the nascent small-subunit rRNA. [source: PMID:28244370 "The two subdomains are separated by Emg1 that binds to its modification target in the intervening helix 31 (Figure 11C, Figure 1—figure supplement 5M)."]

Human EMG1 is recruited to the nucleolus by a pre-ribosomal subcomplex. [source: PMID:27798105 "Here, we identify the pre-ribosomal factors NOP14, NOC4L and UTP14A as members of a nucleolar subcomplex that contains EMG1 and is required for its recruitment to nucleoli."] The location in Iowa II is an inference from processome membership. The endogenous distribution of Q5CQY3 remains unknown.

The yeast crystal structure identifies five backbone contacts with SAM. [source: PMID:18063569 "Six other hydrogen bonds are formed with the SAM moiety, all involving backbone atoms of Gly207, Gly212, Leu232, Ser228 and Tyr230."] Q5CQY3 retains all five yeast backbone-contact residue identities. Conservation supports a donor-binding pocket, but its affinity and turnover remain unmeasured. Yeast Asp214 also varies across lineages. [source: PMID:18063569 "Although Asp214 is conserved in fungal Emg1 homologs, it is absent in mammals and Archaea."] [Aligned donor-pocket positions](../cgd4_2830/cgd4_2830-bioinformatics/RESULTS.md)

## Propagation and specificity

PTN000973949 is a duplication node below the alveolate node PTN000290890. Its only two reference descendants are P. falciparum genes. This raises the possibility of an overly narrow graft. Moving Q5CQY3 to the alveolate parent would preserve all four inherited terms. PAINT release 19.0 contains three ancestral gains at PTN000290839 and one processome gain at PTN000290840. No loss for these terms appears along the checked path to PTN000973949. The GOA nucleus row is present, but nucleus is not among these four explicit IBD gains. [PANTHER and PAINT records](../cgd4_2830/cgd4_2830-lineage.yaml)

On 25 December 2026 QuickGO returned GO:0070038 (N3 methylation) as the sole child of GO:0070037 and did not return the editorial N1 term GO:7770167. The review uses the released parent and specifies N1 in prose. [QuickGO children](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0070037/children)

A Europe PMC title-and-abstract search on 25 December 2026 combining Cryptosporidium with cgd4_2830, cgd4_2840, EMG1 or NEP1 returned no articles. The two configured research providers were unavailable. The evidence above was checked directly against the cited primary papers.
