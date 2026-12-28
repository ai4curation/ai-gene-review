# TgDEH accession records

[UniProtKB A0A125YHT2, entry version 40](https://rest.uniprot.org/unisave/A0A125YHT2?format=txt&versions=40) and [NCBI Gene 7897723](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=7897723&retmode=json) were retrieved on 2026-12-28. UniProt gives the ME49 protein accession and RefSeq identifier. The NCBI Gene aliases connect the current and historical locus tags.

```text
ID   A0A125YHT2_TOXGM        Unreviewed;       274 AA.
DT   28-JAN-2026, entry version 40.
DE   RecName: Full=very-long-chain (3R)-3-hydroxyacyl-CoA dehydratase {ECO:0000256|ARBA:ARBA00013122};
GN   ORFNames=TGME49_311290 {ECO:0000313|EMBL:EPT26104.1};
OS   Toxoplasma gondii (strain ATCC 50611 / Me49).
DR   RefSeq; XP_002364371.1; XM_002364330.2.
DR   PANTHER; PTHR11035; VERY-LONG-CHAIN (3R)-3-HYDROXYACYL-COA DEHYDRATASE; 1.
DR   PANTHER; PTHR11035:SF3; VERY-LONG-CHAIN (3R)-3-HYDROXYACYL-COA DEHYDRATASE; 1.
```

NCBI Gene `otheraliases` field

```text
TGME49_311290, TGME49_111290
```

Table S1 of PMID:22179608 lists the DEH RefSeq protein accession without its version. The three ELO rows use GenBank protein accessions. The [ME49 elongase records](../fatty_acid_elongation_cycle-toxoplasma-records.md) identify those loci. Table S1 gives no reason for the difference in accession type.

The claim store retained the article and its existing Table S1 transcription, then appended the DEH identifier cells from the same supplement. The appended line reads `DEH | XP_002364371 | TGME49_111290`. It adds 30 non-whitespace characters to the stored body. The source recheck and sync receipt are in the accompanying review checklist.
