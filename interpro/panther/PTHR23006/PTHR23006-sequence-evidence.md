# PTHR23006 amino termini

All eight mammalian leaves in the PANTHER 19.0 tree descend from PTN000543993 and belong to SF0. Seven sequences begin MGC. The horse sequence A0A9L0S073 begins MKS.

PANTHER 19.0 release sequences, before alignment. To reproduce the table, call PantherRelease.tree("PTHR23006") and PantherRelease.sequences("PTHR23006") from ai_gene_review.etl.panther_release. Iterate tree.leaves_below(tree.root), match tree.leaf(node).accession to the UniProtKB field in each sequence header, and take sequence[:17]. Length includes the initiator methionine.

| Node | Organism | Accession | Length | First 17 residues |
|---|---|---|---:|---|
| PTN002506776 | HUMAN | Q6P6B1 | 374 | MGCSSSALNKAGDSSRF |
| PTN000543999 | PANTR | H2QWH4 | 374 | MGCSSSALNKAGDSSRF |
| PTN002744469 | GORGO | G3QFT7 | 374 | MGCSSSALNKAGDSSRF |
| PTN000544002 | MOUSE | Q8K0S2 | 362 | MGCSSSALNKAGDSSRF |
| PTN000544003 | RAT | F1M6T7 | 370 | MGCSSSALNKAGDSSRS |
| PTN007724223 | BOVIN | Q08DY0 | 453 | MGCSSSALNKAGDDNRL |
| PTN009058443 | HORSE | A0A9L0S073 | 386 | MKSPVRPVEESESCLAQ |
| PTN000544007 | MONDO | F6PH74 | 478 | MGCSSSTQTQSQESSRP |
