# AFDN notes

## Evidence sweep

- `just deep-research-falcon human AFDN --fallback perplexity-lite` was attempted on 2026-12-07. The configured deep-research client exposed only `claude_code`, and the fallback provider was unavailable, so this review used the seeded GOA rows, cached UniProt record, cached PMIDs, Reactome R-HSA-419003, and local PAINT/PANTHER snapshots instead of a provider-generated deep-research file.
- PTHR10398 is a one-subfamily AFADIN family in the current local PANTHER member CSV for reviewed human, mouse, and rat proteins. Human AFDN, mouse Afdn, and rat Afdn all sit in `PTHR10398:SF2`.
- PAINT currently asserts plasma membrane at the PTHR10398 root, adherens junction maintenance and the obsolete cell-cell adhesion mediated by cadherin term at the Eumetazoa node, and adherens junction at the Bilateria node. The human IBA rows carry those four assertions and have no duplication or transfer on the human path.
- The two 2026 PAINT rows for `GO:0005938` cell cortex and `GO:0008093` cytoskeletal adaptor activity are not in the fetched human GOA snapshot. Both sit at the Eukaryota root, where the only outgroup to Opisthokonts is a single *T. brucei* leaf; the family review therefore asks PAINT to move them to the Bilateria node shared by the Drosophila Canoe and human AFDN seeds.

## Module and GO-CAM fit

AFDN is a scaffold in nectin/cadherin junction assembly rather than a multi-part family module. Reactome R-HSA-419003 covers the interaction of nectins with afadin and is cited directly; no production GO-CAM in the local index named AFDN/P55196, and a one-protein AFADIN family does not justify a new ModuleReview.
