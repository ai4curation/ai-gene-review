# TgECR accession records

[UniProtKB S8F509, entry version 41](https://rest.uniprot.org/unisave/S8F509?format=txt&versions=41) identifies the ME49 locus, its submitted protein name, and the PANTHER subfamily. Retrieved 2026-12-28.

```text
ID   S8F509_TOXGM            Unreviewed;       347 AA.
DT   04-NOV-2026, entry version 41.
DE   SubName: Full=3-oxo-5-alpha-steroid 4-dehydrogenase {ECO:0000313|EMBL:EPT30886.1};
DE            EC=1.3.1.38 {ECO:0000313|EMBL:EPT30886.1};
GN   ORFNames=TGME49_285240 {ECO:0000313|EMBL:EPT30886.1};
OS   Toxoplasma gondii (strain ATCC 50611 / Me49).
DR   RefSeq; XP_002369182.1; XM_002369141.1.
DR   PANTHER; PTHR10556; 3-OXO-5-ALPHA-STEROID 4-DEHYDROGENASE; 1.
DR   PANTHER; PTHR10556:SF28; VERY-LONG-CHAIN ENOYL-COA REDUCTASE; 1.
```

[NCBI Gene 7896191](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=7896191&retmode=json) gives both the current and historical ME49 locus tags in its `otheraliases` field. Retrieved 2026-12-28.

```text
TGME49_285240, TGME49_085240
```

[GenBank JN544918.1](https://www.ncbi.nlm.nih.gov/nuccore/JN544918.1) identifies the RH transcript in supplemental Table S1. The record cites PMID:22179608 and gives AEX26875.1 as the translated protein. Retrieved 2026-12-28.

```text
Toxoplasma gondii strain RH enoyl-CoA reductase mRNA, partial cds
```

## RH and ME49 protein records

The deposited RH translation [AEX26875.1](https://www.ncbi.nlm.nih.gov/protein/AEX26875.1) is 298 residues long. UniProtKB S8F509 version 41 is 347 residues long. The global alignment pairs 283 residues, of which 202 are identical. This comparison uses the first optimal Biopython PairwiseAligner global alignment, BLOSUM62, gap-open score −10 and gap-extension score −0.5.

### Distribution of the differences

| RH residues | ME49 residues | Paired residues | Identical | Mismatched |
| --- | --- | ---: | ---: | ---: |
| 1–119 | 1–168 | 104 | 25 | 79 |
| 120–298 | 169–347 | 179 | 177 | 2 |

All alignment gaps fall in the first region (15 unpaired RH residues and 64 unpaired ME49 residues). The final 177 residues match without a substitution or gap. The [alignment script](align_tgecr.py) reproduces the counts with Biopython 1.85 and checks that the archived UniProt sequence matches XP_002369182.1.

The RH transcript has 864 of its 894 bases in six ordered, non-overlapping exact matches of at least 31 nucleotides within the ME49 locus. The corresponding comparison against the predicted ME49 mRNA gives 761 of 894 bases in two blocks. SequenceMatcher reports a lower bound on ordered exact-match coverage in each comparison. These counts use the annotated interval for [Gene 7896191](https://www.ncbi.nlm.nih.gov/gene/7896191) on [ME49 chromosome V](https://www.ncbi.nlm.nih.gov/nuccore/NC_031472.1) and [RefSeq XM_002369141.1](https://www.ncbi.nlm.nih.gov/nuccore/XM_002369141.1).

The transcript match at the named locus and the uninterrupted C-terminal protein match support TGME49_285240 as the RH locus counterpart. The concentration of protein differences upstream, together with the greater coverage against genomic DNA, suggests an error in the N-terminal ME49 prediction. The partial RH deposit cannot establish the mature ME49 N terminus or distinguish every model difference from strain-specific splicing.

The EC number submitted with the steroid-dehydrogenase name denotes trans-2-enoyl-CoA reductase (NADPH). It agrees with the assigned reaction. Both DE lines have the same submitter provenance. [ENZYME entry for EC 1.3.1.38](https://enzyme.expasy.org/EC/1.3.1.38)

The [ME49 elongase records](../fatty_acid_elongation_cycle-toxoplasma-records.md) document the condensation-step identifiers.
