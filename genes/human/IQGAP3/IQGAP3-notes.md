# IQGAP3 curation notes

## Evidence scope

Deep research was unavailable for the IQGAP branch, so this review was built from the cached UniProt/GOA records, local Reactome records, and PMID caches. IQGAP3 has less direct human literature in the cached GOA set than IQGAP1 and IQGAP2.

## Key decisions

- IQGAP3 retains the conserved RAC/CDC42 effector, F-actin-binding and calmodulin-binding architecture, with Reactome supporting the Rho GTPase and F-actin events and PMID:21299499 supporting calmodulin binding by all four IQ motifs. The active/GTP-bound RAC1 framing comes from Reactome's R-HSA-9013145 effector assignment rather than from a cached primary IQGAP3 nucleotide-state assay.
- IQGAP3 does not retain the fungal/Dictyostelium `GO:0005096` GAP-activator or mitotic contractile-ring IBA claims; the human paralogs are best described as Rho-family effectors that stabilize active GTPases rather than stimulating GTP hydrolysis.
- The only direct myosin essential light-chain evidence in the cached primary literature is a transient peptide interaction, so `GO:0070856` is kept as non-core.
- The cached IQGAP3 evidence supports cytosolic RAC/CDC42, F-actin, and calmodulin biology; the cell-cell-junction and lateral-plasma-membrane mouse transfers remain `UNDECIDED`.
