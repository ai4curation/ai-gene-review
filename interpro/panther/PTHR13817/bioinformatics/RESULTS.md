# Evidence for human MYBPC1, MYBPC2 and MYBPC3 annotations

## Physical interactions

From the repository root, run `python interpro/panther/PTHR13817/bioinformatics/interactions.py` to regenerate `interactions.tsv`. The script reads the three gene GOA files, queries the IntAct interaction service, and matches publication, target and partner on positive records. The table reports both tested accessions, feature ranges when available, detection method and assay host.

Seven of the eight imported IPI rows match 31 distinct positive interaction records. The reciprocal MYBPC1–MYBPC2 rows share three records. Fourteen MYBPC2–titin records are fragment pairs from one human skeletal-muscle library study. The MYBPC3–MYH7 row cites an NMR and calorimetry study and has no corresponding IntAct hit in this lookup. Absence from the table cannot invalidate that experiment.

## Reactome participants

From the repository root, run `python interpro/panther/PTHR13817/bioinformatics/reactome.py` to regenerate `reactome.tsv`. The script checks the event participant against the Reactome participant service, then traces the complex, MyBP-C defined set and individual human peptide to its compartment.

The four reactions each contain all three MyBP-C paralogs through defined-set membership in both input and output. Each human peptide record carries the cytosol compartment. These paths explain the 12 imported annotations. They cannot distinguish an experimentally measured soluble pool from the compartment assigned in the contraction model.

## ARBA rule inputs

Run `python interpro/panther/PTHR13817/bioinformatics/arba.py` from the repository root to regenerate `arba.tsv`. It tests each condition set against the human protein's InterPro and FunFam cross-references and its taxonomic lineage. MYBPC1 and MYBPC3 match condition set 5 of ARBA00028079. MYBPC3 also matches set 40 of ARBA00028261. These records document how the rules applied. Evidence for the activities comes from primary muscle studies.

## PAINT node scope in release 19.0

From the repository root, run `PYTHONPATH=src python interpro/panther/PTHR13817/bioinformatics/clades.py` against the pinned `.cache/panther_release/PANTHER19.0.sqlite` to regenerate `clades.tsv`. The bilaterian M-band gain covers 181 leaves from 16 subfamilies. Its cardiac MyBP-C descendant PTN002675057 contains 22 SF20 leaves. The fast skeletal branch PTN002675033 has 20 SF17 and two SF43 leaves. Its descendant PTN008551802 contains 18 SF17 leaves. The proposed pruning target uses this narrower branch so the evidence on fast skeletal MyBP-C does not decide the fate of SF43.

Three nodes in the committed family PAINT table resolve to other trees in release 19.0. PTN001543908 and PTN002548291 resolve to PTHR44170, and PTN002675129 resolves to PTHR14340. Their annotations do not establish gains on the MyBP-C lineage.
