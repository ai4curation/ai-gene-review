# RhopH2 notes

## Deep research

The P. berghei RhopH2 ortholog was added to the same PR as PLAF7 RhopH2 because
Counihan et al. directly repressed `PBANKA_0830200` in P. berghei ANKA after
testing P. falciparum RhopH2 localization and nutrient uptake [PMID:28252383].
No separate deep-research provider run was made for the P. berghei ortholog; the
full text of Counihan et al. was already cached and read for the paired review.

## Literature

Counihan et al. engineered a `PbRhopH2-iKD` line by modifying the endogenous
P. berghei `rhoph2` locus so that an anhydrotetracycline-regulated transactivator
controlled the RhopH2 coding sequence. ATc treatment reduced `rhoph2` mRNA in
schizonts, reduced parasite growth in mice, delayed the trophozoite transition
ex vivo, produced aberrant schizonts, and reduced the number of merozoites per
schizont [PMID:28252383].

The same paper directly assayed P. falciparum RhopH2 in the new permeability
pathway using sorbitol- and alanine-mediated lysis of infected erythrocytes, and
Pasternak et al. later localized P. falciparum RhopH2 through the rhoptry,
nascent parasitophorous vacuole, host cytoplasm, and erythrocyte membrane
[PMID:28252383, PMID:35393572]. The P. berghei GO rows are therefore reviewed as
orthology-backed inferences from P. falciparum, with the P. berghei inducible
knockdown as species-specific support that the blood-stage requirement is
conserved.

Schureck et al. and Ho et al. solved cryo-EM structures of soluble
P. falciparum RhopH and found a 1:1:1 CLAG3/RhopH2/RhopH3 complex in which
CLAG3 bridges RhopH2 and RhopH3 [PMID:33393463, PMID:34446549]. These
structures support the P. berghei RhopH2 ortholog as a likely structural subunit
when combined with Ito et al.'s P. falciparum RhopH2 knockdowns, including
early-ring R2-DDD destabilization that preserved CLAG3/RhopH3 abundance while
reducing CLAG3 host-membrane insertion and PSAC induction [PMID:28221136]. The
P. berghei complex and the membrane-integral PSAC state remain to be tested
directly.

The P. berghei UniProt entry repeats the P. falciparum invasion-capacity
statement from Counihan et al., but that paper's direct P. berghei disruption
phenotype is growth and schizont maturation, not merozoite invasion. No
merozoite-invasion process should be inferred from the P. berghei record without
species-specific invasion evidence.

## Orthologs and PANTHER/PAINT

`A0A509AKZ5` (`PBANKA_0830200`) has no Pfam, InterPro, or PANTHER
cross-reference in UniProtKB, matching the P. falciparum `C0H571` entry. The
candidate PANTHER request is to add a Plasmodium RhopH2 family before PAINT can
represent these location and host-nutrient-acquisition annotations on a PTN
node.

P. berghei ANKA is also absent from the current PAINT reference-taxon set, so
even after a RhopH2 family is added it will not receive a terminal IBA export
unless GO/PANTHER adds PLABA alongside the current PLAF7 reference.
