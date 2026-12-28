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

The archived source matched to main contains both the DEH and ECR rows of Table S1. The new DEH evidence uses that source. The DEH row and the shared yeast-complementation sentence each occur once in its signed bundle.

The family membership table lists budding-yeast PHS1 (P40857), Arabidopsis PAS2 (Q8VZB2) and rice PAS2A/B (Q7XSZ4 and Q5ZEJ0) in PTHR11035:SF3. The target's UniProt SF3 cross-reference is evidence for a conserved dehydratase role. The UniProt RecName carries the automatic ARBA00013122 attribution. [PTHR11035 membership table](../../interpro/panther/PTHR11035/PTHR11035-entries.csv)

The 2012 study assigns C26:1 synthesis to the pathway. The 2015 study measures C20:4-containing phospholipids after DEH repression. Neither assigns a substrate chain-length range to isolated TgDEH. [PMID:22179608 “This elongase pathway appears to have a unique role in generating very long unsaturated fatty acids (C26:1) that cannot be salvaged from the host.”] [PMID:25825226 “Specifically, abundant PE and PI molecular species containing C20:4 fatty acyl chains were markedly decreased following conditional knock-down of DEH.”]
