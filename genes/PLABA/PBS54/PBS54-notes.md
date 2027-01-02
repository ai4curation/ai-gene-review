# PLABA PBS54 notes

## Summary

Pbs54 / `PBANKA_0813300` encodes the reviewed *P. berghei* eight-pass membrane
protein `A0A509AKT6` / `PBS54_PLABA`. Pang et al. selected it as a conserved
Plasmodium sexual-stage membrane protein [source: PMID:37774810 "PBANKA_0813300 (Pbs54) was selected from PlasmoDB based on the possession of transmembrane (TM) regions, expression in the sexual stages, and conservation among Plasmodium species (Zheng et al., 2016)."]. They found eight predicted
transmembrane regions and no known functional domain [source: PMID:37774810 "The encoded protein contains eight predicted transmembrane regions and two low-complexity regions (Fig. 1A), though the SMART program revealed no domain of a known function."], endogenously tagged the protein with a C-terminal HA
epitope [source: PMID:37774810 "To investigate Pbs54 protein expression, we tagged the endogenous Pbs54 with a triple hemagglutinin (HA) epitope at the C terminus (Fig. 2A)."], and detected the tagged protein in zygotes and ookinetes
[source: PMID:37774810 "Compared with the negative control with uninfected erythrocyte lysates and protein loading control with the anti-Hsp70 antisera, protein bands of approximately 54 kDa were detected in zygotes and ookinetes, consistent with the predicted size of Pbs54 (Fig. 2C)."].

Pbs54-HA localizes to male-gamete flagella, the female-gamete plasma membrane
and the ookinete surface [source: PMID:37774810 "Without permeabilization, Pbs54 fluorescence was only associated with the flagella, whereas the permeabilized male gametes displayed fluorescence on both the flagella and residual body."]
[source: PMID:37774810 "However, regardless of membrane permeabilization, Pbs54 was associated with the plasma membrane (PM) of the female gametes."]
[source: PMID:37774810 "Similarly, Pbs54 was localized at the periphery of ookinetes and co-localized with the ookinete surface protein PSOP25 (Zheng et al., 2017) (Fig. 3)."].
The current UniProt SubCell rows for plasma membrane and motile cilium both
trace to this localization work and are accepted here.

The same paper deleted `pbs54` in two independent clones. The knockout left
asexual growth, gametocytemia, gamete sex ratio, exflagellation and macrogamete
formation intact, but reduced stable male-female gamete interactions, 2 h zygote
formation, 24 h ookinete formation and mosquito midgut oocyst output
[source: PMID:37774810 "In addition, gametogenesis was unaffected by pbs54 deletion, since both exflagellation centers and macrogamete numbers were comparable between the Δpbs54 and WT parasites (P > 0.05; Fig. 5A and B)."]
[source: PMID:37774810 "In the Δpbs54 parasites, the numbers of zygotes formed at 2 h and ookinete developed at 24 h were reduced by 63.8% (P < 0.05; Fig. 5D) and 67.0% (P < 0.01; Fig. 5E), respectively."]. The cross-fertilization assay with
`pbs47` and `pbs48/45` knockouts only partially rescued ookinete conversion,
pointing to a Pbs54 requirement in both male and female gametes [source: PMID:37774810 "Co-incubation of Δpbs54 C1 line with either Δpbs47 or Δpbs48/45 line could only partially rescue the ookinete conversion rate compared to the WT parasites, indicating that the fertilization function of both male and female gamete is affected in Δpbs54 parasites (Fig. 5G)."].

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
annotations [source: PMID:37774810 "Interestingly, despite the sequence conservation in the P54 orthologs in Plasmodium spp., the rodent orthologs are predicted to contain 8 TM domains, whereas P54 proteins in those infecting humans and non-human primates contain 7 TM domains."].
