# NADH and NADPH hydrate repair in mosquitoes and ticks

## Evidence for the two reactions

The dehydratase uses ATP to recover the reduced nucleotide from its S hydrate. PMID:21994945, “We report the molecular identification of the eukaryotic dehydratase that repairs these nucleotides and show that this enzyme (Carkd in mammals, YKL151C in yeast) catalyzes the dehydration of the S form of NADHX and NADPHX, at the expense of ATP, which is converted to ADP.” The epimerase supplies the S form from the R form. PMID:21994945, “We also show that eukaryotic proteins homologous to the N-terminal domain of YjeF (apolipoprotein A-1-binding protein (AIBP) in mammals, YNL200C in yeast) catalyze the epimerization of the S and R forms of NAD(P)HX, thereby allowing, in conjunction with the energy-dependent dehydratase, the repair of both epimers of NAD(P)HX.” Both assignments in the three vector species are inferred from this donor biochemistry and the corresponding enzyme families. [Marbaix et al., primary paper](https://pubmed.ncbi.nlm.nih.gov/21994945/)

The tick records identify the R and S substrates separately for NADHX and NADPHX. The reviewed tick enzymes are B7QDG3 and B7PBI5. [Ixodes epimerase](../genes/IXOSC/B7QDG3/B7QDG3-ai-review.yaml) and [Ixodes dehydratase](../genes/IXOSC/B7PBI5/B7PBI5-ai-review.yaml)

## Reaction identities

The six protein records assign the following four reactions. In both branches the R hydrate first becomes the S hydrate. An S hydrate can enter directly at the ATP-dependent step.

| Enzyme | Reaction in the repair direction | Rhea |
| --- | --- | --- |
| NNRE | (6R)-NADHX ⇌ (6S)-NADHX | [32215](https://www.rhea-db.org/rhea/32215) |
| NNRD | (6S)-NADHX + ATP → NADH + ADP + phosphate + H⁺ | [19017](https://www.rhea-db.org/rhea/19017) |
| NNRE | (6R)-NADPHX ⇌ (6S)-NADPHX | [32227](https://www.rhea-db.org/rhea/32227) |
| NNRD | (6S)-NADPHX + ATP → NADPH + ADP + phosphate + H⁺ | [32231](https://www.rhea-db.org/rhea/32231) |

## Mosquito protein records

These UniProtKB excerpts were checked on 26 December 2026. The VectorBase cross-reference identifies the locus. The PANTHER subfamily and UniProt similarity comment identify the protein used for the inference. The reaction descriptions in these records are computational assignments.

### Anopheles gambiae AGAP003324 (Q7Q0G5)

[UniProtKB Q7Q0G5, entry version 113](https://rest.uniprot.org/unisave/Q7Q0G5?format=txt&versions=113)

```text
ID   NNRE_ANOGA              Reviewed;         229 AA.
OS   Anopheles gambiae (African malaria mosquito).
CC   -!- SIMILARITY: Belongs to the NnrE/AIBP family. {ECO:0000255|HAMAP-
CC       Rule:MF_03159}.
DR   VEuPathDB; VectorBase:AGAP003324; -.
DR   PANTHER; PTHR13232:SF10; NAD(P)H-HYDRATE EPIMERASE; 1.
```

### Anopheles gambiae AGAP011983 (A0A1S4H960)

[UniProtKB A0A1S4H960, entry version 38](https://rest.uniprot.org/unisave/A0A1S4H960?format=txt&versions=38)

```text
ID   A0A1S4H960_ANOGA        Unreviewed;       295 AA.
OS   Anopheles gambiae (African malaria mosquito).
CC   -!- SIMILARITY: Belongs to the NnrD/CARKD family. {ECO:0000256|HAMAP-
CC       Rule:MF_03157}.
DR   VEuPathDB; VectorBase:AGAP011983; -.
DR   PANTHER; PTHR12592:SF0; ATP-DEPENDENT (S)-NAD(P)H-HYDRATE DEHYDRATASE; 1.
```

### Aedes aegypti AAEL002874 (Q17GW6)

[UniProtKB Q17GW6, entry version 93](https://rest.uniprot.org/unisave/Q17GW6?format=txt&versions=93)

```text
ID   NNRE_AEDAE              Reviewed;         232 AA.
OS   Aedes aegypti (Yellowfever mosquito) (Culex aegypti).
CC   -!- SIMILARITY: Belongs to the NnrE/AIBP family. {ECO:0000255|HAMAP-
CC       Rule:MF_03159}.
DR   VEuPathDB; VectorBase:AAEL002874; -.
DR   PANTHER; PTHR13232:SF10; NAD(P)H-HYDRATE EPIMERASE; 1.
```

### Aedes aegypti AAEL000673 (Q17NP0)

[UniProtKB Q17NP0, entry version 99](https://rest.uniprot.org/unisave/Q17NP0?format=txt&versions=99)

```text
ID   NNRD_AEDAE              Reviewed;         332 AA.
OS   Aedes aegypti (Yellowfever mosquito) (Culex aegypti).
CC   -!- SIMILARITY: Belongs to the NnrD/CARKD family. {ECO:0000255|HAMAP-
CC       Rule:MF_03157}.
DR   VEuPathDB; VectorBase:AAEL000673; -.
DR   PANTHER; PTHR12592:SF0; ATP-DEPENDENT (S)-NAD(P)H-HYDRATE DEHYDRATASE; 1.
```
