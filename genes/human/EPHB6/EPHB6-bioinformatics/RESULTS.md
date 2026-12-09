# Catalytic residues of the EPHB6 and EPHA10 pseudokinase domains

Script: `catalytic_residues.py` (run from the repository root with the project
environment; it downloads the two anchor records from the UniProt REST API).

Method: global pairwise alignment (Biopython PairwiseAligner, BLOSUM62, gap open
-10, extend -0.5) of each full-length target sequence against a kinase-active
paralog whose catalytic residues UniProt annotates (EPHB2 P29323 for EPHB6, EPHA3
P29320 for EPHA10). Anchor positions: K653 (beta3 ATP-binding Lys, UniProt
BINDING), D746 (HRD catalytic-loop Asp, UniProt ACT_SITE proton acceptor) and
D764 (DFG Asp, read from motif context only).

## Output

```
## EPHB2 (P29323.5) -> EPHB6 (EPHB6-uniprot.txt, SV 4)
EPHB2 K653 [beta3 Lys (ATP)] context VAIKTLK -> EPHB6 Q702 context VAIQALW
EPHB2 D746 [HRD Asp (proton acceptor)] context VHRDLAA -> EPHB6 S795 context VHRSLSA
EPHB2 D764 [DFG Asp (Mg2+)] context KVSDFGL -> EPHB6 R813 context KVARLGH
## EPHA3 (P29320.2) -> EPHA10 (EPHA10-uniprot.txt, SV 2)
EPHA3 K653 [beta3 Lys (ATP)] context VAIKTLK -> EPHA10 H677 context VAVHMLR
EPHA3 D746 [HRD Asp (proton acceptor)] context VHRDLAA -> EPHA10 G770 context VHRGLAA
EPHA3 D764 [DFG Asp (Mg2+)] context KVSDFGL -> EPHA10 G788 context KISGFGR
```

## Interpretation

All three catalytic residues are substituted in both proteins, in conserved motif
context (VAIK, HRD, DFG), agreeing with the substitutions reported by
PMID:9207182 and PMID:34431498. EPHB6: the beta3 Lys position 702 is Gln (VAIQ), catalytic-loop position 795 is
Ser (HRD becomes HRS) and DFG position 813 is Arg (DFG becomes RLG). EPHA10: the
beta3 Lys position 677 is His (VAVH), catalytic-loop position 770 is Gly (HRG)
and DFG position 788 is Gly (GFG). Loss of the beta3 Lys and both Asp residues is incompatible with
phosphotransfer, consistent with the NOT protein kinase activity annotations.
