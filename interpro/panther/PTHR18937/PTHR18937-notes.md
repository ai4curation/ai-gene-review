# PTHR18937 manual family notes

`PTHR18937` is a coherent SMC ATPase family, but the reviewed human proteins in this Panther family cover two paralog classes: cohesin SMC1 paralogs (`SMC1A`, `SMC1B`) and the condensin SMC4 paralog (`SMC4`). Panther represents the broad eukaryotic cohesin SMC1 node `PTN000434429`, the SMC1 meiotic-cohesin subnode `PTN000434435`, a broad SMC4/condensin node `PTN001449364`, and a vertebrate SMC4 node `PTN001449954`.

PANTHER 19 has an internal placement inconsistency for current SMC4 IBA node `PTN001449954`: human SMC4 remains in `PTHR18937:SF172`, but the current node itself resolves only along a `PTHR43939` Chordata path and appears as `other_tree_nodes` in the `PTHR18937` tree extract. The biological assertion is still coherent because the alternate path contains one-to-one human and mouse SMC4 seeds under that Chordata node.

The PAINT assertions are biologically coherent at the relevant clades: SMC1 clades carry nucleus, cohesin complex, DNA binding and sister-chromatid cohesion; the meiotic SMC1 clade carries meiotic cohesin complex; and SMC4 clades carry condensin complex, mitotic chromosome condensation and chromosome segregation. DNA binding is generic for the ATP-dependent SMC ring activity but is still a defensible molecular-function ancestor of cohesin and condensin DNA engagement.
