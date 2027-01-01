# FBXO6 notes

## 2026-12-24 second look (with FBXO2, FBXO27, mouse Fbxo2; family PTHR12125)

- **CHEK1.** The earlier review gave carbohydrate binding as the activity behind CHEK1 recognition. The paper
  shows binding through the FBA domain [source: PMID:19716789 "the F-box associated (FBA) domain mediates the binding of Fbx6 to Chk1"] but does not test a glycan. The function is now substrate adaptor activity.
- **Ser345 is not the degron.** [source: PMID:19716789 "indicating that this ATR phosphorylation site was not directly involved in the Chk1-Fbx6 interaction"]; S345A binds less than wild type but still binds. UniProt's wording,
  "specifically recognizing activated CHEK1 (phosphorylated on 'Ser-345')", is stronger than this.
- **Checkpoint sign.** FBXO6 removes the activated kinase [source: PMID:19716789 "terminates the checkpoint"], so
  GO:0000077 becomes GO:2000002 (negative regulation of DNA damage checkpoint).
- **ER quality control compartment.** The mouse source is direct [source: PMID:21062743 "whereas the ERAD substrate partially colocalized upon proteasomal inhibition with EDEM1, HRD1, and Fbs2 at the ERQC"]. The earlier review
  said the location had not been shown. It stays non-core because recruitment is conditional.
- **NFE2L1.** SCF(FBXO6) and ARIH1 add oxyester-linked ubiquitin, also on GlcNAc (PMID:39116872). The phenotype
  appears without NGLY1, so no process term is proposed.
- **IRF3 without the SCF** (PMID:31308089): a single study that names no alternative ligase. Not annotated.
- Read as abstracts only: PMID:22268729, 27855403, 31308089, 34215698, 39116872, 39171510.
