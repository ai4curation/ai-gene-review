# EPOX in Aedes aegypti

The RefSeq protein XP_021697821.1 and UniProt A0A6I8TPC5 match across all 496 residues. NCBI Gene 5573424 retains the alias AAEL002067, while Ensembl Metazoa maps the UniProt entry to AAEL022200-RA. The comparisons are recorded in modules/aedes_juvenile_hormone_iii_formation-source-analysis/identifiers.tsv.

The Aedes mutant separates the epoxidase from the preceding methylation step. [PMID:34697248] “Strikingly, epox-/- mutants, which synthesized MF but no JH, completed the entire life cycle.” The gland tracer establishes conversion in the native species. [PMID:1495071] “These results indicated that the CA of sugar-fed and blood-fed female A. aegypti synthesized JH III in vivo and in vitro from [12-3H]methyl farnesoate.”

The biochemical comparator is cockroach CYP15A1. [PMID:15024118] “Expressed sequence tags from the corpora allata of the cockroach Diploptera punctata yielded a new cytochrome P450, CYP15A1.” “Heterologous expression of the cDNA in Escherichia coli produced >300 nmol of CYP15A1 per liter of culture. After purification, its catalytic activity was reconstituted by using phospholipids and house fly P450 reductase.” “CYP15A1 metabolizes methyl (2E,6E)-3,7,11-trimethyl-2,6-dodecatrienoate (methyl farnesoate) to methyl (2E,6E)-(10R)-10,11-epoxy-3,7,11-trimethyl-2,6-dodecadienoate [juvenile hormone III, JH III] with a turnover of 3-5 nmol/min/nmol P450.” The reconstitution identifies a functional electron donor in that assay. It does not identify the endogenous Aedes reductase or localize EPOX within the gland cell.

The PANTHER 19 tree for PTHR24300 places the TreeGrafter node PTN008400523 (AN1496, SF376) below PTN000670521 (AN1194), PTN000670347 (AN1) and PTN008612736 (AN0). The ancestral steroid-hydroxylase gain is seeded by FBgn0004959 and FBgn0010383. The xenobiotic-process gain rests mainly on mammalian P450s. These transfers do not establish turnover of either substrate class by EPOX. The broader cytoplasm gain is compatible with an intracellular P450. No specific organelle is assigned.

QuickGO exact-term checks on 2026-12-29 found the cockroach CYP15A1 Q6R7M4 on GO:0120511 by EXP and GO:0006718 by IDA. Silkworm CYP15C1 C0SPF7 also carries GO:0006718 by IDA, and fly Cyp6g2 Q9V675 carries GO:0120511 by IDA. The parentage of GO:0120511 includes GO:0004497, GO:0016705 and GO:0016712; none of the eight imported Aedes rows identifies methyl farnesoate. GO:0006718 is a hormone biosynthetic process. The GO-CAM index has no A0A6I8TPC5 entry.

The two fly steroid-hydroxylase seeds are phantom (Q9VWR5) and Cyp18a1 (Q95078). On 2026-12-29 QuickGO returned the exact term GO:0008395 on both. This establishes the source assignments. The amino-terminal 18 residues of mosquito A0A6I8TPC5 are hydrophobic, consistent with a membrane anchor. The UniProt feature table records a heme-binding site but no transmembrane segment. [FlyBase phantom](https://flybase.org/reports/FBgn0004959) and [FlyBase Cyp18a1](https://flybase.org/reports/FBgn0010383).

UniProt A0A6I8TPC5 records the CDD and PANTHER classifications and the BRENDA enzyme cross-reference below. The PTHR24300 member table places the assayed cockroach protein Q6R7M4 in SF376 as well. The EC cross-reference identifies the reaction assigned by BRENDA. The mosquito phenotype and cockroach enzyme assay supply the experimental evidence cited above.

```text
DR   CDD; cd20651; CYP15A1-like; 1.
DR   PANTHER; PTHR24300:SF376; CYTOCHROME P450 15A1; 1.
DR   BRENDA; 1.14.14.127; 149.
```
