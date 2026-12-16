# Short neuropeptide F in *Anopheles gambiae*

## Identity and primary evidence

A0SIF1 is the 234-residue short neuropeptide F precursor (VectorBase AGAMI1_005345, cDNA DQ437578). Q7Q7R8 is the separate long NPF precursor. Figure 1 of Garczynski et al. shows the cloned short precursor and its predicted processing sites. The authors tested synthetic counterparts of the five predicted amidated messengers. Table 1 and Figure 3 report receptor binding. Figure 4 reports inhibition of stimulated cAMP for Ang-sNPF1 and the less potent Ang-sNPF3. Figure 6 shows that both also compete for binding sites in native mosquito membranes. The assays establish ligand activity. Identifying the endogenous cleavage products and their sites of release requires independent evidence. [Garczynski et al., PMID 17140700](https://pmc.ncbi.nlm.nih.gov/articles/PMC1864938/)

| Messenger in Table 1 | A0SIF1 feature | Precursor residues | Binding to Ang-sNPFR |
| --- | --- | --- | --- |
| Ang-sNPF1 | RLRF peptide 1 | 59–69 | Higher affinity |
| Ang-sNPF2 | RLRF peptide 2 | 91–101 | Higher affinity |
| Ang-sNPF3 | RLRW peptide 1 | 125–132 | Lower affinity |
| Ang-sNPF4 | RLRF peptide 3 | 155–165 | Higher affinity |
| Ang-sNPF5 | RLRW peptide 2 | 197–204 | Lower affinity |

The paper's messenger names map to the RLRF and RLRW features by sequence. UniProt also labels three intervening stretches “sNPF peptide 2”, “sNPF peptide 3” and “sNPF peptide 4”. Those features occupy different coordinates from the assayed messengers. The location assignment rests on the signal peptide (1–22), UniProt's secretion assignment by similarity, and extracellular receptor access. Immunoblots in the mosquito study detected the receptor. [UniProtKB A0SIF1](https://www.uniprot.org/uniprotkb/A0SIF1/entry)

## Annotation evidence

The six GOA records comprise five ISS transfers from fly Q9VIQ0 and one location mapping from UniProt SL-0243. Both extracellular-region rows describe the mature ligands. The mosquito pharmacology supports neuropeptide hormone activity and neuropeptide signaling. GO:0071855 adds the directly measured binding. In the original assay, long Ang-NPF did not displace the short-peptide tracer at Ang-sNPFR. GO distinguishes the short and long receptors (GO:0036400 and GO:0042263). [Mosquito study, Results §3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1864938/) · [GO:0071855](https://www.ebi.ac.uk/QuickGO/term/GO:0071855)

The fly ortholog has IMP annotations to GO:0032095 and GO:0040014 from Lee et al. Altering fly sNPF affected food intake, and neural overexpression produced larger, heavier flies. The size result does not establish an intake-independent growth mechanism. Both transferred roles remain non-core in the mosquito. [Lee et al., PMID 15385546](https://pubmed.ncbi.nlm.nih.gov/15385546/) · [Fly GOA records](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9VIQ0&goId=GO%3A0032095%2CGO%3A0040014&goUsage=exact)

## PAINT candidate

A0SIF1 maps to PTHR20986:SF22. The family snapshot includes other RFamide precursors, including the distinct fly FMRFa protein P10552 in SF22. QuickGO returned zero IBA rows for A0SIF1 and Q9VIQ0 on 2026-12-13. An IBA query with the same filter returned records for P04637. *A. gambiae* has IBA coverage elsewhere. A candidate PAINT request is to locate A0SIF1 in the current tree, verify which descendants are true short NPF orthologs, and assess hormone activity and neuropeptide signaling at their common node using the primary assays. The subfamily name alone cannot establish a receptor-specific transfer or a missing export. [UniProtKB A0SIF1](https://www.uniprot.org/uniprotkb/A0SIF1/entry) · [Family members](../../../interpro/panther/PTHR20986/PTHR20986-entries.csv) · [QuickGO IBA search](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=A0SIF1%2CQ9VIQ0&evidenceCode=ECO%3A0000318)

## Literature search

The Falcon and Perplexity fallback providers were unavailable. I checked the two primary papers manually, using the open mosquito full text and the fly abstract, together with the target and donor records. Searches for “Anopheles gambiae short neuropeptide F” and “Anopheles gambiae sNPF peptidomics” retrieved the receptor study and peptidomics papers on other mosquito species. In particular, the antennal-lobe mass spectrometry study by Siju et al. concerns *Aedes aegypti*. I found no direct *A. gambiae* measurement of endogenous peptide release, food intake, or growth attributable to A0SIF1 in the sources examined. [Siju et al.](https://doi.org/10.1002/cne.23434)
