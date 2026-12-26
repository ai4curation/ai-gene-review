# Evidence for the Iowa II Trm11–Trm112 assignment

## cgd5_4420 (Q5CQ23)

[UniProtKB flat file](https://rest.uniprot.org/uniprotkb/Q5CQ23.txt), SHA-256 `9b9a0d6c878d97fe46d9d125e18e35f198451134bd30bc8164115e4bf1b03a66`.

```text
ID   Q5CQ23_CRYPI            Unreviewed;       501 AA.
AC   Q5CQ23;
DT   12-APR-2005, integrated into UniProtKB/TrEMBL.
DT   12-APR-2005, sequence version 1.
DT   04-NOV-2026, entry version 84.
GN   ORFNames=cgd5_4420 {ECO:0000313|EMBL:EAK87588.1};
OS   Cryptosporidium parvum (strain Iowa II).
DR   InterPro; IPR059073; TRMT11_N.
DR   PANTHER; PTHR13370:SF3; TRNA (GUANINE(10)-N2)-METHYLTRANSFERASE HOMOLOG; 1.
```

## cgd2_2440 (A3FQ85)

[UniProtKB flat file](https://rest.uniprot.org/uniprotkb/A3FQ85.txt), SHA-256 `b95b04a2839d9e2669b75d2f69731278ec4a761a363eb0f5db043eabbc24fb73`.

```text
ID   A3FQ85_CRYPI            Unreviewed;       130 AA.
AC   A3FQ85;
DT   03-APR-2007, integrated into UniProtKB/TrEMBL.
DT   03-APR-2007, sequence version 1.
DT   04-NOV-2026, entry version 56.
GN   ORFNames=cgd2_2440 {ECO:0000313|EMBL:EAZ51394.1};
OS   Cryptosporidium parvum (strain Iowa II).
DE   Flags: Fragment;
DR   InterPro; IPR039127; Trm112.
DR   PANTHER; PTHR12773:SF0; MULTIFUNCTIONAL METHYLTRANSFERASE SUBUNIT TRM112-LIKE PROTEIN; 1.
FT   NON_TER         1
```

QuickGO lists PTN001001184 as the TreeGrafter match for Q5CQ23. In the PANTHER v20 PTHR13370 tree this leaf descends from the alveolate node PTN000332402 and the eukaryotic node PTN000332343. That placement and the Trm11-specific N-terminal domain support comparison with the yeast and human enzymes. The broader PTHR13370:SF3 grouping also contains DNA methyltransferases. A3FQ85 matches the Trm112 family. The two sequence assignments support a candidate Iowa II complex. Neither record documents a physical interaction or a site-specific measurement of m2G10 in Iowa II. [PTHR13370 family assessment](../interpro/panther/PTHR13370/PTHR13370-review.yaml) [PANTHER topology](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR13370) · [QuickGO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q5CQ23)

## Evidence for the candidate complex

In human cells, the TRMT11 interface variant was less abundant than wild-type TRMT11. Its methylation phenotype therefore includes a possible effect on protein stability. The independent TRMT112 depletion experiment supports a cofactor requirement for the mitochondrial tRNA-Trp substrate. Both experiments concern the human complex. [Primary study, Figure 4](https://pubmed.ncbi.nlm.nih.gov/42689413/)

InterPro reports a PF25904 match at residues 59–180 of the 501-residue Q5CQ23 sequence. [InterPro match](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF25904/protein/uniprot/Q5CQ23)

InterPro reports a PF03966 match at residues 55–117 of the 130-residue A3FQ85 sequence. [InterPro match](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF03966/protein/uniprot/A3FQ85)

InterPro reports a PTHR12773:SF0 match at residues 7–124 of the 130-residue A3FQ85 sequence. [InterPro match](https://www.ebi.ac.uk/interpro/api/entry/panther/PTHR12773/protein/uniprot/A3FQ85)

The N terminus of A3FQ85 is flagged as incomplete. The matches support the two subunit assignments. The interface between the Iowa II proteins remains unmeasured.

A Europe PMC title and abstract search on 21 December 2026 found no Iowa II study of the interaction or the tRNA G10 product for these two loci. The search covered cgd5_4420, cgd2_2440, Q5CQ23, A3FQ85 and the names Trm11, Trm112, TRMT11 or TRMT112 together with Cryptosporidium. The interaction and G10 modification observed in human cells and budding yeast support the Iowa II prediction. [Human G10 study](https://pubmed.ncbi.nlm.nih.gov/37283053/) and [yeast complex study](https://pubmed.ncbi.nlm.nih.gov/19749381/)
