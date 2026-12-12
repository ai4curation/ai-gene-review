# PLABA PBS54 notes

## Summary

Pbs54 / `PBANKA_0813300` encodes the reviewed *P. berghei* eight-pass membrane
protein `A0A509AKT6` / `PBS54_PLABA`. Pang et al. selected it as a conserved
Plasmodium sexual-stage membrane protein, endogenously tagged it with a
C-terminal HA epitope and detected the tagged protein in zygotes and ookinetes.

Pbs54-HA localizes to male-gamete flagella, the female-gamete plasma membrane
and the ookinete surface. The current UniProt SubCell rows for plasma membrane
and motile cilium both trace to this localization work and are accepted here.

The same paper deleted `pbs54` in two independent clones. The knockout left
asexual growth, gametocytemia, gamete sex ratio, exflagellation and macrogamete
formation intact, but reduced stable male-female gamete interactions, 2 h zygote
formation, 24 h ookinete formation and mosquito midgut oocyst output. The
cross-fertilization assay with `pbs47` and `pbs48/45` knockouts only partially
rescued ookinete conversion, pointing to a Pbs54 requirement in both male and
female gametes.

The review adds `GO:0009566` fertilization and does not add a separate mosquito
oocyst-development row because the oocyst phenotype follows from the earlier
fertilization defect.

## PANTHER and PAINT

Pbs54 has no PANTHER cross-reference in its UniProtKB record, and
`just fetch-gene PLABA PBS54 --uniprot-id A0A509AKT6` reported:

> No PANTHER family found in UniProt data

The candidate PAINT request is to add a Plasmodium-specific P54/Pbs54 family.
Pang et al. report conservation across Plasmodium and explicitly compare the
rodent eight-pass proteins with the seven-pass primate-malaria P54 orthologs, so
the family request should span the `PBANKA_0813300` and `PF3D7_0912200` group
before PAINT can curate the plasma-membrane, flagellar and fertilization
annotations.
