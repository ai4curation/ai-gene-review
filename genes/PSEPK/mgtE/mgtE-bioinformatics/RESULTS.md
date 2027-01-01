# Comparison of KT2440 MgtE with the characterized magnesium channel

PP_4471 has two predicted CBS domains at residues 171–233 and 235–291, followed by five predicted transmembrane helices at 317–337, 349–370, 391–413, 419–440 and 452–479. The positions come from the Q88EJ1 sequence record. Both the regulatory region and the membrane domain align to the full-length MgtE channel of *Thermus thermophilus* HB8 (TTHA1060, Q5SMG8). PDB 2ZY9 maps to this HB8 sequence. [KT2440 MgtE](https://www.uniprot.org/uniprotkb/Q88EJ1/entry) · [HB8 MgtE structure](https://www.rcsb.org/structure/2ZY9)

HB8 residues Pro321, Asn329 and Asp432 align to Pro352, Asn360 and Asp464 in KT2440. All three aligned positions lie in predicted transmembrane helices in both proteins. Hattori et al. placed a potential magnesium site at HB8 Asp432 [source: PMID:17700703 "one potential Mg2+ bound to the conserved Asp 432 within the pore"]. Electrophysiology established selective conduction and gating in the HB8 homolog [source: PMID:19798051 "MgtE is a highly Mg(2+)-selective channel gated by Mg(2+)"]. The conserved pore aspartate and domain order support channel-mediated magnesium transport in KT2440. The native conductance and dependence on intracellular magnesium remain unmeasured in the sources examined. [Hattori et al., 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2782099/) · [Hattori et al., 2007](https://doi.org/10.1038/nature06093)

UniRule UR001995821 requires the bacterial TIGR00400 MgtE signature and maps it to both magnesium ion transmembrane transporter activity and magnesium ion transport. The target has a TIGR00400 hit. IPR006669 identifies the MgtE family at the level of classification. Its GO mappings and the UniRule are both sequence-based assignments. IPR006667 and IPR036739 identify the integral membrane region of SLC41 divalent metal transporters. These domain models cover MgtE and relatives that transport other metals. Their GO mappings stop at cation transport, while the family descriptions identify the cargo as metal ions. [IPR006667 domain](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR006667/) · [IPR036739 superfamily](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR036739/) [UniRule UR001995821](https://rest.uniprot.org/unirule/UR001995821.json) · [InterPro family IPR006669](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR006669/)

## Reproduce the sequence comparison

Run `python compare_mgte.py Q5SMG8.txt ../mgtE-uniprot.txt` from this directory using Biopython and the [HB8 UniProt text record](https://rest.uniprot.org/uniprotkb/Q5SMG8.txt). The script globally aligns both full-length sequences with BLOSUM62 and gap scores of −10 (open) and −0.5 (extend). Positions are one-based and identity uses aligned residue pairs as its denominator.

```
139/440 aligned residue pairs are identical (31.6%).
P321 aligns to P352.
N329 aligns to N360.
D432 aligns to D464.
```
